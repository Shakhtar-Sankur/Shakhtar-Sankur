<p align="center">
  <a href="https://shakhtar-sankur.github.io"><img src="assets/banner-sk32.svg" alt="Case file: Sankur Kundu, machine learning systems engineer. Verified by NASA and Harvard. 32 fixes merged by the people who lead the projects." width="100%"></a>
</p>

# Sankur Kundu. Verified.

- Verified by NASA and Harvard.

- 32 fixes, merged by the people who lead the projects.

- Correctness first, then speed.

- Every number public. Every claim one click from its proof.

- Status: active. Clearance: public record.

- [the signed original emails.pdf](https://drive.google.com/file/d/1dLeScUyhyjEL-Ipwn6sjNaJUHn1SIhZP/view)

<img src="assets/verify-cable.svg" alt="Verification cable: all 32 pull requests, each confirmed merged by GitHub, re-checked every day by a GitHub Action in this repository" width="100%">

<details>
<summary><b>Open the case file: all 32 fixes, what was wrong and who merged it</b></summary>

| | Who | What was wrong | Merged by |
|---|---|---|---|
| **crash → 84/84** | **European Space Agency** · pagmo2 | Monotonic basin hopping crashed whenever its inner optimiser left the bounds, a bug open since May 2024. It now perturbs around the nearest point inside them. | Dario Izzo · Co-author of pagmo2 · merged it the day I opened it. [#660](https://github.com/esa/pagmo2/pull/660) |
| **1,808 tests pass** | **ITER Organization** · IMAS-Python | imas convert now takes a list of IDSs (Interface Data Structures) and occurrences and stops before writing if one is missing; a second fix pins the data-dictionary version the tests need. | Olivier Hoenen · ITER · assigned me the issue, approved and merged both. “Looks good to me now.” [#152](https://github.com/iterorganization/IMAS-Python/pull/152) [#151](https://github.com/iterorganization/IMAS-Python/pull/151) |
| **dy=3: 1 → 1.5** | **US National Institute of Standards and Technology (NIST)** · FiPy | With integer grid spacing, Grid2D truncated the distances from boundary faces to their cells. They are now computed in float64, as the reviewer asked. | Jonathan Guyer · NIST · one of FiPy’s authors · merged it. [#1243](https://github.com/usnistgov/fipy/pull/1243) |
| **no build → 20/20** | **US Department of Energy** · Kokkos | Kokkos::sort did not compile on NVIDIA CUDA or AMD HIP for types without a default constructor; it now sorts an index permutation. In the Kokkos 5.4 release notes. | Damien Lebrun-Grandié · Leads Kokkos, Los Alamos · merged it after approval by Daniel Arndt, Oak Ridge. “Generally the approach looks good.” [#9738](https://github.com/kokkos/kokkos/pull/9738) |
| **wrong sign → fixed** | **Idaho National Laboratory** · MOOSE | The Jacobian (the derivative Newton’s method uses) of the electromagnetics module’s transient absorbing boundary condition had the wrong sign and a mismatched coupling term. I fixed it and, at the module author’s request, made the admittance complex, with a deprecation so downstream apps keep working; two new Jacobian tests, 100% of new lines covered. | Casey Icenhour · Wrote the electromagnetics module, Idaho National Laboratory · approved it; Guillaume Giudicelli approved and merged it. “thanks for the contribution” [#34496](https://github.com/idaholab/moose/pull/34496) |
| **crash → time coord** | **UK Met Office** · Iris | iris.pandas.as_cubes crashed when a date-time column held one value in every row. It now becomes a time coordinate with the right units and calendar. | Martin Yeo · UK Met Office · approved and merged it. “Thanks @Shakhtar-Sankur!” [#7375](https://github.com/SciTools/iris/pull/7375) |
| **6,502 tests pass** | **UK Met Office & Science and Technology Facilities Council (STFC)** · PSyclone | Fortran BIND(C) bindings were dropped and BIND(C) functions crashed it. Both fixed; entry 82 of its changelog. | PSyclone maintainer · Ran the integration tests, approved and merged it. “ITs passed” [#3668](https://github.com/stfc/PSyclone/pull/3668) |
| **32-bit → 64-bit** | **Barcelona Supercomputing Center** · Autosubmit | Job timestamps overflowed 32-bit PostgreSQL columns and crashed autosubmit run. Invited for the 4.2.0 release and credited in its changelog, then a second fix the maintainer asked for. | Bruno P. Kinoshita · Autosubmit maintainer · merged both. “Thanks (again) @Shakhtar-Sankur !!!” [#3405](https://github.com/BSC-ES/autosubmit/pull/3405) [#3406](https://github.com/BSC-ES/autosubmit/pull/3406) |
| **offline crash → skipped** | **Estonian Information System Authority** · libdigidocpp | Signing tests crashed without a network connection and are now skipped offline; the Online Certificate Status Protocol (OCSP) time-check notes now match the code. | Raul Metsma · Maintainer · approved both. Merged by Kristel Merilain. “Thanks, both rules now match the code.” [#777](https://github.com/open-eid/libdigidocpp/pull/777) [#775](https://github.com/open-eid/libdigidocpp/pull/775) |
| **7.76 → 9.50** | **UK Defence Science and Technology Laboratory (Dstl)** · Stone Soup | The GOSPA tracking metric combined its distance and switching terms with an exponent fixed at 2 instead of p, so results were wrong whenever p ≠ 2 (7.76 instead of 9.50 at p = 1). The test now runs p = 1, 2 and 3. | Steven Hiscocks · approved and merged it; James Wright also approved. “Thanks @Shakhtar-Sankur 👍” [#1390](https://github.com/dstl/Stone-Soup/pull/1390) |
| **−61,489.8 → 0.285** | **gem5** · Simulator of academic and industry chip research | Power-model formulas read 1.8e-09 as 1.8 − 9, with no warning. Fixed the parser and wrote its first unit tests; all 1,092 unit tests pass. | Jason Lowe-Power · Leads gem5 · approved it. Merged by Bobby R. Bruce. [#3762](https://github.com/gem5/gem5/pull/3762) |
| **0.25× → 0.97–1.02×** | **MIT** · MEEP | Remaining-time estimates fell to a quarter of the real time, on an issue where Prof. Steven G. Johnson asked for a pull request; and an input is no longer silently mutated. | Ardavan Oskooi · MEEP’s original lead developer · merged both. “failing fast and explicitly is strongly preferred” [#3364](https://github.com/NanoComp/meep/pull/3364) [#3363](https://github.com/NanoComp/meep/pull/3363) |
| **8× too fast → measured** | **Harvard University** · mlsysim | The simulator modelled FP32 work on the NVIDIA T4 about 8× too fast, measured on a real T4. The second merge, after my full lab. | Prof. Vijay Janapa Reddi · Author of the textbook · merged it. [#2192](https://github.com/harvard-edge/cs249r_book/pull/2192) |
| **12× → 1×** | **Contrails.org** · pycontrails | Gridded contrail radiative forcing was divided by one time step instead of the averaging window, and the cell area came from the wrong grid. | Zeb Engberg · Maintainer · merged it. “Thanks @Shakhtar-Sankur !” [#453](https://github.com/contrailcirrus/pycontrails/pull/453) |
| **25/100 → 0** | **University of Oxford** · PyZX | Three optimisers changed what the circuit computes on random Clifford circuits, a regression from an earlier change. | John van de Wetering · Co-creator of PyZX · merged it. “Thanks for the fix!” [#563](https://github.com/zxcalc/pyzx/pull/563) |
| **8 baselines fixed** | **JaxMARL** · NeurIPS 2024 | The rollout manager behind 8 Q-learning baselines zeroed the first observation of every new episode. | Alex Rutherford · Lead author · approved and merged it. “Good find!!” [#206](https://github.com/bold-lab-ai/JaxMARL/pull/206) |
| **crash → whole chars** | **Carnegie Mellon University** · XGrammar | Jump-forward decoding crashed whenever a grammar forced part of a UTF-8 character; it now returns only whole characters. Its maintainer extended the fix to the web bindings. | Linzhang Li · Maintainer · approved and merged it. [#1012](https://github.com/mlc-ai/xgrammar/pull/1012) |
| **0 → 10** | **Google** · XLA (Accelerated Linear Algebra) | The algebraic simplifier rewrote max(a, clamp(a, x, b)) to clamp(a, x, b) for any bounds. It now rewrites only when a ≤ b is known; all 2,070 simplifier tests pass. | Greg Olechwierowicz · XLA reviewer · landed by Google in XLA’s main branch. “The change in the PR is correct.” [#52906](https://github.com/openxla/xla/pull/52906) |
| **240 B → 0** | **Intel** · ISA-L (Intelligent Storage Acceleration Library) | On Arm processors with wide SVE vectors, every SVE and SVE2 erasure-coding dot-product kernel read up to 240 bytes past the end of its coefficient table and could crash. It now reads only the 16 bytes it uses; a new test puts the table against a protected page. | LiuQinfei · reviewer · “The kernel fix looks correct.” Committed to ISA-L’s main branch by Tomasz Kantecki of Intel: “this is merged now. thanks” [#479](https://github.com/intel/isa-l/pull/479) · [commit 342676a](https://github.com/intel/isa-l/commit/342676a13c8856084fafc03bad17aa51d5b9676d) |
| **1,970/2,000 → 0** | **IBM Quantum** · Relay-BP | The decoder gave different answers for the same shot depending on batch order. Its first author chose my fix from the two I proposed. | Tristan Müller · First author of Relay-BP · merged it. “Happy with this, will merge it.” [#49](https://github.com/trmue/relay/pull/49) |
| **ignored → bit for bit** | **NVIDIA** · Ising-Decoding | Tests and docs ignored the SafeTensors models NVIDIA publishes on Hugging Face; they now load the newest file, bit for bit, and honour the checkpoint setting. | Ivan Basov · Maintainer · approved and merged both. “thank you for the contribution and for working through the review rounds” [#98](https://github.com/NVIDIA/Ising-Decoding/pull/98) [#99](https://github.com/NVIDIA/Ising-Decoding/pull/99) |
| **2–4 races → 0** | **Apple** · MLX | A data race in the distributed ring backend, the transport that links Macs for multi-machine training. | @zcbenz · MLX maintainer · approved and merged it. [#4737](https://github.com/ml-explore/mlx/pull/4737) |
| **out of bounds → checked** | **Meta** · ExecuTorch | The 2- and 4-bit quantised embedding kernels of on-device LLMs read outside their tables and scales; both fixed. | Scott Roy and Jacob Stevens · Meta maintainers · approved and merged. “LGTM! Thanks for the fix!” [#23677](https://github.com/pytorch/executorch/pull/23677) [#23912](https://github.com/pytorch/executorch/pull/23912) |
| **30 NaN → 0** | **Tencent** · ncnn | Mish returned NaN on Vulkan GPUs for large inputs. Its creator extended the tests before merging. | nihui · Creator of ncnn · approved and merged it. “Thanks for your contribution !” [#7239](https://github.com/Tencent/ncnn/pull/7239) |
| **177 tests pass** | **Hugging Face** · OpenEnv | Reward rubrics ran pre-hooks after scoring and left async judges unawaited; both fixed. | OpenEnv reviewer · Approved and merged both. “177 rubric tests pass” [#1441](https://github.com/huggingface/OpenEnv/pull/1441) [#1442](https://github.com/huggingface/OpenEnv/pull/1442) |

</details>

### আমার কলকাতা · For my city

<a href="https://shakhtar-sankur.github.io/kolkata-ward-map/"><img src="https://shakhtar-sankur.github.io/kolkata-ward-map/share.jpg" alt="Kolkata Ward Map: all 144 wards of Kolkata on one map, in English and Bengali" width="100%"></a>

**[Kolkata Ward Map](https://shakhtar-sankur.github.io/kolkata-ward-map/)** · a free, open map of all 144 wards of the Kolkata Municipal Corporation, in English and Bengali: find any ward by address, place, PIN code, police station or constituency. With a Ward Tracer that maps the 209 wards notified in September 2026 against the official text, on real streets. [Source](https://github.com/Shakhtar-Sankur/kolkata-ward-map) · open data · no ads, no tracking.

<sub><a href="https://shakhtar-sankur.github.io">shakhtar-sankur.github.io</a> · <a href="https://www.linkedin.com/in/sankur-kundu">linkedin.com/in/sankur-kundu</a> · <a href="mailto:sankur.kundu.tw@gmail.com">sankur.kundu.tw@gmail.com</a></sub>
