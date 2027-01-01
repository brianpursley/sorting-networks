# Third-party notices

This catalog incorporates and adapts material from the sources listed below. Third-party material remains subject to its respective license. The [MIT License](LICENSE) covers Brian Pursley’s original contributions and the MIT-licensed material credited below.

## Bert Dobbelaere’s list and SorterHunter

Copyright (c) 2017 bertdobbelaere

Several networks use MIT-licensed sorting and merging components from [Bert Dobbelaere’s list of sorting networks](https://bertdobbelaere.github.io/sorting_networks_extended.html). The following networks and their diagrams adapt specific designs from the list. Where the list names no individual contributor, the table credits SorterHunter.

| Catalog network | Source network | Source credit |
| --- | --- | --- |
| [`Sort_34_211_15.json`](networks/Sort_34_211_15.json) | [`Sort_34_209_16.json`](https://github.com/bertdobbelaere/SorterHunter/blob/9b1b79ba22746e79b4d3b95e0f0df19e3431f264/Networks/Sorters/Sort_34_209_16.json) | Finn Spies |
| [`Sort_37_242_16.json`](networks/Sort_37_242_16.json) | [`Sort_37_243_16.json`](https://github.com/bertdobbelaere/SorterHunter/blob/9b1b79ba22746e79b4d3b95e0f0df19e3431f264/Networks/Sorters/Sort_37_243_16.json) | SorterHunter |
| [`Sort_41_282_17.json`](networks/Sort_41_282_17.json) | [`Sort_41_281_18.json`](https://github.com/bertdobbelaere/SorterHunter/blob/9b1b79ba22746e79b4d3b95e0f0df19e3431f264/Networks/Sorters/Sort_41_281_18.json) | Thanh Van Nguyen |
| [`Sort_42_291_17.json`](networks/Sort_42_291_17.json) | [`Sort_42_293_17.json`](https://github.com/bertdobbelaere/SorterHunter/blob/9b1b79ba22746e79b4d3b95e0f0df19e3431f264/Networks/Sorters/Sort_42_293_17.json) | SorterHunter |
| [`Sort_45_323_18.json`](networks/Sort_45_323_18.json) | [`Sort_45_322_19.json`](https://github.com/bertdobbelaere/SorterHunter/blob/9b1b79ba22746e79b4d3b95e0f0df19e3431f264/Networks/Sorters/Sort_45_322_19.json) | Thanh Van Nguyen |
| [`Sort_52_397_19.json`](networks/Sort_52_397_19.json) | [`Sort_52_398_19.json`](https://github.com/bertdobbelaere/SorterHunter/blob/9b1b79ba22746e79b4d3b95e0f0df19e3431f264/Networks/Sorters/Sort_52_398_19.json) | Finn Spies |

[Network files in the SorterHunter repository](https://github.com/bertdobbelaere/SorterHunter/tree/9b1b79ba22746e79b4d3b95e0f0df19e3431f264/Networks/Sorters) · [Upstream MIT license](https://github.com/bertdobbelaere/SorterHunter/blob/9b1b79ba22746e79b4d3b95e0f0df19e3431f264/LICENSE)

## forgottenl5’s 49-input network

Copyright (c) 2026 forgottenl5

The network below and its diagram adapt forgottenl5’s MIT-licensed 49-input design. The adaptation reduces the depth from 22 to 21 layers without changing the comparator count.

| Catalog network | Source network |
| --- | --- |
| [`Sort_49_364_21.json`](networks/Sort_49_364_21.json) | [`n49_364_d22_layers.txt`](https://github.com/forgottenl5/sorting-network-n49/blob/8410561e084a78215ba09baebe53fa85c8c20ae9/n49_364_d22_layers.txt) |

[Upstream MIT license](https://github.com/forgottenl5/sorting-network-n49/blob/8410561e084a78215ba09baebe53fa85c8c20ae9/LICENSE)

## Jannik Wiest’s networks and SAT checker

Copyright (c) 2026 Jannik Wiest

**Networks and diagrams.** The two networks below and their diagrams incorporate modified mergers from Wiest’s v1.0.0 networks. Each adaptation reduces the depth from 24 to 22 layers without adding comparators. Wiest’s source networks are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

| Catalog network | Source network |
| --- | --- |
| [`Sort_50_375_22.json`](networks/Sort_50_375_22.json) | [`n50_375_24.txt`](https://github.com/Siekwie/new-sorting-networks-n49-n62/blob/8a4f1e9831a23901b3f707e8b8b6013356c2beee/networks/n50_375_24.txt) |
| [`Sort_57_453_22.json`](networks/Sort_57_453_22.json) | [`n57_453_24.txt`](https://github.com/Siekwie/new-sorting-networks-n49-n62/blob/8a4f1e9831a23901b3f707e8b8b6013356c2beee/networks/n57_453_24.txt) |

**SAT checker.** The catalog’s [`verify.py`](verify.py) uses the same Boolean encoding as Wiest’s MIT-licensed [`sat_check.py`](https://github.com/Siekwie/new-sorting-networks-n49-n62/blob/8a4f1e9831a23901b3f707e8b8b6013356c2beee/verifiers/sat_check.py).

[Upstream license notice](https://github.com/Siekwie/new-sorting-networks-n49-n62/blob/8a4f1e9831a23901b3f707e8b8b6013356c2beee/LICENSE)

## Young Merge and SortForge

Copyright (c) 2026 Syed Ahsan Ghaffar\
Copyright (c) 2026 totomanov

The following networks use MIT-licensed merging components from [Syed Ahsan Ghaffar’s Young Merge](https://github.com/Syed-ghaffar/young-merge/tree/49c62d67e1736aeb998a0eb6917d4d989a1a2550/sorting), including work from [Anton Totomanov’s SortForge](https://github.com/sortforge/sortforge/tree/3dea4a700173a6cb29383692b6d043e06307069d).

| Inputs | Catalog networks |
| ---: | --- |
| 128 | [`Sort_128_1409_28.json`](networks/large/Sort_128_1409_28.json), [`Sort_128_1413_27.json`](networks/large/Sort_128_1413_27.json) |
| 256 | [`Sort_256_3629_36.json`](networks/large/Sort_256_3629_36.json), [`Sort_256_3637_35.json`](networks/large/Sort_256_3637_35.json), [`Sort_256_3657_34.json`](networks/large/Sort_256_3657_34.json) |
| 512 | [`Sort_512_9313_44.json`](networks/large/Sort_512_9313_44.json), [`Sort_512_9337_43.json`](networks/large/Sort_512_9337_43.json) |

[Young Merge MIT notice](https://github.com/Syed-ghaffar/young-merge/blob/49c62d67e1736aeb998a0eb6917d4d989a1a2550/licenses/Young-Merge-MIT.txt) · [SortForge MIT notice](https://github.com/Syed-ghaffar/young-merge/blob/49c62d67e1736aeb998a0eb6917d4d989a1a2550/licenses/SortForge.txt)

## Mathematical acknowledgments

Several networks use David C. Van Voorhis’s four-way merging method. See Section II, Table 1 of *Large [g,d] Sorting Networks* ([Stanford report STAN-CS-71-239, 1971](https://ftpmirror.your.org/pub/misc/bitsavers/pdf/stanford/Stanford_CS_TR_Collection_2025-12-12/OCR/CS-TR-71-239-ocr.pdf#page=18)).
