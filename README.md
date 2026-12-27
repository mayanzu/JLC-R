# JLC-R

Joint Listening-Credit and Reservation (JLC-R) coordinates listening windows, forwarding credit, and source-aware admission for solar-powered multihop sensor networks. This repository contains the algorithm and a synthetic scenario for running it.

## Requirements

- Python 3.12
- NumPy 2.4.6 and SciPy 1.17.1

Create a virtual environment outside the repository and install the dependencies:

```shell
python -m venv ../jlc-r-venv
```

Activate the environment (`../jlc-r-venv/Scripts/Activate.ps1` in PowerShell or `source ../jlc-r-venv/bin/activate` on Linux and macOS), then run:

```shell
python -m pip install -r requirements.txt
python -B verify.py --smoke
```

The smoke check verifies the source manifest and runs two simulation rounds.

## Run an example

```shell
python -B run.py --seed 1320352547 --days 1 --supply 1.0 --output ../jlc-r-example
python -B tests/check_example.py ../jlc-r-example
```

The output directory must be new and outside the repository. It contains `run.json` with the configuration and metrics, and `arrays.npz` with source ages, sample states, distances, and longest gaps. The example check compares the integer arrays and selected metrics with the reference run in `examples/expected_one_day.json`, recorded using Python 3.12.10 on Windows.

Use `--days 14` for a longer run. `python -B run.py --help` lists the source-admission modes and other options. By default, the runner creates synthetic irradiance. A 15-minute irradiance CSV can be supplied with `--weather`: its second column contains finite, nonnegative GHI values in W/m², with rows for warm-up, the requested simulation period, and the forecast tail.

## Manuscript results reproduction

Full multi-regime simulation drivers, MILP optimality-gap scripts, and archived empirical evidence are maintained in the unified [v1.0.0 manuscript evidence release](https://github.com/mayanzu/JLC-R/releases/tag/v1.0.0) so that the `main` branch stays a minimal, self-contained algorithm package:

- **`jlc-r-multiregime-evidence-20261227.zip`** (SHA-256 `d64a94ae1f8a96bbc9d939385a48ac14f9db595e91b1c87f98b9f6ad7a723443`): Portable multi-regime simulation drivers (40-ms five-fragment, 20-ms 100-B single-frame, expanded 20-ms baselines, and mechanism diagnostics), 240 exact 96-round integer MILP optimality-gap scripts and records, real-world Trace A/B replay summaries, figure scripts, auxiliary baseline host modules, and a 2-second offline verifier (`python -B scripts/verify_evidence.py`).
- **`jlc-r-reviewer-tools-20261111.zip`**, **`jlc-r-comparisons-20261106.zip`**, and **`JLCR_followup_evidence_20261108_224445.zip`**: Reviewer verification tools and archived evidence bundles for the frozen 20-ms primary comparisons, follow-up planning, 40/80-ms CC2420 sweeps, ns-3.41 link-layer episodes, and original NOAA SURFRAD / farm / USDA SCAN inputs.

The default verification workflows reproduce numerical results from retained records and check selected manuscript values without automatically rerunning full network matrices or rebuilding ns-3. All evidence archives retain their third-party data attribution and applicable licences.

## Files

| Path | Purpose |
|---|---|
| `code/simulation/` | JLC-R and its runtime dependencies |
| `configs/config.json` | Scenario and controller parameters |
| `experiments/run.py` | Simulation runner |
| `verify.py` | Source and smoke checks |
| `tests/` and `examples/` | Example result check |

The empirical inputs, baseline comparisons, and manuscript figures are maintained separately from this algorithm package.

## License

MIT. See [LICENSE](LICENSE).
