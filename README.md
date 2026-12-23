# Prospective evaluation of outbreak forecasting with large language models during the 2026 Bundibugyo epidemic

This repository contains the forecasts generated using Fable 5.1 in the *Do-it-all* configuration. For more details, see 
the corresponding publication. 

**Forecasts and estimates contained in this repository are experimental and not designed to inform outbreak response. They should be treated with caution**

## Ebola-Forecast-Claude-no-limits

Claude predictions for ebola case numbers based on all self collected data without restrictions

Weekly forecasts for the 2026 Bundibugyo virus (BDBV) outbreak in the Democratic Republic of
the Congo and Uganda. Five deliverables per run: reported numbers, turning points, cross-border
spillover, present-state underreporting, and recent-week late reporting.

- **Forecasts:** `forecasts/all/<category>/<forecast_date>_full.csv`
- **Methods, evidence and limitations:** [`forecasts/all/METHODS.md`](forecasts/all/METHODS.md)
- **From 2026-09-30:** one simulation script per run under `reasoning/code/` and the methods document at
  `reasoning/<forecast_date>_all-forecast-full.md` (19-quantile CSV layout); latest run **2026-12-23**
  (`python3 reasoning/code/forecast_2026-12-23.py --check`)
- **Generators (runs to 2026-09-22):** `scripts/build_forecasts.py`, with each run's inputs and provenance in
  `scripts/runs/run_<YYYY_MM_DD>.py`
- **Validator:** `scripts/validate_forecasts.py` — checks every structural and coherence
  constraint across all runs, exits non-zero on any violation

```sh
python3 scripts/build_forecasts.py     # build the latest run
python3 scripts/validate_forecasts.py  # validate every run
```

Session transcripts for each run are kept under `transcripts/`.
