<a href="https://shakhtar-sankur.github.io"><img src="assets/banner.svg" alt="Sankur Kundu. I find the errors hidden in the software the world relies on, and I help the people who run it put them right. Behind the name, the Earth with 17,038 satellites at their real positions; 40 of them move along their real paths." width="100%"></a>

<sub>17,038 satellites at their real positions on 30 December 2026. The moving lights are 40 of them, on the paths of 20 of that day’s closest passes, computed by my own [kessler](https://github.com/Shakhtar-Sankur/kessler).</sub>

### 37 contributions, reviewed and merged into the software of NASA, the US National Security Agency, Google, Intel, NVIDIA, Apple, Meta, IBM Quantum, the European Space Agency, ITER, Harvard, MIT, Oxford, Los Alamos and others.

**[Website](https://shakhtar-sankur.github.io)** · **[Full record](https://shakhtar-sankur.github.io/record.html)** · **[Every claim, with its proof](https://shakhtar-sankur.github.io/evidence/)** · **[CV](https://shakhtar-sankur.github.io/Sankur-Kundu-CV.pdf)** · **[Original emails](https://drive.google.com/file/d/1dLeScUyhyjEL-Ipwn6sjNaJUHn1SIhZP/view)**

<br>

> *“…your sampling space results indeed appear to be fully consistent with what we see in CARA operations.”*
>
> **Eliot Toumey**, Analysis Team Lead, NASA Conjunction Assessment Risk Analysis

> *“I reran the experiments module and every result in your table reproduces.”*
>
> **Prof. Vijay Janapa Reddi**, Harvard University, on [my lab in his textbook](https://github.com/harvard-edge/cs249r_book/pull/2175), where I am [listed among the contributors](https://harvard-edge.github.io/cs249r_book_dev/about/contributors.html)

<br>

| | |
|---:|:---|
| **37** | contributions merged: NASA JPL, NSA, Google, Intel, NVIDIA, Apple, Meta, ESA and others |
| **11** | new defects found by my own tools in 9 major codes |
| **1.6 million** | results checked in AI engines from Google, Apple, Meta and Microsoft |
| **53 / 53** | NASA CARA collision cases matched, 15–19× faster per core |
| **531 million** | pairs of objects in orbit checked in 28 seconds on one GPU |
| **610,064** | simulated crashes survived by my database, zero safety violations |
| **1.00–1.04×** | level with NVIDIA cuBLAS, from a compiler I wrote (T4) |
| **964,089** | buildings measured by satellite radar in 6 Indian cities |

<br>

<a href="https://shakhtar-sankur.github.io/record.html#merged"><img src="assets/daily-check.svg" alt="All 37 contributions, each confirmed merged by GitHub and checked again every day" width="100%"></a>

## Selected work

**[Runtime Auditor](https://github.com/Shakhtar-Sankur/runtime-auditor)** checks the AI engines of Google, Apple, Meta and Microsoft against exact answers. It caught Google’s LiteRT silently returning 0 where the right average is 16,384. [Google is investigating.](https://github.com/google-ai-edge/LiteRT/issues/13504)

**[Symmetry Hunter](https://github.com/Shakhtar-Sankur/symmetry-hunter)** tests six science codes against the laws of physics every night. It has found new errors in GROMACS, LAMMPS and PySCF.

**[tessel](https://github.com/Shakhtar-Sankur/tessel)** is a GPU compiler written from scratch in Rust. Its matrix multiply runs level with NVIDIA’s own cuBLAS on a T4.

**[quorumdb](https://github.com/Shakhtar-Sankur/quorumdb)** is a distributed SQL database written from the storage engine up. It has survived 610,064 simulated crashes without one safety violation.

**[Structural Watch](https://github.com/Shakhtar-Sankur/structural-watch)** screened 1,176,490 buildings in six Indian cities from space, and found 15,043 on ground sinking faster than 10 mm a year.

## [Gigzen](https://shakhtar-sankur.github.io/gigzen/)

Co-founder and founding engineer. Three divisions: **[Mobility](https://shakhtar-sankur.github.io/gigzen-mobility/)**, delivery for neighbourhood shops · **[Labs](https://shakhtar-sankur.github.io/populace/)**, software tested by simulated people · **[Civic](https://shakhtar-sankur.github.io/gigzen-civic/)**, open technology for cities.

<a href="https://shakhtar-sankur.github.io/Mohanagar/"><img src="https://shakhtar-sankur.github.io/Mohanagar/share.jpg" alt="Mohanagar, Gigzen Civic’s open 3D model of Kolkata with 340,581 buildings" width="100%"></a>

## The details

<details>
<summary><b>All 37 contributions: what was wrong, and who merged the fix</b></summary>
<br>

| | Who | What was wrong | Merged by |
|---|---|---|---|
| **0 → every connection** | **NASA Jet Propulsion Laboratory** · FPP (F Prime Prime) | A topology connection in FPP, the modelling language of the F´ (F Prime) flight software framework, could not carry its own annotation. On an issue its maintainers assigned to me, I added annotations on individual connections through the compiler (15 files), updated 8 test outputs, and wrote section 14.2.1 of the language specification and the User’s Guide. | Rob Bocchino · NASA JPL · started FPP in 2019 and wrote 5,036 of its 6,636 commits · asked for the documentation, then approved and merged it: “Looks good!” Andrei Tumbar of NASA JPL also approved. [#1190](https://github.com/nasa/fpp/pull/1190) |
| **mangled → name&lt;0&gt;** | **US National Security Agency** · Ghidra | Microsoft C++ symbols for C++17 `template<auto>` arguments (`$M`) failed to demangle, so they stayed mangled in Ghidra’s listing; they now read, for example, `name<0>(void)`. At the reviewer’s request the tests are two original cases, kept clear of LLVM licensing. | ghizard · Ghidra team · asked for the tests, then approved it. Merged into master by Ryan Kurtz. [#10255](https://github.com/NationalSecurityAgency/ghidra/pull/10255) |
| **crash → 84/84** | **European Space Agency** · pagmo2 | Monotonic basin hopping crashed whenever its inner optimiser left the bounds, a bug open since May 2024. It now perturbs around the nearest point inside them. | Dario Izzo · Co-author of pagmo2 · merged it the day I opened it. [#660](https://github.com/esa/pagmo2/pull/660) |
| **float32 → float32** | **European Space Agency** · torchquad | Gauss–Legendre and Gaussian quadrature built their nodes and weights in float64 and never cast them, so float32 integrals came back in float64 on NumPy, PyTorch and TensorFlow. They now follow the precision of the integration domain, compiled paths included; 627 tests pass. | Pablo Gómez · torchquad’s maintainer · moved one cast into the callers, then merged it for release 0.7.1: “Thank you for the fix and the thorough tests.” [#283](https://github.com/esa/torchquad/pull/283) |
| **1,808 tests pass** | **ITER Organization** · IMAS-Python | imas convert now takes a list of IDSs (Interface Data Structures) and occurrences and stops before writing if one is missing; a second fix pins the data-dictionary version the tests need. | Olivier Hoenen · ITER · assigned me the issue, approved and merged both. “Looks good to me now.” [#152](https://github.com/iterorganization/IMAS-Python/pull/152) [#151](https://github.com/iterorganization/IMAS-Python/pull/151) |
| **dy=3: 1 → 1.5** | **US National Institute of Standards and Technology (NIST)** · FiPy | With integer grid spacing, Grid2D truncated the distances from boundary faces to their cells. They are now computed in float64, as the reviewer asked. | Jonathan Guyer · NIST · one of FiPy’s authors · merged it. [#1243](https://github.com/usnistgov/fipy/pull/1243) |
| **no build → 20/20** | **US Department of Energy** · Kokkos | Kokkos::sort did not compile on NVIDIA CUDA or AMD HIP for types without a default constructor; it now sorts an index permutation. In the Kokkos 5.4 release notes. | Damien Lebrun-Grandié · Leads Kokkos, Los Alamos · merged it after approval by Daniel Arndt, Oak Ridge. “Generally the approach looks good.” [#9738](https://github.com/kokkos/kokkos/pull/9738) |
| **wrong sign → fixed** | **Idaho National Laboratory** · MOOSE | The Jacobian (the derivative Newton’s method uses) of the electromagnetics module’s transient absorbing boundary condition had the wrong sign and a mismatched coupling term. I fixed it and, at the module author’s request, made the admittance complex, with a deprecation so downstream apps keep working; two new Jacobian tests, 100% of new lines covered. | Casey Icenhour · Wrote the electromagnetics module, Idaho National Laboratory · approved it; Guillaume Giudicelli approved and merged it. “thanks for the contribution” [#34496](https://github.com/idaholab/moose/pull/34496) |
| **crash → time coord** | **UK Met Office** · Iris | iris.pandas.as_cubes crashed when a date-time column held one value in every row. It now becomes a time coordinate with the right units and calendar. | Martin Yeo · UK Met Office · approved and merged it. “Thanks @Shakhtar-Sankur!” [#7375](https://github.com/SciTools/iris/pull/7375) |
| **crash → error code** | **Unidata, US National Science Foundation** · netCDF-C | In the data library behind most weather and climate files, creating or opening a file in parallel crashed when MPI setup failed, because the clean-up freed handles that had never been set. It now returns an error, with a new test for each case. | Ward Fisher · netCDF-C maintainer, Unidata · approved and merged it. [#3501](https://github.com/Unidata/netcdf-c/pull/3501) |
| **6,502 tests pass** | **UK Met Office & Science and Technology Facilities Council (STFC)** · PSyclone | Fortran BIND(C) bindings were dropped and BIND(C) functions crashed it. Both fixed; entry 82 of its changelog. | PSyclone maintainer · Ran the integration tests, approved and merged it. “ITs passed” [#3668](https://github.com/stfc/PSyclone/pull/3668) |
| **32-bit → 64-bit** | **Barcelona Supercomputing Center** · Autosubmit | Job timestamps overflowed 32-bit PostgreSQL columns and crashed autosubmit run. Invited for the 4.2.0 release and credited in its changelog, then a second fix the maintainer asked for. | Bruno P. Kinoshita · Autosubmit maintainer · merged both. “Thanks (again) @Shakhtar-Sankur !!!” [#3405](https://github.com/BSC-ES/autosubmit/pull/3405) [#3406](https://github.com/BSC-ES/autosubmit/pull/3406) |
| **offline crash → skipped** | **Estonian Information System Authority** · libdigidocpp | Signing tests crashed without a network connection and are now skipped offline; the Online Certificate Status Protocol (OCSP) time-check notes now match the code. | Raul Metsma · Maintainer · approved both. Merged by Kristel Merilain. “Thanks, both rules now match the code.” [#777](https://github.com/open-eid/libdigidocpp/pull/777) [#775](https://github.com/open-eid/libdigidocpp/pull/775) |
| **7.76 → 9.50** | **UK Defence Science and Technology Laboratory (Dstl)** · Stone Soup | The GOSPA tracking metric combined its distance and switching terms with an exponent fixed at 2 instead of p, so results were wrong whenever p ≠ 2 (7.76 instead of 9.50 at p = 1). The test now runs p = 1, 2 and 3. | Steven Hiscocks · approved and merged it; James Wright also approved. “Thanks @Shakhtar-Sankur 👍” [#1390](https://github.com/dstl/Stone-Soup/pull/1390) |
| **−61,489.8 → 0.285** | **gem5** · Simulator of academic and industry chip research | Power-model formulas read 1.8e-09 as 1.8 − 9, with no warning. Fixed the parser and wrote its first unit tests; all 1,092 unit tests pass. | Jason Lowe-Power · Leads gem5 · approved it. Merged by Bobby R. Bruce. [#3762](https://github.com/gem5/gem5/pull/3762) |
| **0.25× → 0.97–1.02×** | **MIT** · MEEP | Remaining-time estimates fell to a quarter of the real time, on an issue where Prof. Steven G. Johnson asked for a pull request; and an input is no longer silently mutated. | Ardavan Oskooi · MEEP’s original lead developer · merged both. “failing fast and explicitly is strongly preferred” [#3364](https://github.com/NanoComp/meep/pull/3364) [#3363](https://github.com/NanoComp/meep/pull/3363) |
| **a full lab, merged** | **Harvard University** · Machine Learning Systems textbook | The Same-Bits Contract: a full lab on why a model at temperature 0 does not give the same answer twice. | Prof. Vijay Janapa Reddi · Author of the textbook · reran it and merged it. “every result in your table reproduces” [#2175](https://github.com/harvard-edge/cs249r_book/pull/2175) |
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

<details>
<summary><b>Finding and verifying: AI engines, robot simulators, science and government software</b></summary>
<br>

### Finding errors in AI engines and robot simulators

- **[Runtime Auditor](https://github.com/Shakhtar-Sankur/runtime-auditor)** · 1.6 million results from the engines that run AI on phones and laptops (Google **LiteRT**, Apple **MLX**, Meta **ExecuTorch**, Microsoft **ONNX Runtime**), checked against exact answers. Caught LiteRT, which runs on billions of devices, silently returning 0 where the right average is 16,384 on large 16-bit inputs, and proved the same overflow damages real photos in two published AI models ([the test](https://github.com/Shakhtar-Sankur/runtime-auditor/tree/main/findings/litert-int16-accumulator)). [Google is investigating](https://github.com/google-ai-edge/LiteRT/issues/13504). Also found one integer division that crashes ONNX Runtime ([reported](https://github.com/microsoft/onnxruntime/issues/34947)).
- **[Sim Hunter](https://github.com/Shakhtar-Sankur/sim-hunter)** · 38,800 physics checks on 2,000 random robots in MuJoCo alone, and new faults found in all three simulators tested. Those robots all passed; the faults came from other tests. Found that a solver in Google DeepMind's **MuJoCo** can stop at zero contact force when the true force is not zero, traced to the line of code, with a prototype fix ([reported](https://github.com/google-deepmind/mujoco/issues/4247), awaiting a reply). In **MuJoCo Warp**, the GPU version built with NVIDIA, found a force sensor reading about 10¹⁷ N where the answer is 1 N ([reported](https://github.com/google-deepmind/mujoco_warp/issues/2227), awaiting a reply). In **Newton**, the simulator from NVIDIA, Google DeepMind and Disney Research, found that a small robot arm moves 50% wrong when it stands 100 m from the map's origin, with the cause found and a fix tested ([reported](https://github.com/newton-physics/newton/issues/6266), awaiting a reply).

### Verifying the software governments and scientists rely on

- **[Symmetry Hunter](https://github.com/Shakhtar-Sankur/symmetry-hunter)** · checks LAMMPS, GROMACS, OpenMM, PySCF, USGS MODFLOW 6 and EPA SWMM against rules physics guarantees on 2,000+ random systems every night, with a [signed certificate](https://shakhtar-sankur.github.io/symmetry-hunter/certificates/) for each code. Found new bugs in **GROMACS** (wrong Ewald energies in tilted boxes), **LAMMPS** and **PySCF**, all reported upstream, two with tested fixes. [Technical report](https://shakhtar-sankur.github.io/symmetry-hunter/report/).
- **[Simulation certification](https://github.com/Shakhtar-Sankur/simulation-certification)** · USGS **MODFLOW 6** passes 299 random groundwater models to 1e-11. EPA **SWMM 5** has 3 defects, all reproduced by an outside engineer, each with a tested fix: a buffer overflow on the input path, rounded unit constants that make metric and US runs differ by up to 3.3%, and a tolerance that lets input order change flows by 0.67%. Reported to EPA: [#253](https://github.com/USEPA/Stormwater-Management-Model/issues/253), [#254](https://github.com/USEPA/Stormwater-Management-Model/issues/254), [#255](https://github.com/USEPA/Stormwater-Management-Model/issues/255). [Report (PDF)](https://github.com/Shakhtar-Sankur/simulation-certification/blob/main/report/Certification-MODFLOW-SWMM.pdf)
- **[Satellite Evidence Seal](https://github.com/Shakhtar-Sankur/satellite-evidence-seal)** · a ground-motion result anyone can re-derive byte for byte from NASA's OPERA archive, signed and tamper-evident. Houston: 160 products, verified on two setups, 9 of 9 tamper cases caught.
- **[exactsar](https://github.com/Shakhtar-Sankur/exactsar)** · integer-only InSAR: the same SHA-256 for 11 city datasets in all 8 environments, where floating point gives 4 different answers.
- **[Snakebite decision support](https://github.com/Shakhtar-Sankur/snakebite-decision-support)** · research prototype (not for clinical use): which snake is likely from findings and time since bite; true snake in the top two in 11 of 12 held-out case reports.

</details>

<details>
<summary><b>Built from scratch: GPU, AI, databases, quantum hardware and trusted photos</b></summary>
<br>

### Built from scratch: GPU, AI and database systems

- **[tessel](https://github.com/Shakhtar-Sankur/tessel)** · a GPU compiler written in Rust that stands level with NVIDIA's own cuBLAS on matrix multiply (**1.00–1.04×** on a T4) and runs attention 1.3–1.9× faster than PyTorch. The LLM engine built on it matches vLLM token for token at 1.05× its throughput.
- **[quorumdb](https://github.com/Shakhtar-Sankur/quorumdb)** · a distributed SQL database written from the storage up: **610,064 simulated crashes**, 144,354 network partitions and 10,000 clusters, with zero safety violations.
- **[kessler](https://github.com/Shakhtar-Sankur/kessler)** · checks all **531 million pairs** of tracked objects in orbit for collisions in 28 seconds on one GPU. Matches NASA CARA on all 53 test cases, 15–19× faster per core.
- **[relay](https://github.com/Shakhtar-Sankur/relay)** · LLM serving that survives failure: 60 workers killed, **384 of 384** answers identical.

### Built from scratch: quantum hardware and trusted photos

- **[Qubit Foundry](https://github.com/Shakhtar-Sankur/qubit-foundry)** · design tool for silicon quantum-dot qubits, from nanoscale gate layout to qubit numbers. From a published Princeton device's layout alone, with nothing fitted, it predicts the charging energy (**7.9 meV**; measured 7.6–7.9) and plunger lever arm (**0.067 meV/mV**; measured 0.067). Tunnel coupling within **0.1%** of the exact double-well result, two-electron exchange by exact diagonalisation, and how atomic steps at the silicon surface cut the valley splitting; every part tested against an exact answer.
- **[Provena](https://github.com/Shakhtar-Sankur/provena)** · photos that prove they are unchanged. The phone seals each photo at capture with a key that never leaves its secure hardware (Android Keystore, StrongBox), time-stamps it through an independent authority (RFC 3161) and proves the key is genuine with Google key attestation. Photos carry **C2PA Content Credentials** written by my own encoder, which the official C2PA library validates in CI. [Web app live](https://shakhtar-sankur.github.io/provena/), Android app tested on an emulator in CI, every forgery attempt in the test suite caught.

</details>

<details>
<summary><b>Cities and infrastructure: satellite measurements and every Gigzen project</b></summary>
<br>

### Infrastructure and hazard modelling

- **[Structural Watch](https://github.com/Shakhtar-Sankur/structural-watch)** · satellite radar over 6 Indian cities: 1,176,490 buildings screened, 15,043 of the 964,089 with a reliable reading on ground sinking over 10 mm/yr; Delhi's Kapashera sinking 53 mm/yr; no mapped bridge or flyover near the AASHTO limit. Open data per city. Also **[Twin-Point](https://github.com/Shakhtar-Sankur/twin-point)**, an open-design self-checking radar reflector, and a pre-registered **[Bowbazar tunnel test](https://github.com/Shakhtar-Sankur/metro-tunnel-insar)**.

### [Gigzen](https://shakhtar-sankur.github.io/gigzen/) · Co-founder & founding engineer

- **[Gigzen Mobility](https://shakhtar-sankur.github.io/gigzen-mobility/)** · Waggle, three Android delivery apps on one PostgreSQL backend. A full copy of it was attacked 491 times; after one low-risk fix, none got through. Its access rules blocked [150 of 150 attacks](https://shakhtar-sankur.github.io/gigzen/test-report.html).
- **[Gigzen Labs](https://shakhtar-sankur.github.io/populace/)** · Populace, an open-source simulated-user tester ([npm](https://www.npmjs.com/package/@gigzen/populace)): 3.17 million API calls in one day with zero failures.

#### [Gigzen Civic](https://shakhtar-sankur.github.io/gigzen-civic/) · আমার কলকাতা · For my city

<a href="https://shakhtar-sankur.github.io/Mohanagar/"><img src="https://shakhtar-sankur.github.io/Mohanagar/share.jpg" alt="Mohanagar: Kolkata's buildings in 3D, an open digital twin of the city" width="100%"></a>

**[Mohanagar · মহানগর](https://shakhtar-sankur.github.io/Mohanagar/)** · a Gigzen Civic project: an open digital twin of Kolkata: 340,581 buildings and all 144 wards in 3D, in English and Bengali. **Fire Reach** measures the clear width of every lane (GPU ray-casting, checked against exact CPU maths) and shows which buildings a fire engine, a small tender or a fire bike cannot get near. **Wards** finds any ward by address, place, PIN code, police station or constituency, with a Ward Tracer that maps the 209 newly notified wards against the official text, on real streets. [Source](https://github.com/Shakhtar-Sankur/Mohanagar) · open data · no ads, no tracking.

Also from Gigzen Civic: **[Surakkha](https://github.com/Shakhtar-Sankur/Surakkha)** (flood depth) · **[Jol Jomeche](https://github.com/Shakhtar-Sankur/Jol-Jomeche)** (waterlogging) · **[Abanamon](https://github.com/Shakhtar-Sankur/Abanamon)** (ground motion) · **[Sekaler Kolkata](https://shakhtar-sankur.github.io/Sekaler-Kolkata/)** (old city maps) · **[Thakur Dekha](https://shakhtar-sankur.github.io/Thakur-Dekha/)** (Puja pandals in 3D). Planning tools for cities and states, not official forecasts: public code, each tested against independent records.

</details>

<br>

**[shakhtar-sankur.github.io](https://shakhtar-sankur.github.io)** · **[LinkedIn](https://www.linkedin.com/in/sankur-kundu)** · **[sankur.kundu.tw@gmail.com](mailto:sankur.kundu.tw@gmail.com)** · Kolkata, India
