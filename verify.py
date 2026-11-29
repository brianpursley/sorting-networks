# Copyright (c) 2026 Brian Pursley
# SPDX-License-Identifier: MIT
"""Check sorting, size, packed depth and optional symmetry in catalog JSON files.

Requires Python 3.7+ and the cadical executable on PATH.
"""

import argparse
import json
from pathlib import Path
import subprocess
import sys


def unique_fields(items):
    """Reject repeated JSON field names so the network has one interpretation."""
    fields = {}
    for name, value in items:
        if name in fields:
            raise ValueError(f"duplicate JSON field: {name}")
        fields[name] = value
    return fields


def pack_layers(wire_count, pairs):
    """Validate the comparators and put each in the earliest layer available on both wires."""
    next_layer = [0] * wire_count
    layers = []
    for index, pair in enumerate(pairs):
        if not isinstance(pair, (list, tuple)) or len(pair) != 2:
            raise ValueError(f"comparator {index} must have two wire indices")
        a, b = pair
        if type(a) is not int or type(b) is not int or not 0 <= a < b < wire_count:
            raise ValueError(f"invalid wire pair at comparator {index}: {pair}")

        layer = max(next_layer[a], next_layer[b])
        if layer == len(layers):
            layers.append([])
        layers[layer].append((a, b))
        next_layer[a] = next_layer[b] = layer + 1
    return layers


def verify(network):
    if not isinstance(network, dict):
        raise ValueError("expected a JSON object describing a network")
    n, size, depth = network.get("N"), network.get("L"), network.get("D")
    if type(n) is not int or n < 1:
        raise ValueError("N must be a positive integer")
    if type(size) is not int or size < 0:
        raise ValueError("L must be a nonnegative integer")
    if type(depth) is not int or depth < 0:
        raise ValueError("D must be a nonnegative integer")
    pairs = network.get("nw")
    if not isinstance(pairs, list):
        raise ValueError("expected a list of comparators in nw")
    if len(pairs) != size:
        raise ValueError("comparator count disagrees with L")
    # Connecting n wires requires at least n - 1 comparators.
    # Check this before allocating storage for all n wires.
    if size < n - 1:
        raise ValueError(f"too few comparators to connect {n} wires")

    check_symmetry = "symmetric" in network
    if check_symmetry and type(network["symmetric"]) is not bool:
        raise ValueError("symmetric must be a JSON boolean")

    layers = pack_layers(n, pairs)
    packed_depth = len(layers)
    if packed_depth != depth:
        raise ValueError(f"packed depth is {packed_depth}, file declares {depth}")

    if check_symmetry:
        symmetric = all(
            set(layer) == {(n - 1 - b, n - 1 - a) for a, b in layer}
            for layer in layers
        )
        if network["symmetric"] != symmetric:
            raise ValueError(f"symmetric should be {json.dumps(symmetric)} for the packed layers")

    check_sorting(n, pairs)
    return n, size, depth


def counterexample_cnf(n, pairs):
    """Build a DIMACS CNF formula asking whether any binary input produces an unsorted output."""
    # wire_vars[i] is the SAT variable for the bit currently on wire i.
    wire_vars = list(range(1, n + 1))
    variable_count = n
    clauses = []

    # Each clause is an OR of literals. A negative literal negates its variable.
    # A satisfying assignment must make every clause true.
    for a, b in pairs:
        x, y = wire_vars[a], wire_vars[b]
        low, high = variable_count + 1, variable_count + 2
        variable_count += 2
        # low = x AND y
        clauses.extend([
            (-low, x),
            (-low, y),
            (low, -x, -y)
        ])
        # high = x OR y
        clauses.extend([
            (high, -x),
            (high, -y),
            (-high, x, y)
        ])
        wire_vars[a], wire_vars[b] = low, high

    inversion_selectors = []
    for left, right in zip(wire_vars, wire_vars[1:]):
        variable_count += 1
        selector = variable_count
        inversion_selectors.append(selector)
        # A true selector requires (left, right) = (1, 0).
        # A false selector satisfies both clauses regardless of the outputs.
        clauses.extend([
            (-selector, left),
            (-selector, -right)
        ])

    # Require at least one adjacent (1, 0). For one wire, this empty clause is false.
    clauses.append(inversion_selectors)

    lines = [f"p cnf {variable_count} {len(clauses)}"]
    for clause in clauses:
        lines.append(" ".join(str(value) for value in (*clause, 0)))
    return "\n".join(lines) + "\n"


def check_sorting(n, pairs):
    """Ask CaDiCaL whether any binary input produces an unsorted output."""
    try:
        result = subprocess.run(
            ["cadical", "--quiet", "--no-witness"], input=counterexample_cnf(n, pairs),
            capture_output=True, text=True,
        )
    except FileNotFoundError as error:
        raise RuntimeError("CaDiCaL is required. Install cadical and put it on PATH.") from error

    # CaDiCaL returns 20 for UNSAT and 10 for SAT. Only UNSAT proves sorting.
    status_lines = [line for line in result.stdout.splitlines() if line.startswith("s ")]
    if result.returncode == 20 and status_lines == ["s UNSATISFIABLE"]:
        return
    if result.returncode == 10 and status_lines == ["s SATISFIABLE"]:
        raise ValueError("some binary input produces an unsorted output")
    detail = result.stderr.strip() or result.stdout.strip() or "no solver output"
    raise RuntimeError(f"CaDiCaL did not confirm sorting (exit {result.returncode}): {detail}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", type=Path, nargs="+", help="one or more network JSON files")
    failed = False
    for path in parser.parse_args().files:
        try:
            network = json.loads(path.read_bytes(), object_pairs_hook=unique_fields)
            n, size, depth = verify(network)
        except (OSError, ValueError, RuntimeError) as error:
            print(f"{path}: {error}", file=sys.stderr)
            failed = True
        else:
            print(f"{path}: verified {n} inputs, {size} comparators, {depth} layers", flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
