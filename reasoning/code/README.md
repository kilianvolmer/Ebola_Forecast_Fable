# reasoning/code — runtime contract

One script per forecast run, `forecast_<forecast_date>.py`, produces all five CSVs for that
run from data and named parameters. Nothing in the CSVs is typed in by hand.

- **Inputs** live in the script's `DATA` block (reported confirmed counts, with the SitRep or
  publication each row comes from) and its `PARAMS` block (`P = dict(...)`), where every
  judgment call is a named parameter with the evidence it rests on in the adjacent comment
  and in `reasoning/<forecast_date>_all-forecast-full.md`.
- **Method**: one Monte-Carlo simulation of the reported weekly-new cases and deaths drives
  Numbers and Turning points (regimes classified path by path) and the Spillover hazards
  (evaluated on every path, then averaged). Underreporting is a precision-weighted
  logit-normal combination of named field signals; Late reporting is a delay-distribution
  simulation of the current-week cohort.
- **Determinism**: a fixed `SEED`; re-running the script reproduces the committed CSVs byte
  for byte (the only non-deterministic input is the data block).
- **Run** from the repository root:

  ```sh
  python3 reasoning/code/forecast_<forecast_date>.py --check   # e.g. forecast_2026-10-07.py
  ```

  writes `forecasts/all/{numbers,turning_points,spread,underreporting,future_underreporting}/<forecast_date>_full.csv`
  and runs the structural self-checks (row counts, headers, interval ordering, cumulative
  ≥ anchor and monotone, `+1` cumulative = anchor + new, turning-point identities, spillover
  monotonicity / `local ≤ imported` / ANY bounds, underreporting transform coherence,
  late-reporting identities). Exit status is non-zero if any check fails.
- **Dependencies**: Python 3 and numpy only.
- **Re-runs** on the same forecast date append `_v2`, `_v3`, … to the CSV names (set
  `RUN_SUFFIX` in the script).
