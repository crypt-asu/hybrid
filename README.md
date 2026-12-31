# Client-Aided Hybrid FHE for Transformer Inference: A CKKS-to-TFHE Transcoding Approach

Code, raw results and logs of the experiments in the paper by **Asuman Dumlu** and **Bayram Ali Ersoy** (manuscript under revision, *Cryptography*, MDPI).

The linear layers of a Transformer run in CKKS (OpenFHE); the nonlinear functions run as TFHE lookup tables (Concrete). The client, who holds the keys, converts masked values between the two schemes (*client-aided transcoding*). The parties are semi-honest. This is research code. It is not a hardened or audited library and must not be used to protect real data.

## Contents

| Path | Purpose |
|---|---|
| `Hybrid_FHE_Experiments.ipynb` | All source files and all experiments of the paper in one notebook. It writes the sources, checks each against its SHA-256 value, runs every experiment as a separate process and packs the results. It contains no result values. |
| `results/` | Raw result files of the recorded runs: `epyc9575f/` (main server), `epyc9555/` (second server), `lattice/` (lattice estimator). |
| `logs/` | One log per job and the job-runner log (`progress.log`, `run_status.tsv`) of each server. |
| `RESULTS_AND_LOGS.md` | Index of every result file and log, the job list with exit codes, running times and commands, and the headline values read from the raw files by a script. |
| `tools/make_results_doc.py` | The script that wrote `RESULTS_AND_LOGS.md` from the files in `results/` and `logs/` (`python3 tools/make_results_doc.py .` in the repository root). |
| `SHA256SUMS.txt` | SHA-256 values of all files in `results/` and `logs/`. Check with `sha256sum -c SHA256SUMS.txt`. |

Layout created by the notebook:

```
fhe_run/
  original/fhe_transcode/   protocol implementation (CKKS layer, mask, TFHE tables, softmax, normalization)
  original/                 benchmark scripts (tables, softmax, stress tests, baselines, sizes, parameters)
  experiments/              matched comparisons, network, security, failure analysis, block and sequence models
  results/  logs/           written by the runs
```

## Requirements

* Ubuntu 22.04 or 24.04, x86-64, with internet access and permission to install packages (`apt-get`). The recorded runs used Ubuntu 24.04.
* About 30 GB of free disk. About 17 GB of RAM for the bootstrapped pure-CKKS block (`e25`; peak of the recorded runs 16.3 GB). The minimum memory of the other experiments was not measured.
* No GPU. All measurements run on the CPU.

The notebook builds three virtual environments with [`uv`](https://github.com/astral-sh/uv), because the libraries have incompatible requirements:

| Environment | Main packages |
|---|---|
| main (Python 3.12) | openfhe 1.6.1, concrete-python 2.11.0, numpy 1.26.4, scipy 1.17.1, scikit-learn 1.10.0, pandas 3.0.6, torch 2.16.0 (CPU), sktime 1.3.0 |
| spu (Python 3.11) | spu 0.9.5 (CHEETAH), jax / jaxlib 0.4.34 |
| lattice (Python 3.12) | concrete-python 2.11.0, passagemath-standard, [lattice-estimator](https://github.com/malb/lattice-estimator) |

The package lists of the recorded runs are in `results/<machine>/pip_main.txt` and `pip_spu.txt`.

## Running

Put the notebook in an empty working directory and use *Run All*, or:

```bash
nohup jupyter nbconvert --to notebook --execute --ExecutePreprocessor.timeout=-1 \
  --output executed.ipynb Hybrid_FHE_Experiments.ipynb > nbconvert.log 2>&1 &
tail -f fhe_run/logs/progress.log
```

* Experiment groups are switched on and off with the `RUN` dictionary in section 0 of the notebook.
* A finished job is skipped when the notebook is run again. Delete `fhe_run/logs/done_<job>` to repeat a job.
* The experiments defined by a time budget alone take about 3.5 hours (6 runs of 600 s, the failure study of 6700 s and the stage study of 2400 s); all other experiments come on top of this. The recorded jobs of the two servers add up to 7.6 h and 2.7 h of running time (see `RESULTS_AND_LOGS.md`, Section 4, for the time of each job).
* `FHE_ROOT`, `FHE_ZIP` and `FHE_VENVS` change the working, output and environment locations.

The notebook merges the code of the notebooks and scripts that produced the results. The SHA-256 value of every source file equals the value recorded by the runs, and the list of jobs agrees with the commands recorded in `run_status.tsv` of both servers. The jobs were executed on the two servers with these scripts and commands, and their raw outputs are in this repository.

## Experiments and the parts of the paper

Table numbers refer to the current manuscript. `RESULTS_AND_LOGS.md`, Section 3, gives the paper element of every result file.

| Topic | Scripts | Result files (`results/<machine>/`) |
|---|---|---|
| Masking parameter, decoder error, index shift (Tables 3, 4) | `probe_mask.py`, `c4_decoder_vs_cell.py`, `c2_index_check.py` | `probe_mask.jsonl`, `paper/c4_decoder.jsonl`, `paper/c2_index.jsonl` |
| 1/x, 1/√x, GELU, SiLU, LayerNorm, RMSNorm (Tables 6–15) | `bench_rosetta.py`, `c9_repeat_tables.py` | `paper/tables.jsonl`, `paper/c9_*.jsonl`, `paper/c13_*.jsonl` |
| Softmax (Tables 16–18) | `bench_rosetta.py`, `c6_softmax_repeat.py`, `e8_softmax.py` | `paper/softmax_*.jsonl`, `e8_softmax.jsonl` |
| TFHE stress test and real circuits (Tables 19, 20) | `stress.py`, `stress2.py`, `c1_stress_final.py`, `e5_stress.py` | `logs/<machine>/stress_run*.log`, `paper/c1_real.jsonl`, `e5_stress.jsonl` |
| Failure analysis, zero-coarse-mask defect and correction | `e12_inspect.py`, `e12_widths.py`, `e12_stages.py`, `e12_coarse0.py`, `seglut_fixed.py`, `e23_fixcost.py` | `g2/e12_*.jsonl`, `g2/e23_fixcost.jsonl` |
| TFHE parameters and lattice estimate (Table 21) | `security_report.py`, `c16_lattice_estimate.py` | `logs/<machine>/security_report.log`, `results/lattice/c16_*.jsonl` |
| Pure-CKKS operator baselines and matched comparison (Tables 22–25) | `baseline_ckks_poly.py`, `c5_baseline_newton.py`, `e1_matched.py`, `e11_matched_ops.py` | `paper/baseline_ckks_poly.jsonl`, `paper/c5_newton.jsonl`, `e1_*.jsonl`, `g2/e11_*.jsonl` |
| Message and key sizes, packing, comparison with server-side switching (Table 26) | `comm_measure.py`, `c8_comm_opt.py`, `c8c_levels.py`, `c8d_tfhe_compress.py`, `c8e_pack.py`, `c12_pbs_norm.py`, `c5d_compare_switch.py` | `logs/<machine>/comm_measure.log` (the line `RESULT comm`), `paper/c8*.jsonl`, `paper/c12.jsonl`, `paper/c5d_prod.jsonl` |
| Communication and client load per operator (Tables 27, 28) | `e19_opcost.py`, `e20_spu_client.py` | `e19_opcost.jsonl`, `e20_spu_client.jsonl` |
| Limited bandwidth | `e3_network.py`, `e14_block_network.py`, `netlink.py` | `e3_network.jsonl`, `g2/e14_block.jsonl` |
| Two-party secret-sharing baseline (SPU, CHEETAH) | `e2_twoparty.py`, `e18_prepare.py`, `e18_spu_block.py` | `e2_twoparty.jsonl`, `g2/e18_spu_block.jsonl` |
| Security experiments, masking parameter | `e4_security.py`, `e13_security.py`, `e15_mpmask.py`, `mpmask.cpp`, `e17_malicious.py`, `e24_lambda_full.py` (`e3_malicious.jsonl` is written by `e3_network.py`) | `e4_*.jsonl`, `e3_malicious.jsonl`, `g2/e13_security.jsonl`, `g2/e15_mpmask.jsonl`, `g2/e17_malicious.jsonl`, `e24_lambda_full.jsonl` |
| Encrypted Transformer block (Table 29) and sequence model | `e10_model.py`, `e10_encrypted.py`, `e16_model.py`, `e16_encrypted.py` | `e10_*`, `g2/e16_*` |
| CKKS bootstrapping and the block in pure CKKS (Tables 30, 31) | `e6_bootstrap.py`, `e6b_bootstrap.py`, `e25_block_ckks_boot.py` | `e6_bootstrap.jsonl`, `g2/e6b_bootstrap.jsonl`, `e25_*` |
| Statistics and counts computed from the records: Fisher tests (Section 4.6), BERT-base masked scalars, $\lambda=63$ (Section 5) | notebook section 8.1 (no new run) | `e5_stress.jsonl`, `g2/e12_stages.jsonl`, `g2/e15_mpmask.jsonl` |
| Multi-layer cost model (calculation) | `r13_cost_model.py` | `r13_breakeven.csv`, `r13_layers.csv` |

## Hardware of the recorded runs

Two cloud servers with 27 usable CPU cores each:

| Folder | Processor | RAM | Runs |
|---|---|---|---|
| `results/epyc9575f/` | AMD EPYC 9575F | about 2267 GiB | main experiments; time stamps of 26 December 2026 |
| `results/epyc9555/` | AMD EPYC 9555 | about 1511 GiB | matched comparisons, operator cost, client time, mask parameter, block, bootstrapped block; time stamps of 27 December 2026, plus derived files computed on 28 December 2026 |

A GPU was visible but not used. The paper names the hardware of each reported value. `results/<machine>/environment.json` has the full machine description.

## Reproducibility notes

* **Latencies** depend on the processor, the number of cores and the load of the machine. Compare times only between runs on the same machine.
* **Randomness.** Seeds fix the inputs and the protocol masks where the scripts set them. Key generation and encryption randomness are not seeded, so precision and failure counts differ between runs.
* **Failures.** TFHE lookups fail with a small probability set by `p_error`. The number of elements checked in the time-budgeted runs depends on the machine.
* **Correctness oracle.** `fhe_transcode/oracle.py` recomputes every TFHE output with exact integers. Each record carries the number of elements checked and the number of mismatches; `RESULTS_AND_LOGS.md`, Section 5.1, sums them.
* **Network.** The bandwidth limit is emulated in user space (`netlink.py`): the sender on a TCP loopback socket is paced to the line rate. No round-trip delay is emulated.
* **Block model.** `e10_model.py` trains with a fixed seed on one thread. A file `e10_model.npz` placed next to the notebook replaces the trained weights; the weights of the recorded runs are in `results/<machine>/e10_model.npz`.
* **Data.** The scikit-learn digits set and the Covid3Month set shipped with sktime (country-level case time series).
* **Result records** carry a time stamp, the hardware description and the first 16 hexadecimal digits of the SHA-256 value of the script that wrote them.

## What is and is not in this repository

* **Measured:** every value in `results/` that comes from an experiment script was measured in the recorded runs.
* **Calculated:** `r13_breakeven.csv` and `r13_layers.csv` are the output of `r13_cost_model.py`, a multi-layer cost model computed from measured operator costs and bootstrapping records. It is not a multi-layer run and it leaves out the linear layers.
* **Left out of the notebook and of `results/`:** an earlier cost model (`e7_costmodel`, replaced by `r13_cost_model.py`). The `run_status.tsv` of the first server still lists `e7_costmodel`; its result file and log are not included.
* **Not included:** the `.partial` files written while a time-budgeted job was running, and the job-runner state files `done_*`.

## Known limitations of the code and of the experiments

* The original segmented circuits return wrong outputs when the coarse part of the low mask is zero. `seglut_fixed.py` contains the correction and `e12_coarse0.py` shows the defect; the paper reports the failure study as measured.
* The pure-CKKS block uses ring dimension 2^17 (needed for OpenFHE bootstrapping at the 128-bit security setting), the hybrid protocol 2^16.
* The semi-honest model is assumed. A malicious client or server is not detected; the deviation experiments (`e17_malicious.py`, `e3_network.py`) show this and are not a security proof.
* The pure-CKKS comparison is against the baselines implemented here (Chebyshev approximation with and without Newton steps, client-refresh softmax and normalization, a bootstrapped block); it is not a comparison against other published systems.

## License

No license has been chosen yet. Until one is added, all rights remain with the authors.

## Citation

Dumlu, A.; Ersoy, B.A. *Client-Aided Hybrid FHE for Transformer Inference: A CKKS-to-TFHE Transcoding Approach.* Cryptography (MDPI), manuscript under revision.
