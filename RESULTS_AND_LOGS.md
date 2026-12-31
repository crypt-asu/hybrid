# Results and logs
This document lists the raw outputs and logs that come with the notebook `Hybrid_FHE_Experiments.ipynb`, and says which experiment produced each file and where the paper uses it. All numbers in the tables of Section 5 were read from the files in `results/` by a script when this document was made; none was typed by hand. A value from the paper is not repeated here: compare the tables with the paper.
## 1. What is in the repository
| Folder | Content |
|---|---|
| `results/epyc9575f/` | Result files of the runs on the main server (AMD EPYC 9575F, 27 usable cores); time stamps of 26 December 2026. |
| `results/epyc9555/` | Result files of the runs on the second server (AMD EPYC 9555, 27 usable cores); time stamps of 27 December 2026. |
| `results/lattice/` | Lattice-estimator output (`c16_rough`, `c16_full`). These are security estimates, not timings. |
| `logs/epyc9575f/`, `logs/epyc9555/` | One log file per job (standard output and error of the process) and the job-runner log `progress.log`. |
| `SHA256SUMS.txt` | SHA-256 value of every file in `results/` and `logs/`. |
Within a machine folder, `run_status.tsv` has one line per job (name, exit code, seconds, command). `code_sha256.txt` lists the SHA-256 value of every source file used by the runs; the notebook checks its own source files against the same values.
Result files are JSON lines (`.jsonl`, one record per run or per element group), JSON or CSV. Each record written by the experiment scripts carries a time stamp and the first 16 hexadecimal digits of the SHA-256 value of the script that wrote it (`script_sha256`).
**Not part of the repository.** (i) One job that ran but is not used in the paper: `e7_costmodel` (an earlier cost model, replaced by `r13_cost_model.py`). Its result file and log are left out; its lines remain in `run_status.tsv` and `progress.log` of the first server. (ii) State files of the job runner (`done_*`) and the unfinished record file `c1_real.jsonl.partial`.
## 2. Runs, machines and status
| Folder | Processor (lscpu) | Usable CPUs | RAM (GiB) | Ubuntu | Jobs in run_status.tsv | Jobs with non-zero exit code | First record | Last record |
|---|---|---|---|---|---|---|---|---|
| `epyc9575f` | AMD EPYC 9575F 64-Core Processor | 27 | 2267 | 24.04 | 97 | 0 | 2026-12-26 14:32 | 2026-12-26 22:15 |
| `epyc9555` | AMD EPYC 9555 64-Core Processor | 27 | 1511 | 24.04 | 49 | 0 | 2026-12-27 18:53 | 2026-12-27 22:18 |

Jobs of the first group (`epyc9575f`) were run in one notebook session, those of the second group (`epyc9555`) in a second one that repeated part of the experiments and added the operator-cost, client-time, mask-parameter and bootstrapped-block experiments. A GPU was visible on both machines but not used: all measurements run on the CPU. `environment.json` and `pip_main.txt` / `pip_spu.txt` hold the full machine description and package versions of each session.
## 3. File index
Paper elements are named by the table numbers of the current manuscript version; “Section” entries name the section that reports the result, and “notebook 7.x” names the notebook section whose job writes the file. Lines = number of lines of the file (0 for binary files; for `.jsonl` files this is the number of records). Full SHA-256 values are in `SHA256SUMS.txt`.
| File | Bytes | Lines | SHA-256 (first 12) | Paper element |
|---|---|---|---|---|
| `epyc9555/code_sha256.txt` | 5794 | 61 | c1375a8e58a5 | Source hashes |
| `epyc9555/e10_encrypted.jsonl` | 26138 | 6 | c7ad9d1181fa | Table 29 |
| `epyc9555/e10_model.npz` | 18664 | 0 | 58867a2978a9 | Trained weights of the digit classifier |
| `epyc9555/e10_simulation.json` | 582 | 23 | 50dcd494eed2 | Section 4.12 (plaintext simulation of the block) |
| `epyc9555/e19_opcost.jsonl` | 62456 | 10 | ccfa6aec41d8 | Table 27 |
| `epyc9555/e20_spu_client.jsonl` | 13884 | 20 | 2ba3876fbd62 | Table 28 |
| `epyc9555/e24_lambda_full.jsonl` | 6913 | 15 | 9de3ff776ecd | Section 3.5 (larger lambda in the full protocol) |
| `epyc9555/e25_block_ckks_boot.jsonl` | 9995 | 4 | 3c9027060bcf | Table 31 |
| `epyc9555/e25_ckks_vs_hybrid.csv` | 685 | 5 | 515bb474a103 | Table 31 (derived by a notebook cell) |
| `epyc9555/e8_softmax.jsonl` | 112255 | 7 | f26d988c8241 | Table 18 (validity of the softmax output; separate series, Section 4.5) |
| `epyc9555/environment.json` | 4134 | 8 | bef6db3fc444 | Machine description |
| `epyc9555/g2/e11_norm.jsonl` | 23882 | 32 | 4e1a7be2ba6f | Matched normalization comparison (Section 4.8; notebook 7.7) |
| `epyc9555/g2/e11_softmax.jsonl` | 5166 | 6 | 0e63e357957b | Table 25 (matched softmax) |
| `epyc9555/g2/e14_block.jsonl` | 10359 | 2 | a914770fdbdf | Table 29 (bandwidth-limited rows) |
| `epyc9555/g2/e15_mpmask.jsonl` | 10688 | 12 | 27da1dfbd4e5 | Section 3.5 (limit on the masking parameter, exact decoder) |
| `epyc9555/paper/baseline_ckks_poly.jsonl` | 6158 | 16 | 825dbe67e24d | Table 22 |
| `epyc9555/paper/c12.jsonl` | 822 | 4 | 05f76013b7d9 | PBS cost of normalization (notebook 7.6) |
| `epyc9555/paper/c1_real.jsonl` | 1026 | 3 | c2b1c5a4fdec | Table 19 (real TFHE circuits, correctness oracle) |
| `epyc9555/paper/c5_newton.jsonl` | 23225 | 48 | 3750aeac6330 | Table 23 |
| `epyc9555/paper/c5d_prod.jsonl` | 854 | 3 | cbedf85cab49 | Comparison with server-side scheme switching (Section 2.3 / 5; notebook 7.6) |
| `epyc9555/paper/c8_comm.jsonl` | 1739 | 1 | a9fca9141122 | Section 4.9 (notebook 7.6) |
| `epyc9555/paper/c8c_levels.jsonl` | 1494 | 1 | e9959803a268 | Section 4.9 (notebook 7.6) |
| `epyc9555/paper/c8d.jsonl` | 930 | 4 | e71ecaff38c2 | Section 4.9 (notebook 7.6) |
| `epyc9555/paper/c8e_1024.jsonl` | 450 | 1 | e6c8d861a82b | Section 4.9 (notebook 7.6) |
| `epyc9555/paper/c8e_512.jsonl` | 452 | 1 | a9f79a4983b5 | Section 4.9 (notebook 7.6) |
| `epyc9555/pip_main.txt` | 1309 | 45 | 366275b112c3 | Package versions (main environment) |
| `epyc9555/pip_spu.txt` | 285 | 12 | 3b05e6c4a4cb | Package versions (SPU environment) |
| `epyc9555/r13_breakeven.csv` | 339 | 5 | 1b9549b00cf6 | Section 5 (multi-layer cost model; calculated) |
| `epyc9555/r13_layers.csv` | 201 | 5 | d7b7a3775d8c | Section 5 (multi-layer cost model; calculated) |
| `epyc9555/run_status.tsv` | 3148 | 49 | 86f8e4edef5f | Job list of the machine |
| `epyc9575f/code_sha256.txt` | 5794 | 61 | c1375a8e58a5 | Source hashes |
| `epyc9575f/e10_encrypted.jsonl` | 8707 | 2 | 8a2fa3c3da3b | Table 29 |
| `epyc9575f/e10_model.npz` | 18664 | 0 | 58867a2978a9 | Trained weights of the digit classifier |
| `epyc9575f/e10_simulation.json` | 582 | 23 | 50dcd494eed2 | Section 4.12 (plaintext simulation of the block) |
| `epyc9575f/e19_opcost.jsonl` | 48987 | 9 | 8d4a10e83f80 | Table 27 |
| `epyc9575f/e1_baseline.jsonl` | 49574 | 54 | 1df24ed154a6 | Tables 22-24 (matched comparison; notebook 7.7) |
| `epyc9575f/e1_hybrid.jsonl` | 14510 | 8 | 5ec881a1807d | Table 24 (hybrid protocol on the baseline inputs) |
| `epyc9575f/e2_twoparty.jsonl` | 33733 | 60 | 2c77cd9612c8 | Section 4.11 (two-party baseline; notebook 7.8) |
| `epyc9575f/e3_malicious.jsonl` | 644 | 1 | 9708ba48d328 | Section 3.4 (tests of the security statements; notebook 7.9) |
| `epyc9575f/e3_network.jsonl` | 13177 | 6 | 14d363eb26de | Section 4.10 (limited bandwidth; notebook 7.8) |
| `epyc9575f/e4_ciphertext.jsonl` | 5935 | 12 | e644704e5a16 | Section 3.4 (notebook 7.9) |
| `epyc9575f/e4_cost.jsonl` | 1540 | 3 | 90a16f507520 | Section 3.4 / 3.5 (notebook 7.9) |
| `epyc9575f/e4_distinguisher.jsonl` | 13450 | 20 | e0a15438b563 | Section 3.4 (distinguishing rates; notebook 7.9) |
| `epyc9575f/e4_fix.jsonl` | 841 | 2 | d3c7f0b795c0 | Section 4.6 (notebook 7.11) |
| `epyc9575f/e4_formation.jsonl` | 3300 | 5 | 528c258e0c10 | Section 3.4 (notebook 7.9) |
| `epyc9575f/e4_lambda.jsonl` | 93787 | 180 | 0d49e7a58d2b | Section 3.4 / 3.5 (notebook 7.9) |
| `epyc9575f/e4_noise.jsonl` | 2470 | 4 | f3c17f3a80f1 | Section 3.4 / 3.5 (security and mask experiments; notebook 7.9) |
| `epyc9575f/e5_partial_amplified_1e-2.json` | 21989 | 1 | 4db032e3e19d | Record written by `e5_stress.py` just before the line of `e5_stress.jsonl`; the line adds only the fields `hardware`, `script_sha256` and `time` |
| `epyc9575f/e5_partial_amplified_1e-2_unmasked.json` | 11298 | 1 | a68413ed4b57 | Record written by `e5_stress.py` just before the line of `e5_stress.jsonl`; the line adds only the fields `hardware`, `script_sha256` and `time` |
| `epyc9575f/e5_partial_amplified_1e-3.json` | 42106 | 1 | 71205ec887b8 | Record written by `e5_stress.py` just before the line of `e5_stress.jsonl`; the line adds only the fields `hardware`, `script_sha256` and `time` |
| `epyc9575f/e5_partial_amplified_1e-3_unmasked.json` | 12389 | 1 | 6b9b7e00249e | Record written by `e5_stress.py` just before the line of `e5_stress.jsonl`; the line adds only the fields `hardware`, `script_sha256` and `time` |
| `epyc9575f/e5_partial_boundary.json` | 714 | 1 | 08367becf807 | Record written by `e5_stress.py` just before the line of `e5_stress.jsonl`; the line adds only the fields `hardware`, `script_sha256` and `time` |
| `epyc9575f/e5_partial_masked.json` | 889 | 1 | 4edd2e583cd7 | Record written by `e5_stress.py` just before the line of `e5_stress.jsonl`; the line adds only the fields `hardware`, `script_sha256` and `time` |
| `epyc9575f/e5_partial_unmasked.json` | 352 | 1 | a1e8693e64e6 | Record written by `e5_stress.py` just before the line of `e5_stress.jsonl`; the line adds only the fields `hardware`, `script_sha256` and `time` |
| `epyc9575f/e5_stress.jsonl` | 91746 | 7 | 7330ef7fea38 | Table 20 (controlled failure study) |
| `epyc9575f/e6_bootstrap.jsonl` | 2225 | 4 | 31e988428726 | Table 30 |
| `epyc9575f/e8_softmax.jsonl` | 170954 | 14 | 8908c5c8fbef | Table 18 (validity of the softmax output; separate series, Section 4.5) |
| `epyc9575f/environment.json` | 4128 | 8 | 4c344127a1ad | Machine description |
| `epyc9575f/g2/e11_norm.jsonl` | 12466 | 16 | d3032e91d960 | Matched normalization comparison (Section 4.8; notebook 7.7) |
| `epyc9575f/g2/e12_coarse0.jsonl` | 1413 | 2 | 8655e9dc9ae6 | Section 4.6 (defect for a zero coarse mask) |
| `epyc9575f/g2/e12_partial_stages_p0.01.json` | 176609 | 1 | 20b74e4b6386 | Record written by the stage-localisation script just before the line of `g2/e12_stages.jsonl`; the line adds only the fields `hardware`, `script_sha256` and `time` |
| `epyc9575f/g2/e12_stages.jsonl` | 176896 | 1 | 224474c78aed | Section 4.6 (stage localisation of failures; notebook 7.11) |
| `epyc9575f/g2/e12_widths.jsonl` | 12426 | 24 | d230224096a7 | Section 4.6 (notebook 7.11) |
| `epyc9575f/g2/e13_security.jsonl` | 8451 | 6 | 3c7a7e1edf0e | Section 3.4 (notebook 7.9) |
| `epyc9575f/g2/e14_block.jsonl` | 10364 | 2 | 6e3458761f7b | Table 29 (bandwidth-limited rows) |
| `epyc9575f/g2/e15_mpmask.jsonl` | 48170 | 54 | df4f468a9d2c | Section 3.5 (limit on the masking parameter, exact decoder) |
| `epyc9575f/g2/e16_encrypted.jsonl` | 2893 | 2 | 940ecd33379d | Section 4.12 (sequence model, encrypted) |
| `epyc9575f/g2/e16_model.npz` | 1980 | 0 | a4113ab5f28b | Trained weights of the sequence model |
| `epyc9575f/g2/e16_simulation.json` | 680 | 23 | d8abe7f695d6 | Section 4.12 (sequence model, plaintext simulation) |
| `epyc9575f/g2/e17_malicious.jsonl` | 3770 | 5 | 5a1a2f7ac283 | Section 3.4 (tests of the security statements; notebook 7.9) |
| `epyc9575f/g2/e18_inputs.npz` | 28572 | 0 | c0c8c3e30689 | Inputs of the SPU block runs |
| `epyc9575f/g2/e18_spu_block.jsonl` | 24660 | 36 | cc65624ca61b | Section 4.12 (block with SPU; notebook 7.13) |
| `epyc9575f/g2/e23_fixcost.jsonl` | 1740 | 2 | ba8155acb9ad | Section 4.6 (cost of the correction) |
| `epyc9575f/g2/e6b_bootstrap.jsonl` | 2440 | 4 | 870e2d962e8c | Table 30 (further settings; notebook 7.8) |
| `epyc9575f/g2/stress_circuit_p0.01.mlir` | 25882 | 0 | 5b4df6b07d49 | Compiled stress-test circuit (MLIR text), written by the circuit-inspection script (notebook 7.11) |
| `epyc9575f/g2/stress_circuit_p1e-10.mlir` | 25882 | 0 | 5b4df6b07d49 | Compiled stress-test circuit (MLIR text), written by the circuit-inspection script (notebook 7.11) |
| `epyc9575f/paper/c13_table6_mean2.jsonl` | 110359 | 2 | f7f39e2ac482 | Table 15 |
| `epyc9575f/paper/c1_real.jsonl` | 1030 | 3 | bf5bc0db9adf | Table 19 (real TFHE circuits, correctness oracle) |
| `epyc9575f/paper/c2_index.jsonl` | 4124 | 4 | 7be3b38dd719 | Index-shift check (Section 3.3; notebook 7.1) |
| `epyc9575f/paper/c4_decoder.jsonl` | 22357 | 11 | ac7370720bff | Table 4 (decoder error against the finest table cell) |
| `epyc9575f/paper/c9_table10.jsonl` | 6633 | 4 | ccb285679600 | Table 10 |
| `epyc9575f/paper/c9_table10_chunk16.jsonl` | 5435 | 4 | 1506dc428eae | Table 12 |
| `epyc9575f/paper/c9_table6_d2048.jsonl` | 580249 | 4 | a7715c343a5b | Table 14 (d=2048) |
| `epyc9575f/paper/c9_table6_d4096.jsonl` | 1155192 | 4 | 497d13883b5c | Table 14 (d=4096) |
| `epyc9575f/paper/c9_table9.jsonl` | 16682 | 4 | 0508025cebdd | Table 9 |
| `epyc9575f/paper/c9_table9_chunk16.jsonl` | 22395 | 4 | 8ce63d68d06a | Table 11 |
| `epyc9575f/paper/softmax_n1024.jsonl` | 941 | 1 | b0c34eef28a6 | Table 17 (Section 4.5) |
| `epyc9575f/paper/softmax_n128.jsonl` | 6603 | 3 | df1f06b843f5 | Table 17 (softmax in one process; Section 4.5) |
| `epyc9575f/paper/softmax_n512.jsonl` | 1940 | 2 | eb540f025cbc | Tables 16 and 17 (Section 4.5) |
| `epyc9575f/paper/softmax_n64.jsonl` | 726 | 1 | 9767b5eb01a6 | Table 16 |
| `epyc9575f/paper/tables.jsonl` | 13274 | 16 | 2912fb782bb7 | Tables 6, 7, 8, 13 (notebook 7.2) |
| `epyc9575f/pip_main.txt` | 1309 | 45 | 366275b112c3 | Package versions (main environment) |
| `epyc9575f/pip_spu.txt` | 285 | 12 | 3b05e6c4a4cb | Package versions (SPU environment) |
| `epyc9575f/probe_mask.jsonl` | 3380 | 8 | a85d863e3c2b | Table 3 (masking parameter, decoding error) |
| `epyc9575f/run_status.tsv` | 5777 | 97 | 03253e6e9c5b | Job list of the machine |
| `lattice/c16_full.jsonl` | 6122 | 292 | fa0247ffc93d | Table 21 (lattice estimator, full mode) |
| `lattice/c16_rough.jsonl` | 4603 | 252 | 8228b0158a5b | Table 21 (lattice estimator, fast mode) |

## 4. Job index and log files
Every job is one process. The log is the standard output and error of that process; the exit code, the running time and the command are copied from `run_status.tsv`. All jobs of the two machines ended with exit code 0 (Section 2). Outputs that have no line in `run_status.tsv` are listed in Section 4.3.
### 4.1. Jobs of `epyc9575f` (AMD EPYC 9575F)
| Job | Exit | Seconds | Log | Command |
|---|---|---|---|---|
| `probe_mask` | 0 | 3 | `logs/epyc9575f/probe_mask.log` | `probe_mask.py` |
| `c4_decoder` | 0 | 22 | `logs/epyc9575f/c4_decoder.log` | `a100/c4_decoder_vs_cell.py --slots 1024 --trials 2 --out ../results/paper/c4_decoder.jsonl` |
| `c2_index` | 0 | 2 | `logs/epyc9575f/c2_index.log` | `a100/c2_index_check.py --samples 2000000 --out ../results/paper/c2_index.jsonl` |
| `t9` | 0 | 559 | `logs/epyc9575f/t9.log` | `bench_rosetta.py table9 --samples 64 --out ../results/paper/tables.jsonl` |
| `t9_fast` | 0 | 264 | `logs/epyc9575f/t9_fast.log` | `bench_rosetta.py pareto9 --samples 64 --out ../results/paper/tables.jsonl` |
| `t10` | 0 | 263 | `logs/epyc9575f/t10.log` | `bench_rosetta.py table10 --samples 32 --out ../results/paper/tables.jsonl` |
| `t6_d768` | 0 | 366 | `logs/epyc9575f/t6_d768.log` | `bench_rosetta.py table6 --dims 768 --s2 150,8192 --runs 5 --out ../results/paper/tables.jsonl` |
| `t9_rep` | 0 | 731 | `logs/epyc9575f/t9_rep.log` | `a100/c9_repeat_tables.py --table 9 --samples 8 --repeats 3 --out ../results/paper/c9_table9.jsonl` |
| `t10_rep` | 0 | 286 | `logs/epyc9575f/t10_rep.log` | `a100/c9_repeat_tables.py --table 10 --samples 8 --repeats 3 --out ../results/paper/c9_table10.jsonl` |
| `t9_chunk16` | 0 | 577 | `logs/epyc9575f/t9_chunk16.log` | `a100/c9_repeat_tables.py --table 9 --samples 64 --chunk 16 --repeats 1 --out ../results/paper/c9_table9_chunk16.jsonl` |
| `t10_chunk16` | 0 | 214 | `logs/epyc9575f/t10_chunk16.log` | `a100/c9_repeat_tables.py --table 10 --samples 32 --chunk 16 --repeats 1 --out ../results/paper/c9_table10_chunk16.jsonl` |
| `t6_d2048` | 0 | 246 | `logs/epyc9575f/t6_d2048.log` | `a100/c9_repeat_tables.py --table 6 --d 2048 --repeats 3 --out ../results/paper/c9_table6_d2048.jsonl` |
| `t6_d4096` | 0 | 244 | `logs/epyc9575f/t6_d4096.log` | `a100/c9_repeat_tables.py --table 6 --d 4096 --repeats 3 --out ../results/paper/c9_table6_d4096.jsonl` |
| `t6_mean2` | 0 | 119 | `logs/epyc9575f/t6_mean2.log` | `a100/c9_repeat_tables.py --table 6 --s2 150 --mean 2.0 --repeats 3 --out ../results/paper/c13_table6_mean2.jsonl` |
| `softmax_n64` | 0 | 114 | `logs/epyc9575f/softmax_n64.log` | `bench_rosetta.py table4 --n 64 --M 8 --out ../results/paper/softmax_n64.jsonl` |
| `softmax_n128` | 0 | 1485 | `logs/epyc9575f/softmax_n128.log` | `a100/c6_softmax_repeat.py --n 128 --R 8,16,32 --repeats 3 --out ../results/paper/softmax_n128.jsonl` |
| `softmax_n512` | 0 | 820 | `logs/epyc9575f/softmax_n512.log` | `a100/c6_softmax_repeat.py --n 512 --R 8,16 --repeats 1 --out ../results/paper/softmax_n512.jsonl` |
| `softmax_n1024` | 0 | 760 | `logs/epyc9575f/softmax_n1024.log` | `a100/c6_softmax_repeat.py --n 1024 --R 8 --repeats 1 --out ../results/paper/softmax_n1024.jsonl` |
| `stress_run1` | 0 | 114 | `logs/epyc9575f/stress_run1.log` | `stress.py 8 8 16 30 --cpu` |
| `stress_run2` | 0 | 216 | `logs/epyc9575f/stress_run2.log` | `stress.py 8 8 16 60 --cpu` |
| `stress_run3` | 0 | 232 | `logs/epyc9575f/stress_run3.log` | `stress2.py 8 8 16 60 1e-14 mono` |
| `c1_exp_soft_s7` | 0 | 607 | `logs/epyc9575f/c1_exp_soft_s7.log` | `a100/c1_stress_final.py --circuit exp_soft --chunk 16 --elements 1000000 --seed 7 --max_seconds 600 --rerun 3 --out ../results/paper/c1_real.jsonl` |
| `c1_exp_soft_s8` | 0 | 612 | `logs/epyc9575f/c1_exp_soft_s8.log` | `a100/c1_stress_final.py --circuit exp_soft --chunk 16 --elements 1000000 --seed 8 --max_seconds 600 --rerun 3 --out ../results/paper/c1_real.jsonl` |
| `c1_rsqrt_norm_s7` | 0 | 622 | `logs/epyc9575f/c1_rsqrt_norm_s7.log` | `a100/c1_stress_final.py --circuit rsqrt_norm --chunk 1 --elements 1000000 --seed 7 --max_seconds 600 --rerun 3 --out ../results/paper/c1_real.jsonl` |
| `e1_hybrid` | 0 | 209 | `logs/epyc9575f/e1_hybrid.log` | `e1_matched.py hybrid` |
| `e1_baseline` | 0 | 56 | `logs/epyc9575f/e1_baseline.log` | `e1_matched.py baseline` |
| `e3_rsqrt_unshaped` | 0 | 26 | `logs/epyc9575f/e3_rsqrt_unshaped.log` | `e3_network.py unshaped rsqrt` |
| `e3_gelu_unshaped` | 0 | 32 | `logs/epyc9575f/e3_gelu_unshaped.log` | `e3_network.py unshaped gelu` |
| `e3_rsqrt_1gbit` | 0 | 32 | `logs/epyc9575f/e3_rsqrt_1gbit.log` | `e3_network.py 1gbit rsqrt` |
| `e3_gelu_1gbit` | 0 | 40 | `logs/epyc9575f/e3_gelu_1gbit.log` | `e3_network.py 1gbit gelu` |
| `e3_rsqrt_100mbit` | 0 | 80 | `logs/epyc9575f/e3_rsqrt_100mbit.log` | `e3_network.py 100mbit rsqrt` |
| `e3_gelu_100mbit` | 0 | 96 | `logs/epyc9575f/e3_gelu_100mbit.log` | `e3_network.py 100mbit gelu` |
| `e6_boot_32768` | 0 | 17 | `logs/epyc9575f/e6_boot_32768.log` | `e6_bootstrap.py 32768` |
| `e4_lambda` | 0 | 24 | `logs/epyc9575f/e4_lambda.log` | `e4_security.py lambda` |
| `e2_spu_unshaped` | 0 | 49 | `logs/epyc9575f/e2_spu_unshaped.log` | `e2_twoparty.py unshaped` |
| `e10_model` | 0 | 10 | `logs/epyc9575f/e10_model.log` | `e10_model.py` |
| `e10_encrypted_0` | 0 | 476 | `logs/epyc9575f/e10_encrypted_0.log` | `e10_encrypted.py 0` |
| `e11_norm_150_hybrid` | 0 | 85 | `logs/epyc9575f/e11_norm_150_hybrid.log` | `e11_matched_ops.py norm 150 hybrid` |
| `e11_norm_150_ckks119_t2` | 0 | 9 | `logs/epyc9575f/e11_norm_150_ckks119_t2.log` | `e11_matched_ops.py norm 150 ckks 119 2` |
| `e11_norm_8192_hybrid` | 0 | 87 | `logs/epyc9575f/e11_norm_8192_hybrid.log` | `e11_matched_ops.py norm 8192 hybrid` |
| `e11_norm_8192_ckks119_t2` | 0 | 9 | `logs/epyc9575f/e11_norm_8192_ckks119_t2.log` | `e11_matched_ops.py norm 8192 ckks 119 2` |
| `e2_spu_1gbit` | 0 | 50 | `logs/epyc9575f/e2_spu_1gbit.log` | `e2_twoparty.py 1gbit` |
| `e2_spu_100mbit` | 0 | 60 | `logs/epyc9575f/e2_spu_100mbit.log` | `e2_twoparty.py 100mbit` |
| `e14_block_1gbit` | 0 | 553 | `logs/epyc9575f/e14_block_1gbit.log` | `e14_block_network.py 1gbit 2` |
| `e15_lambda` | 0 | 10 | `logs/epyc9575f/e15_lambda.log` | `e15_mpmask.py lambda` |
| `e19_0` | 0 | 34 | `logs/epyc9575f/e19_0.log` | `e19_opcost.py '1/x[0.01,10]'` |
| `e19_1` | 0 | 34 | `logs/epyc9575f/e19_1.log` | `e19_opcost.py '1/x[0.01,100]'` |
| `e19_2` | 0 | 32 | `logs/epyc9575f/e19_2.log` | `e19_opcost.py '1/sqrt(x)[0.01,10]'` |
| `e19_3` | 0 | 35 | `logs/epyc9575f/e19_3.log` | `e19_opcost.py '1/sqrt(x)[0.01,100]'` |
| `e19_4` | 0 | 33 | `logs/epyc9575f/e19_4.log` | `e19_opcost.py GELU` |
| `e19_5` | 0 | 33 | `logs/epyc9575f/e19_5.log` | `e19_opcost.py SiLU` |
| `e19_6` | 0 | 121 | `logs/epyc9575f/e19_6.log` | `e19_opcost.py softmax-n64` |
| `e19_8` | 0 | 26 | `logs/epyc9575f/e19_8.log` | `e19_opcost.py RMSNorm-d768` |
| `e19_9` | 0 | 26 | `logs/epyc9575f/e19_9.log` | `e19_opcost.py LayerNorm-d768` |
| `e4_formation` | 0 | 2 | `logs/epyc9575f/e4_formation.log` | `e4_security.py formation` |
| `e4_noise` | 0 | 8 | `logs/epyc9575f/e4_noise.log` | `e4_security.py noise` |
| `e4_distinguisher` | 0 | 4 | `logs/epyc9575f/e4_distinguisher.log` | `e4_security.py distinguisher` |
| `e4_ciphertext` | 0 | 88 | `logs/epyc9575f/e4_ciphertext.log` | `e4_security.py ciphertext` |
| `e4_fix` | 0 | 54 | `logs/epyc9575f/e4_fix.log` | `e4_security.py fix` |
| `e13_security` | 0 | 11 | `logs/epyc9575f/e13_security.log` | `e13_security.py` |
| `e17_malicious` | 0 | 152 | `logs/epyc9575f/e17_malicious.log` | `e17_malicious.py` |
| `e3_malicious` | 0 | 44 | `logs/epyc9575f/e3_malicious.log` | `e3_network.py unshaped malicious` |
| `e6_boot_4096` | 0 | 10 | `logs/epyc9575f/e6_boot_4096.log` | `e6_bootstrap.py 4096` |
| `e6b_boot_0` | 0 | 0 | `logs/epyc9575f/e6b_boot_0.log` | `e6b_bootstrap.py 4096 4 50 1` |
| `e6b_boot_1` | 0 | 0 | `logs/epyc9575f/e6b_boot_1.log` | `e6b_bootstrap.py 4096 3 50 2` |
| `e6b_boot_2` | 0 | 7 | `logs/epyc9575f/e6b_boot_2.log` | `e6b_bootstrap.py 16 3 50 1` |
| `e6b_boot_3` | 0 | 8 | `logs/epyc9575f/e6b_boot_3.log` | `e6b_bootstrap.py 4096 3 59 1` |
| `e6_sweep` | 0 | 21 | `logs/epyc9575f/e6_sweep.log` | `e6_bootstrap.py 4096 sweep` |
| `e14_block_100mbit` | 0 | 1034 | `logs/epyc9575f/e14_block_100mbit.log` | `e14_block_network.py 100mbit 4` |
| `e10_encrypted_1` | 0 | 482 | `logs/epyc9575f/e10_encrypted_1.log` | `e10_encrypted.py 1` |
| `e18_prepare` | 0 | 3 | `logs/epyc9575f/e18_prepare.log` | `e18_prepare.py` |
| `e18_spu_unshaped` | 0 | 63 | `logs/epyc9575f/e18_spu_unshaped.log` | `e18_spu_block.py unshaped` |
| `e18_spu_1gbit` | 0 | 71 | `logs/epyc9575f/e18_spu_1gbit.log` | `e18_spu_block.py 1gbit` |
| `e18_spu_100mbit` | 0 | 148 | `logs/epyc9575f/e18_spu_100mbit.log` | `e18_spu_block.py 100mbit` |
| `e16_model` | 0 | 5 | `logs/epyc9575f/e16_model.log` | `e16_model.py` |
| `e12_inspect` | 0 | 4 | `logs/epyc9575f/e12_inspect.log` | `e12_inspect.py` |
| `e12_widths` | 0 | 3 | `logs/epyc9575f/e12_widths.log` | `e12_widths.py` |
| `e5_masked` | 0 | 905 | `logs/epyc9575f/e5_masked.log` | `e5_stress.py masked 900` |
| `e5_unmasked` | 0 | 903 | `logs/epyc9575f/e5_unmasked.log` | `e5_stress.py unmasked 900` |
| `e5_boundary` | 0 | 604 | `logs/epyc9575f/e5_boundary.log` | `e5_stress.py boundary 600` |
| `e5_amplified_1e-2` | 0 | 612 | `logs/epyc9575f/e5_amplified_1e-2.log` | `e5_stress.py amplified_1e-2 600` |
| `e5_amplified_1e-2_unmasked` | 0 | 710 | `logs/epyc9575f/e5_amplified_1e-2_unmasked.log` | `e5_stress.py amplified_1e-2_unmasked 700` |
| `e5_amplified_1e-3` | 0 | 1507 | `logs/epyc9575f/e5_amplified_1e-3.log` | `e5_stress.py amplified_1e-3 1500` |
| `e5_amplified_1e-3_unmasked` | 0 | 1502 | `logs/epyc9575f/e5_amplified_1e-3_unmasked.log` | `e5_stress.py amplified_1e-3_unmasked 1500` |
| `e12_stages` | 0 | 2403 | `logs/epyc9575f/e12_stages.log` | `e12_stages.py 0.01 2400` |
| `e12_coarse0_inv100` | 0 | 110 | `logs/epyc9575f/e12_coarse0_inv100.log` | `e12_coarse0.py inv100 16` |
| `e12_coarse0_norm150` | 0 | 301 | `logs/epyc9575f/e12_coarse0_norm150.log` | `e12_coarse0.py norm150 4` |
| `e8_softmax_64` | 0 | 346 | `logs/epyc9575f/e8_softmax_64.log` | `e8_softmax.py 64 8 3` |
| `e8_softmax_128_8` | 0 | 497 | `logs/epyc9575f/e8_softmax_128_8.log` | `e8_softmax.py 128 8 3` |
| `e8_softmax_128_16` | 0 | 543 | `logs/epyc9575f/e8_softmax_128_16.log` | `e8_softmax.py 128 16 3` |
| `e8_softmax_128_32` | 0 | 611 | `logs/epyc9575f/e8_softmax_128_32.log` | `e8_softmax.py 128 32 3` |
| `e8_softmax_512_8` | 0 | 487 | `logs/epyc9575f/e8_softmax_512_8.log` | `e8_softmax.py 512 8 1` |
| `e8_softmax_512_16` | 0 | 511 | `logs/epyc9575f/e8_softmax_512_16.log` | `e8_softmax.py 512 16 1` |
| `e23_fix_inv100` | 0 | 181 | `logs/epyc9575f/e23_fix_inv100.log` | `e23_fixcost.py inv100` |
| `e23_fix_norm150` | 0 | 125 | `logs/epyc9575f/e23_fix_norm150.log` | `e23_fixcost.py norm150` |
| `e16_encrypted` | 0 | 479 | `logs/epyc9575f/e16_encrypted.log` | `e16_encrypted.py 0 1` |

### 4.2. Jobs of `epyc9555` (AMD EPYC 9555)
| Job | Exit | Seconds | Log | Command |
|---|---|---|---|---|
| `e8_softmax_64` | 0 | 316 | `logs/epyc9555/e8_softmax_64.log` | `e8_softmax.py 64 8 3` |
| `e8_softmax_128_8` | 0 | 409 | `logs/epyc9555/e8_softmax_128_8.log` | `e8_softmax.py 128 8 3` |
| `e19_0` | 0 | 34 | `logs/epyc9555/e19_0.log` | `e19_opcost.py '1/x[0.01,10]'` |
| `e19_1` | 0 | 34 | `logs/epyc9555/e19_1.log` | `e19_opcost.py '1/x[0.01,100]'` |
| `e19_2` | 0 | 35 | `logs/epyc9555/e19_2.log` | `e19_opcost.py '1/sqrt(x)[0.01,10]'` |
| `e19_3` | 0 | 34 | `logs/epyc9555/e19_3.log` | `e19_opcost.py '1/sqrt(x)[0.01,100]'` |
| `e19_4` | 0 | 34 | `logs/epyc9555/e19_4.log` | `e19_opcost.py 'GELU'` |
| `e19_5` | 0 | 34 | `logs/epyc9555/e19_5.log` | `e19_opcost.py 'SiLU'` |
| `e19_6` | 0 | 120 | `logs/epyc9555/e19_6.log` | `e19_opcost.py 'softmax-n64'` |
| `e19_8` | 0 | 27 | `logs/epyc9555/e19_8.log` | `e19_opcost.py 'RMSNorm-d768'` |
| `e19_9` | 0 | 27 | `logs/epyc9555/e19_9.log` | `e19_opcost.py 'LayerNorm-d768'` |
| `e11_norm_150_hybrid` | 0 | 85 | `logs/epyc9555/e11_norm_150_hybrid.log` | `e11_matched_ops.py norm 150 hybrid` |
| `e11_norm_8192_hybrid` | 0 | 86 | `logs/epyc9555/e11_norm_8192_hybrid.log` | `e11_matched_ops.py norm 8192 hybrid` |
| `e11_softmax_64` | 0 | 18 | `logs/epyc9555/e11_softmax_64.log` | `e11_matched_ops.py softmax 64 8` |
| `e11_softmax_128` | 0 | 19 | `logs/epyc9555/e11_softmax_128.log` | `e11_matched_ops.py softmax 128 8` |
| `e20_spu` | 0 | 60 | `logs/epyc9555/e20_spu.log` | `e20_spu_client.py unshaped` |
| `e19_7` | 0 | 397 | `logs/epyc9555/e19_7.log` | `e19_opcost.py softmax-n512` |
| `e14x_1gbit_4` | 0 | 528 | `logs/epyc9555/e14x_1gbit_4.log` | `e14_block_network.py 1gbit 4` |
| `e14x_100mbit_2` | 0 | 1025 | `logs/epyc9555/e14x_100mbit_2.log` | `e14_block_network.py 100mbit 2` |
| `baseline_poly` | 0 | 12 | `logs/epyc9555/baseline_poly.log` | `baseline_ckks_poly.py --out ../results/paper/baseline_ckks_poly.jsonl` |
| `c5_newton` | 0 | 52 | `logs/epyc9555/c5_newton.log` | `a100/c5_baseline_newton.py --out ../results/paper/c5_newton.jsonl` |
| `e11_norm_150_ckks119_t4` | 0 | 12 | `logs/epyc9555/e11_norm_150_ckks119_t4.log` | `e11_matched_ops.py norm 150 ckks 119 4` |
| `e11_norm_150_ckks495_t2` | 0 | 14 | `logs/epyc9555/e11_norm_150_ckks495_t2.log` | `e11_matched_ops.py norm 150 ckks 495 2` |
| `e11_norm_150_ckks495_t4` | 0 | 19 | `logs/epyc9555/e11_norm_150_ckks495_t4.log` | `e11_matched_ops.py norm 150 ckks 495 4` |
| `e11_norm_8192_ckks119_t4` | 0 | 12 | `logs/epyc9555/e11_norm_8192_ckks119_t4.log` | `e11_matched_ops.py norm 8192 ckks 119 4` |
| `e11_norm_8192_ckks495_t2` | 0 | 14 | `logs/epyc9555/e11_norm_8192_ckks495_t2.log` | `e11_matched_ops.py norm 8192 ckks 495 2` |
| `e11_norm_8192_ckks495_t4` | 0 | 19 | `logs/epyc9555/e11_norm_8192_ckks495_t4.log` | `e11_matched_ops.py norm 8192 ckks 495 4` |
| `comm_measure` | 0 | 27 | `logs/epyc9555/comm_measure.log` | `comm_measure.py` |
| `c8_comm` | 0 | 3 | `logs/epyc9555/c8_comm.log` | `a100/c8_comm_opt.py --depth 12 --out ../results/paper/c8_comm.jsonl` |
| `c8c_levels` | 0 | 3 | `logs/epyc9555/c8c_levels.log` | `a100/c8c_levels.py --depth 12 --out ../results/paper/c8c_levels.jsonl` |
| `c8d_compress` | 0 | 43 | `logs/epyc9555/c8d_compress.log` | `a100/c8d_tfhe_compress.py --B 9 --chunk 16 --out ../results/paper/c8d.jsonl` |
| `c8e_pack_1024` | 0 | 1 | `logs/epyc9555/c8e_pack_1024.log` | `a100/c8e_pack.py --n 1024 --slots 32768 --depth 12 --out ../results/paper/c8e_1024.jsonl` |
| `c8e_pack_512` | 0 | 1 | `logs/epyc9555/c8e_pack_512.log` | `a100/c8e_pack.py --n 512 --slots 32768 --depth 12 --out ../results/paper/c8e_512.jsonl` |
| `c12_pbs_norm` | 0 | 13 | `logs/epyc9555/c12_pbs_norm.log` | `a100/c12_pbs_norm.py --out ../results/paper/c12.jsonl` |
| `c5d_prod` | 0 | 56 | `logs/epyc9555/c5d_prod.log` | `a100/c5d_compare_switch.py --mode prod --nv 8,64,256 --out ../results/paper/c5d_prod.jsonl` |
| `e10_encrypted_3` | 0 | 475 | `logs/epyc9555/e10_encrypted_3.log` | `e10_encrypted.py 3` |
| `e10_encrypted_5` | 0 | 465 | `logs/epyc9555/e10_encrypted_5.log` | `e10_encrypted.py 5` |
| `e10_encrypted_6` | 0 | 469 | `logs/epyc9555/e10_encrypted_6.log` | `e10_encrypted.py 6` |
| `e10_encrypted_7` | 0 | 469 | `logs/epyc9555/e10_encrypted_7.log` | `e10_encrypted.py 7` |
| `e10_encrypted_8` | 0 | 454 | `logs/epyc9555/e10_encrypted_8.log` | `e10_encrypted.py 8` |
| `e10_encrypted_9` | 0 | 463 | `logs/epyc9555/e10_encrypted_9.log` | `e10_encrypted.py 9` |
| `e24_lambda_full` | 0 | 357 | `logs/epyc9555/e24_lambda_full.log` | `e24_lambda_full.py` |
| `e8_softmax_1024_8` | 0 | 719 | `logs/epyc9555/e8_softmax_1024_8.log` | `e8_softmax.py 1024 8 1` |
| `security_report` | 0 | 3 | `logs/epyc9555/security_report.log` | `security_report.py` |
| `c1_rsqrt_norm_s8` | 0 | 605 | `logs/epyc9555/c1_rsqrt_norm_s8.log` | `a100/c1_stress_final.py --circuit rsqrt_norm --chunk 1 --elements 1000000 --seed 8 --max_seconds 600 --rerun 3 --out ../results/paper/c1_real.jsonl` |
| `c1_inv100_s7` | 0 | 620 | `logs/epyc9555/c1_inv100_s7.log` | `a100/c1_stress_final.py --circuit inv100 --chunk 4 --elements 1000000 --seed 7 --max_seconds 600 --rerun 3 --out ../results/paper/c1_real.jsonl` |
| `c1_gelu11_s7` | 0 | 613 | `logs/epyc9555/c1_gelu11_s7.log` | `a100/c1_stress_final.py --circuit gelu11 --chunk 4 --elements 1000000 --seed 7 --max_seconds 600 --rerun 3 --out ../results/paper/c1_real.jsonl` |
| `e15_flood` | 0 | 4 | `logs/epyc9555/e15_flood.log` | `e15_mpmask.py flood` |
| `e25_ckks_boot_3` | 0 | 238 | `logs/epyc9555/e25_ckks_boot_3.log` | `e25_block_ckks_boot.py 3 --weights ../results/e10_model.npz --out ../results/e25_block_ckks_boot.jsonl` |

### 4.3. Outputs without a line in `run_status.tsv`
* `results/lattice/c16_rough.jsonl`, `c16_full.jsonl`: output of `c16_lattice_estimate.py` (fast and full mode of the lattice estimator). Notebook jobs `c16_rough` and `c16_full`.
* `results/epyc9555/e25_block_ckks_boot.jsonl`: four records, test indices 3, 5, 6 and 7, of the block in pure CKKS with bootstrapping. Index 3 was run as job `e25_ckks_boot_3` (`logs/epyc9555/e25_ckks_boot_3.log`), indices 5, 6 and 7 in one further process (`logs/epyc9555/e25_ckks_boot_rest.log`; the copy of this log that was saved ends inside the run of sample 7, whose record, time-stamped 22:18, is complete in the result file). The notebook runs the four as separate jobs `e25_ckks_boot_<i>`.
* `results/epyc9555/e25_ckks_vs_hybrid.csv`, `r13_breakeven.csv`, `r13_layers.csv`: derived tables written by the notebook cells that join the records of the block runs and by `r13_cost_model.py`. The cost model reads the timings from the result archive of the main server and the bootstrapping records; it was run once on the finished archive.
* `env_check.py` prints the environment and writes no result file.
## 5. Values read from the result files
### 5.1 Correctness oracle: elements checked
The oracle recomputes the exact integer circuit of every TFHE call and counts the elements for which the TFHE output differs. `elements` and `bad` are summed over all records of the file that carry an oracle entry.
| Experiment | Machine | Elements checked | Mismatches |
|---|---|---|---|
| Table 14, d=2048 and d=4096 | epyc9575f | 24 | 0 |
| Table 15 | epyc9575f | 6 | 0 |
| Table 9 | epyc9575f | 120 | 0 |
| Table 10 | epyc9575f | 96 | 0 |
| Table 11 | epyc9575f | 264 | 0 |
| Table 12 | epyc9575f | 128 | 0 |
| Table 19 (real circuits) | epyc9575f | 1570 | 0 |
| Table 19 (real circuits) | epyc9555 | 270 | 0 |
| Table 19 (real circuits), both machines |  | 1840 | 0 |
| Table 17 (softmax, larger settings) | epyc9575f | 3246 | 0 |
| **Sum of the rows above (further runs)** |  | 5724 | 0 |

The sum of the rows is 5724 checked elements with 0 mismatches. The Correctness-oracle paragraph of the manuscript states 5724 further checked elements with 0 mismatches for Tables 14, 15, 9, 10, 11, 12, 19 and 17; the figure 5724 is typed from the manuscript, the sum is computed from the files.
### 5.2 Softmax
Records of `paper/softmax_n*.jsonl` (main server) and `e8_softmax.jsonl` (both machines). `precision` is −log2 of the root mean squared absolute error, `max err` the largest absolute error, `latency` the wall-clock time of one run.
| Source | n | R | seed | CKKS depth | Newton steps per round | latency (s) | precision (bits) | max err | oracle elements / mismatches |
|---|---|---|---|---|---|---|---|---|---|
| e8 / epyc9575f | 64 | 8 | 3 | 18 | [1,1,1] | 115.4 | 19.59 | 8.64e-06 | 67 / 0 |
| e8 / epyc9575f | 64 | 8 | 4 | 18 | [1,1,1] | 112.5 | 19.36 | 1.03e-05 | 67 / 0 |
| e8 / epyc9575f | 64 | 8 | 5 | 18 | [1,1,1] | 109.3 | 18.37 | 1.83e-05 | 67 / 0 |
| e8 / epyc9575f | 128 | 8 | 3 | 18 | [1,1,1] | 163.8 | 20.08 | 7.38e-06 | 131 / 0 |
| e8 / epyc9575f | 128 | 8 | 4 | 18 | [1,1,1] | 156.6 | 20.52 | 4.43e-06 | 131 / 0 |
| e8 / epyc9575f | 128 | 8 | 5 | 18 | [1,1,1] | 167.3 | 19.85 | 8.53e-06 | 131 / 0 |
| e8 / epyc9575f | 128 | 16 | 3 | 24 | [1,1,1,1] | 179.0 | 19.04 | 1.72e-05 | 132 / 0 |
| e8 / epyc9575f | 128 | 16 | 4 | 24 | [1,1,1,1] | 180.0 | 19.99 | 8.06e-06 | 132 / 0 |
| e8 / epyc9575f | 128 | 16 | 5 | 24 | [1,1,1,1] | 175.2 | 19.11 | 1.46e-05 | 132 / 0 |
| e8 / epyc9575f | 128 | 32 | 3 | 28 | [1,1,1,1,0] | 206.3 | 14.91 | 1.60e-04 | 133 / 0 |
| e8 / epyc9575f | 128 | 32 | 4 | 28 | [1,1,1,1,0] | 199.3 | 15.76 | 7.71e-05 | 133 / 0 |
| e8 / epyc9575f | 128 | 32 | 5 | 28 | [1,1,1,1,0] | 196.5 | 15.04 | 1.69e-04 | 133 / 0 |
| e8 / epyc9575f | 512 | 8 | 3 | 18 | [1,1,1] | 477.8 | 21.58 | 2.97e-06 | 515 / 0 |
| e8 / epyc9575f | 512 | 16 | 3 | 24 | [1,1,1,1] | 501.8 | 20.91 | 6.02e-06 | 516 / 0 |
| e8 / epyc9555 | 64 | 8 | 3 | 18 | [1,1,1] | 101.7 | 19.58 | 8.67e-06 | 67 / 0 |
| e8 / epyc9555 | 64 | 8 | 4 | 18 | [1,1,1] | 100.8 | 19.35 | 1.04e-05 | 67 / 0 |
| e8 / epyc9555 | 64 | 8 | 5 | 18 | [1,1,1] | 103.5 | 18.37 | 1.83e-05 | 67 / 0 |
| e8 / epyc9555 | 128 | 8 | 3 | 18 | [1,1,1] | 135.4 | 20.09 | 7.36e-06 | 131 / 0 |
| e8 / epyc9555 | 128 | 8 | 4 | 18 | [1,1,1] | 134.1 | 20.55 | 4.33e-06 | 131 / 0 |
| e8 / epyc9555 | 128 | 8 | 5 | 18 | [1,1,1] | 130.2 | 19.84 | 8.61e-06 | 131 / 0 |
| e8 / epyc9555 | 1024 | 8 | 3 | 18 | [1,1,1] | 708.6 | 20.63 | 4.42e-06 | 1027 / 0 |

| File (main server) | n | R | seed | latency (s) | precision (bits) | max err | oracle elements / mismatches |
|---|---|---|---|---|---|---|---|
| softmax_n64 | 64 | 8 |  | 105.5 | 19.59 |  | 67 / 0 |
| softmax_n128 | 128 | 8 | 3 | 150.6 | 20.07 | 7.49e-06 | 131 / 0 |
| softmax_n128 | 128 | 8 | 4 | 144.9 | 20.55 | 4.32e-06 | 131 / 0 |
| softmax_n128 | 128 | 8 | 5 | 146.9 | 19.83 | 8.70e-06 | 131 / 0 |
| softmax_n128 | 128 | 16 | 3 | 157.2 | 19.05 | 1.70e-05 | 132 / 0 |
| softmax_n128 | 128 | 16 | 4 | 171.6 | 20.01 | 7.97e-06 | 132 / 0 |
| softmax_n128 | 128 | 16 | 5 | 152.8 | 19.10 | 1.46e-05 | 132 / 0 |
| softmax_n128 | 128 | 32 | 3 | 183.4 | 14.91 | 1.60e-04 | 133 / 0 |
| softmax_n128 | 128 | 32 | 4 | 176.8 | 15.76 | 7.71e-05 | 133 / 0 |
| softmax_n128 | 128 | 32 | 5 | 176.9 | 15.04 | 1.69e-04 | 133 / 0 |
| softmax_n512 | 512 | 8 | 3 | 394.5 | 21.59 | 2.86e-06 | 515 / 0 |
| softmax_n512 | 512 | 16 | 3 | 409.2 | 21.01 | 6.25e-06 | 516 / 0 |
| softmax_n1024 | 1024 | 8 | 3 | 751.2 | 20.56 | 4.42e-06 | 1027 / 0 |

The tables of the paper that report the latency and precision of the single runs at n = 64, 128, 512 and 1024 use the second table (`paper/softmax_n*.jsonl`). `e8_softmax.jsonl` is a separate series that stores the validity metrics of the output (Table 18); its runs are separate runs, and their latencies differ from those of the first table.
### 5.3 Operator cost per call (`e19_opcost.jsonl`, EPYC 9555 and EPYC 9575F)
| Machine | Operator | Elements | Messages | Client→server (MB) | Server→client (MB) | Total (MB) | Client CPU (s) | Wall time (s) | Precision (bits) |
|---|---|---|---|---|---|---|---|---|---|
| epyc9575f | 1/x[0.01,10] | 8 | 5 | 32.6 | 16.0 | 48.6 | 3.5 | 28.0 | 10.22 |
| epyc9575f | 1/x[0.01,100] | 8 | 5 | 32.6 | 16.0 | 48.6 | 3.4 | 28.3 | 10.71 |
| epyc9575f | 1/sqrt(x)[0.01,10] | 8 | 5 | 32.6 | 16.0 | 48.6 | 4.2 | 25.8 | 12.30 |
| epyc9575f | 1/sqrt(x)[0.01,100] | 8 | 5 | 32.6 | 16.0 | 48.6 | 3.1 | 28.4 | 12.75 |
| epyc9575f | GELU | 8 | 11 | 118.1 | 19.9 | 138.0 | 7.8 | 28.3 | 19.51 |
| epyc9575f | SiLU | 8 | 11 | 118.1 | 19.9 | 138.0 | 6.6 | 28.4 | 19.87 |
| epyc9575f | softmax-n64 | 64 | 22 | 216.2 | 83.4 | 299.6 | 10.7 | 110.4 | 19.60 |
| epyc9575f | RMSNorm-d768 | 768 | 5 | 36.1 | 16.9 | 53.0 | 1.2 | 20.8 | 26.23 |
| epyc9575f | LayerNorm-d768 | 768 | 5 | 36.1 | 16.9 | 53.0 | 1.2 | 21.0 | 26.13 |
| epyc9555 | 1/x[0.01,10] | 8 | 5 | 32.6 | 16.0 | 48.6 | 4.6 | 27.4 | 10.22 |
| epyc9555 | 1/x[0.01,100] | 8 | 5 | 32.6 | 16.0 | 48.6 | 3.7 | 27.2 | 10.71 |
| epyc9555 | 1/sqrt(x)[0.01,10] | 8 | 5 | 32.6 | 16.0 | 48.6 | 3.2 | 28.9 | 12.30 |
| epyc9555 | 1/sqrt(x)[0.01,100] | 8 | 5 | 32.6 | 16.0 | 48.6 | 3.7 | 27.3 | 12.75 |
| epyc9555 | GELU | 8 | 11 | 118.1 | 19.9 | 138.0 | 8.3 | 28.8 | 19.51 |
| epyc9555 | SiLU | 8 | 11 | 118.1 | 19.9 | 138.0 | 9.8 | 28.5 | 19.80 |
| epyc9555 | softmax-n64 | 64 | 22 | 216.2 | 83.4 | 299.6 | 11.9 | 108.3 | 19.59 |
| epyc9555 | RMSNorm-d768 | 768 | 5 | 36.1 | 16.9 | 53.0 | 1.0 | 21.5 | 26.17 |
| epyc9555 | LayerNorm-d768 | 768 | 5 | 36.1 | 16.9 | 53.0 | 0.7 | 21.0 | 26.26 |
| epyc9555 | softmax-n512 | 512 | 22 | 252.9 | 230.2 | 483.2 | 8.2 | 385.3 | 21.56 |

### 5.4 Two-party baseline, SPU 0.9.5 CHEETAH
| Machine | File | Link | Operator | Field | Elements | Online time (s) | Wire (MB) | Precision (bits) |
|---|---|---|---|---|---|---|---|---|
| epyc9555 | e20_spu_client | unshaped | GELU | FM64 | 8 | 2.11 | 15.6 | 15.9 |
| epyc9555 | e20_spu_client | unshaped | GELU | FM128 | 8 | 2.34 | 25.2 | 15.9 |
| epyc9555 | e20_spu_client | unshaped | SiLU | FM64 | 8 | 1.89 | 14.4 | 10.0 |
| epyc9555 | e20_spu_client | unshaped | SiLU | FM128 | 8 | 2.14 | 23.0 | 10.1 |
| epyc9555 | e20_spu_client | unshaped | 1/x[0.01,10] | FM64 | 8 | 0.99 | 5.2 | 18.3 |
| epyc9555 | e20_spu_client | unshaped | 1/x[0.01,10] | FM128 | 8 | 1.19 | 6.9 | 18.9 |
| epyc9555 | e20_spu_client | unshaped | 1/x[0.01,100] | FM64 | 8 | 0.93 | 5.2 | 18.9 |
| epyc9555 | e20_spu_client | unshaped | 1/x[0.01,100] | FM128 | 8 | 1.09 | 6.9 | 22.8 |
| epyc9555 | e20_spu_client | unshaped | 1/sqrt(x)[0.01,10] | FM64 | 8 | 0.85 | 4.1 | 14.0 |
| epyc9555 | e20_spu_client | unshaped | 1/sqrt(x)[0.01,10] | FM128 | 8 | 1.19 | 4.9 | 15.0 |
| epyc9555 | e20_spu_client | unshaped | 1/sqrt(x)[0.01,100] | FM64 | 8 | 0.86 | 4.0 | 16.0 |
| epyc9555 | e20_spu_client | unshaped | 1/sqrt(x)[0.01,100] | FM128 | 8 | 1.08 | 4.9 | 17.1 |
| epyc9555 | e20_spu_client | unshaped | softmax-n64 | FM64 | 64 | 1.92 | 14.5 | 12.8 |
| epyc9555 | e20_spu_client | unshaped | softmax-n64 | FM128 | 64 | 2.16 | 23.3 | 12.7 |
| epyc9555 | e20_spu_client | unshaped | softmax-n512 | FM64 | 512 | 1.98 | 15.1 | 15.7 |
| epyc9555 | e20_spu_client | unshaped | softmax-n512 | FM128 | 512 | 2.30 | 24.7 | 15.8 |
| epyc9555 | e20_spu_client | unshaped | RMSNorm-d768 | FM64 | 768 | 0.65 | 3.5 | 11.3 |
| epyc9555 | e20_spu_client | unshaped | RMSNorm-d768 | FM128 | 768 | 1.20 | 5.1 | 14.5 |
| epyc9555 | e20_spu_client | unshaped | LayerNorm-d768 | FM64 | 768 | 0.68 | 3.5 | 12.1 |
| epyc9555 | e20_spu_client | unshaped | LayerNorm-d768 | FM128 | 768 | 1.15 | 5.1 | 14.5 |
| epyc9575f | e2_twoparty | unshaped | GELU | FM64 | 8 | 1.82 | 15.6 | 15.6 |
| epyc9575f | e2_twoparty | unshaped | GELU | FM128 | 8 | 1.92 | 25.2 | 15.9 |
| epyc9575f | e2_twoparty | unshaped | SiLU | FM64 | 8 | 1.64 | 14.4 | 10.1 |
| epyc9575f | e2_twoparty | unshaped | SiLU | FM128 | 8 | 1.74 | 23.0 | 10.1 |
| epyc9575f | e2_twoparty | unshaped | 1/x[0.01,10] | FM64 | 8 | 0.80 | 5.2 | 17.9 |
| epyc9575f | e2_twoparty | unshaped | 1/x[0.01,10] | FM128 | 8 | 0.81 | 6.9 | 18.9 |
| epyc9575f | e2_twoparty | unshaped | 1/x[0.01,100] | FM64 | 8 | 0.80 | 5.2 | 18.1 |
| epyc9575f | e2_twoparty | unshaped | 1/x[0.01,100] | FM128 | 8 | 0.79 | 6.9 | 22.8 |
| epyc9575f | e2_twoparty | unshaped | 1/sqrt(x)[0.01,10] | FM64 | 8 | 0.70 | 4.1 | 13.5 |
| epyc9575f | e2_twoparty | unshaped | 1/sqrt(x)[0.01,10] | FM128 | 8 | 0.67 | 4.9 | 15.0 |
| epyc9575f | e2_twoparty | unshaped | 1/sqrt(x)[0.01,100] | FM64 | 8 | 0.66 | 4.1 | 15.9 |
| epyc9575f | e2_twoparty | unshaped | 1/sqrt(x)[0.01,100] | FM128 | 8 | 0.68 | 4.9 | 17.1 |
| epyc9575f | e2_twoparty | unshaped | softmax-n64 | FM64 | 64 | 1.72 | 14.5 | 12.7 |
| epyc9575f | e2_twoparty | unshaped | softmax-n64 | FM128 | 64 | 1.80 | 23.3 | 12.7 |
| epyc9575f | e2_twoparty | unshaped | softmax-n512 | FM64 | 512 | 1.77 | 15.1 | 15.8 |
| epyc9575f | e2_twoparty | unshaped | softmax-n512 | FM128 | 512 | 1.92 | 24.7 | 15.8 |
| epyc9575f | e2_twoparty | unshaped | RMSNorm-d768 | FM64 | 768 | 0.57 | 3.5 | 11.3 |
| epyc9575f | e2_twoparty | unshaped | RMSNorm-d768 | FM128 | 768 | 0.61 | 5.1 | 14.5 |
| epyc9575f | e2_twoparty | unshaped | LayerNorm-d768 | FM64 | 768 | 0.45 | 3.5 | 11.0 |
| epyc9575f | e2_twoparty | unshaped | LayerNorm-d768 | FM128 | 768 | 0.75 | 5.1 | 14.6 |
| epyc9575f | e2_twoparty | 1gbit | GELU | FM64 | 8 | 1.90 | 15.6 | 15.7 |
| epyc9575f | e2_twoparty | 1gbit | GELU | FM128 | 8 | 2.09 | 25.2 | 15.9 |
| epyc9575f | e2_twoparty | 1gbit | SiLU | FM64 | 8 | 1.75 | 14.4 | 9.9 |
| epyc9575f | e2_twoparty | 1gbit | SiLU | FM128 | 8 | 1.86 | 23.0 | 10.0 |
| epyc9575f | e2_twoparty | 1gbit | 1/x[0.01,10] | FM64 | 8 | 0.80 | 5.2 | 17.3 |
| epyc9575f | e2_twoparty | 1gbit | 1/x[0.01,10] | FM128 | 8 | 0.86 | 6.9 | 18.9 |
| epyc9575f | e2_twoparty | 1gbit | 1/x[0.01,100] | FM64 | 8 | 0.83 | 5.2 | 18.6 |
| epyc9575f | e2_twoparty | 1gbit | 1/x[0.01,100] | FM128 | 8 | 0.85 | 6.9 | 22.8 |
| epyc9575f | e2_twoparty | 1gbit | 1/sqrt(x)[0.01,10] | FM64 | 8 | 0.69 | 4.1 | 13.6 |
| epyc9575f | e2_twoparty | 1gbit | 1/sqrt(x)[0.01,10] | FM128 | 8 | 0.71 | 4.9 | 15.0 |
| epyc9575f | e2_twoparty | 1gbit | 1/sqrt(x)[0.01,100] | FM64 | 8 | 0.66 | 4.1 | 15.7 |
| epyc9575f | e2_twoparty | 1gbit | 1/sqrt(x)[0.01,100] | FM128 | 8 | 0.70 | 4.9 | 17.1 |
| epyc9575f | e2_twoparty | 1gbit | softmax-n64 | FM64 | 64 | 1.66 | 14.5 | 12.7 |
| epyc9575f | e2_twoparty | 1gbit | softmax-n64 | FM128 | 64 | 1.93 | 23.3 | 12.7 |
| epyc9575f | e2_twoparty | 1gbit | softmax-n512 | FM64 | 512 | 1.81 | 15.1 | 15.7 |
| epyc9575f | e2_twoparty | 1gbit | softmax-n512 | FM128 | 512 | 2.12 | 24.7 | 15.8 |
| epyc9575f | e2_twoparty | 1gbit | RMSNorm-d768 | FM64 | 768 | 0.48 | 3.5 | 11.2 |
| epyc9575f | e2_twoparty | 1gbit | RMSNorm-d768 | FM128 | 768 | 0.74 | 5.1 | 14.5 |
| epyc9575f | e2_twoparty | 1gbit | LayerNorm-d768 | FM64 | 768 | 0.49 | 3.5 | 11.4 |
| epyc9575f | e2_twoparty | 1gbit | LayerNorm-d768 | FM128 | 768 | 0.74 | 5.1 | 14.5 |
| epyc9575f | e2_twoparty | 100mbit | GELU | FM64 | 8 | 2.53 | 15.6 | 15.7 |
| epyc9575f | e2_twoparty | 100mbit | GELU | FM128 | 8 | 3.33 | 25.2 | 15.9 |
| epyc9575f | e2_twoparty | 100mbit | SiLU | FM64 | 8 | 2.27 | 14.4 | 9.9 |
| epyc9575f | e2_twoparty | 100mbit | SiLU | FM128 | 8 | 2.98 | 23.0 | 9.9 |
| epyc9575f | e2_twoparty | 100mbit | 1/x[0.01,10] | FM64 | 8 | 0.97 | 5.2 | 17.9 |
| epyc9575f | e2_twoparty | 100mbit | 1/x[0.01,10] | FM128 | 8 | 1.18 | 6.9 | 18.8 |
| epyc9575f | e2_twoparty | 100mbit | 1/x[0.01,100] | FM64 | 8 | 1.05 | 5.2 | 18.4 |
| epyc9575f | e2_twoparty | 100mbit | 1/x[0.01,100] | FM128 | 8 | 1.17 | 6.9 | 22.8 |
| epyc9575f | e2_twoparty | 100mbit | 1/sqrt(x)[0.01,10] | FM64 | 8 | 0.80 | 4.1 | 13.5 |
| epyc9575f | e2_twoparty | 100mbit | 1/sqrt(x)[0.01,10] | FM128 | 8 | 0.91 | 4.9 | 15.0 |
| epyc9575f | e2_twoparty | 100mbit | 1/sqrt(x)[0.01,100] | FM64 | 8 | 0.85 | 4.1 | 15.4 |
| epyc9575f | e2_twoparty | 100mbit | 1/sqrt(x)[0.01,100] | FM128 | 8 | 0.95 | 4.9 | 17.1 |
| epyc9575f | e2_twoparty | 100mbit | softmax-n64 | FM64 | 64 | 2.31 | 14.5 | 12.7 |
| epyc9575f | e2_twoparty | 100mbit | softmax-n64 | FM128 | 64 | 3.15 | 23.3 | 12.7 |
| epyc9575f | e2_twoparty | 100mbit | softmax-n512 | FM64 | 512 | 2.44 | 15.1 | 15.8 |
| epyc9575f | e2_twoparty | 100mbit | softmax-n512 | FM128 | 512 | 3.25 | 24.7 | 15.8 |
| epyc9575f | e2_twoparty | 100mbit | RMSNorm-d768 | FM64 | 768 | 0.66 | 3.5 | 11.3 |
| epyc9575f | e2_twoparty | 100mbit | RMSNorm-d768 | FM128 | 768 | 0.98 | 5.1 | 14.5 |
| epyc9575f | e2_twoparty | 100mbit | LayerNorm-d768 | FM64 | 768 | 0.62 | 3.5 | 11.4 |
| epyc9575f | e2_twoparty | 100mbit | LayerNorm-d768 | FM128 | 768 | 0.95 | 5.1 | 14.5 |

### 5.5 Limited bandwidth (`e3_network.jsonl`, main server)
| Case | Link | Elements | Wall (s) | Transfer (s) | Bytes (MB) | Precision (bits) |
|---|---|---|---|---|---|---|
| rsqrt | unshaped | 1 | 20.9 | 0.0 | 44.6 | 11.2 |
| gelu | unshaped | 8 | 27.3 | 0.0 | 138.0 | 16.7 |
| rsqrt | 1gbit | 1 | 21.0 | 0.4 | 44.6 | 11.2 |
| gelu | 1gbit | 8 | 29.1 | 1.3 | 138.0 | 16.7 |
| rsqrt | 100mbit | 1 | 24.8 | 3.6 | 44.6 | 11.2 |
| gelu | 100mbit | 8 | 37.6 | 11.2 | 138.0 | 16.7 |

### 5.6 CKKS bootstrapping and the block in pure CKKS
| Slots | Scaling bits | Level budget | Depth | Levels after | Bootstrap (s) | Precision (bits) | Peak RSS (GB) |
|---|---|---|---|---|---|---|---|
| 32768 | 50 | [3,3] | 26 | 6 | 4.83 | 7.2 | 13.4 |
| 4096 | 50 | [3,3] | 26 | 6 | 2.59 | 8.9 | 11.2 |
| 4096 | 59 | [2,2] | 20 | 2 | 3.35 | 16.3 | 14.5 |
| 4096 | 59 | [3,3] | 22 | 2 | 2.19 | 16.3 | 22.4 |

| Sample | Label | Float pred. | Pure CKKS pred. | Hybrid pred. | Pure CKKS wall (s) | Hybrid wall (s) | Pure CKKS block err. | Hybrid block err. | Bootstraps | Pure CKKS peak RSS (GB) |
|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 7 | 7 | 7 | 7 | 225.3 | 458.6 | 7.85e-03 | 1.20e-03 | 28 | 16.2 |
| 5 | 3 | 3 | 3 | 3 | 223.5 | 449.6 | 5.35e-03 | 9.54e-04 | 28 | 16.2 |
| 6 | 2 | 2 | 2 | 2 | 217.2 | 452.5 | 3.54e-03 | 6.59e-04 | 28 | 16.3 |
| 7 | 8 | 9 | 9 | 9 | 221.3 | 453.2 | 2.62e-03 | 1.02e-03 | 28 | 16.3 |

Means over the 4 common samples: pure CKKS 221.8 s, hybrid 453.5 s.
### 5.7 Encrypted block (`e10_encrypted.jsonl`, `g2/e14_block.jsonl`)
| Machine | File | Sample | Label | Prediction | Wall (s) | Block error | Logit error | Round trips | Refreshes | Bytes | Peak RSS (GB) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| epyc9575f | e10 | 0 | 7 | 7 | 461.5 | 8.59e-04 | 9.49e-04 | 60 | 12 | 3,168,803,156 | – |
| epyc9575f | e10 | 1 | 6 | 6 | 467.6 | 1.33e-03 | 1.36e-03 | 60 | 12 | 3,168,803,156 | – |
| epyc9575f | e14 1gbit | 2 | 3 | 3 | 503.8 | 1.19e-03 | 1.06e-03 | 60 | 12 | 3,168,803,156 | 8.8 |
| epyc9575f | e14 100mbit | 4 | 7 | 7 | 734.5 | 1.70e-03 | 2.02e-03 | 60 | 12 | 3,168,803,156 | 8.8 |
| epyc9555 | e10 | 3 | 7 | 7 | 458.6 | 1.20e-03 | 9.77e-04 | 60 | 12 | 3,168,803,156 | – |
| epyc9555 | e10 | 5 | 3 | 3 | 449.6 | 9.54e-04 | 1.12e-03 | 60 | 12 | 3,168,803,156 | – |
| epyc9555 | e10 | 6 | 2 | 2 | 452.5 | 6.59e-04 | 1.09e-03 | 60 | 12 | 3,168,803,156 | – |
| epyc9555 | e10 | 7 | 8 | 9 | 453.2 | 1.02e-03 | 1.18e-03 | 60 | 12 | 3,168,803,156 | – |
| epyc9555 | e10 | 8 | 9 | 9 | 438.1 | 1.17e-03 | 9.53e-04 | 60 | 12 | 3,168,803,156 | – |
| epyc9555 | e10 | 9 | 3 | 3 | 446.6 | 8.80e-04 | 1.89e-03 | 60 | 12 | 3,168,803,156 | – |
| epyc9555 | e14 1gbit | 4 | 7 | 7 | 478.0 | 1.70e-03 | 2.02e-03 | 60 | 12 | 3,168,803,156 | 8.8 |
| epyc9555 | e14 100mbit | 2 | 3 | 3 | 722.8 | 1.19e-03 | 1.06e-03 | 60 | 12 | 3,168,803,156 | 8.8 |

### 5.8 Sequence model (`g2/e16_encrypted.jsonl`)
| Test series | Output error vs float | Wall (s) | Server TFHE (s) | Client (s) | Round trips | Refreshes | Oracle elements | Mismatches |
|---|---|---|---|---|---|---|---|---|
| 0 | 7.83e-05 | 239.8 | 226.3 | 5.9 | 31 | 9 | 42 | 0 |
| 1 | 6.47e-05 | 227.6 | 214.1 | 6.0 | 31 | 9 | 42 | 0 |

Plaintext simulation (`g2/e16_simulation.json`): RMSE float 0.041981, protocol tables 0.041984, training mean 0.04472, ridge 0.04318; 140 training and 61 test series.
### 5.9 Decryption noise (`e4_noise.jsonl`)
| Point | Slots | σ of the unmasked decryption noise | Largest |noise| | Excess kurtosis |
|---|---|---|---|---|
| fresh input, 1/x [0.01,10] | 4096 | 3.86e-08 | 1.60e-07 | 0.09 |
| fresh input, GELU [-20,20] | 4096 | 3.88e-08 | 1.59e-07 | 0.05 |
| RMSNorm variance, d=768 (scalar replicated in 1024 slots) | 1024 | 9.67e-09 | 4.60e-08 | 0.61 |
| LayerNorm variance, d=768 (scalar replicated in 1024 slots) | 1024 | 9.46e-09 | 3.41e-08 | 0.21 |

### 5.10 TFHE failures (`e5_stress.jsonl`, main server)
| Condition | p_error target | p_error reported | PBS per element | Elements | Failures | Time (s) |
|---|---|---|---|---|---|---|
| masked | 1e-10 | 9.610e-11 | 4 | 3872 | 4 | 902 |
| unmasked | 1e-10 | 9.610e-11 | 4 | 4048 | 1 | 900 |
| boundary | 1e-10 | 9.610e-11 | 4 | 2608 | 3 | 601 |
| amplified_1e-2 | 0.01 | 9.941e-03 | 4 | 1040 | 140 | 609 |
| amplified_1e-2_unmasked | 0.01 | 9.941e-03 | 4 | 1456 | 73 | 707 |
| amplified_1e-3 | 0.001 | 9.877e-04 | 4 | 3472 | 269 | 1505 |
| amplified_1e-3_unmasked | 0.001 | 9.877e-04 | 4 | 6448 | 80 | 1500 |

### 5.11 Lattice estimator (`results/lattice`)
| Circuit | Estimator mode | Smallest bootstrapping-key cost (log2) | Smallest key-switching-key cost (log2) |
|---|---|---|---|
| stress_exp8 | rough | 100.6 | 103.7 |
| seg_rsqrt_chunk1 | rough | 100.6 | 103.4 |
| seg_inv100_chunk4 | rough | 100.6 | 103.4 |
| taylor_gelu11_chunk4 | rough | 100.6 | 103.4 |
| taylor_exp_softmax_chunk4 | rough | 100.6 | 103.4 |
| stress_exp8 | full | 128.9 | 128.4 |
| seg_rsqrt_chunk1 | full | 128.9 | 128.3 |
| seg_inv100_chunk4 | full | 128.9 | 128.3 |
| taylor_gelu11_chunk4 | full | 128.9 | 128.3 |
| taylor_exp_softmax_chunk4 | full | 128.9 | 129.5 |

### 5.12 Multi-layer cost model (`r13_*.csv`)
The model is a calculation from measured unit costs, not a multi-layer run. The columns are exactly those written by `r13_cost_model.py`.
`r13_breakeven.csv`
| slots | level_budget | scaling_bits | levels_after | bootstrap_s | precision_bits | data_ciphertexts | breakeven_bootstraps_per_layer | breakeven_bootstraps_per_ciphertext |
|---|---|---|---|---|---|---|---|---|
| 32768 | [3, 3] | 50 | 6 | 4.83 | 7.2 | 19 | 141957 | 7471 |
| 4096 | [3, 3] | 50 | 6 | 2.59 | 8.9 | 145 | 264601 | 1824 |
| 4096 | [2, 2] | 59 | 2 | 3.35 | 16.3 | 145 | 204340 | 1409 |
| 4096 | [3, 3] | 59 | 2 | 2.19 | 16.3 | 145 | 312770 | 2157 |

`r13_layers.csv`
| layers | hybrid_server_days | hybrid_gelu_traffic_GB_lower_bound | transfer_s_100Mbps | transfer_s_1Gbps |
|---|---|---|---|---|
| 1 | 7.9 | 290 | 23215 | 2321 |
| 6 | 47.6 | 1741 | 139288 | 13929 |
| 12 | 95.2 | 3482 | 278575 | 27858 |
| 24 | 190.3 | 6964 | 557151 | 55715 |

