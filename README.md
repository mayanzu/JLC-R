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

The [versioned manuscript evidence release](https://github.com/mayanzu/JLC-R/releases/tag/v2026.11.11-paper-evidence) contains the reviewer tools and two separately archived evidence bundles for the manuscript comparisons, follow-up planning, duration and CC2420 analyses, and farm/SCAN replays. Download all three ZIPs and follow the release instructions and the reviewer guide in the tools archive.

The default workflow reproduces numerical results from retained records and checks selected manuscript values; it does not automatically rerun the full network simulations or rebuild ns-3. The evidence archives retain their third-party data attribution and applicable licences.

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
