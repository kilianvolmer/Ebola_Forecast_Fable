#!/usr/bin/env python3
"""
BDBV (Bundibugyo virus disease) 2026 DRC outbreak — forecast run 2026-11-04.

One joint Monte-Carlo simulation of REPORTED confirmed cases and deaths drives
all five deliverables, so they tell one story:

  numbers            quantiles of weekly-new and cumulative counts on the paths
  turning_points     regime classification of every path, path weights summed
  spread             per-neighbour importation hazard driven by the simulated
                     DRC trajectory on every path; ANY_NEIGHBOUR computed per
                     path (neighbours conditionally independent given the path)
  underreporting     one logit-normal reporting-rate distribution per metric,
                     built by precision-weighting named field signals
  future_underreporting (late reporting)  delay-distribution simulation of the
                     week-44 onset / death cohort

Every judgment call is a named parameter in the PARAMS block below, with the
evidence it rests on in the adjacent comment and in
reasoning/2026-11-04_all-forecast-full.md.  No forecast value is typed in:
everything is produced by the code from DATA + PARAMS.

Run:  python3 reasoning/code/forecast_2026-11-04.py        (writes the five CSVs)
      python3 reasoning/code/forecast_2026-11-04.py --check (also runs self-checks)
Requires numpy (scipy optional, not needed).
"""
import argparse
import csv
import datetime as dt
import math
import os
import sys

import numpy as np

# =============================================================================
# 0. FRAME
# =============================================================================
FORECAST_DATE = dt.date(2026, 11, 4)          # Wednesday, ISO week 45
ANCHOR_DATE = dt.date(2026, 11, 1)            # Sunday, end of epi week 44
CURRENT_WEEK_ENDING = ANCHOR_DATE
HORIZON_DATES = [ANCHOR_DATE + dt.timedelta(days=7 * k) for k in (1, 2, 3, 4)]
HORIZONS = [1, 2, 3, 4]
COUNTRY = "DRC"
SOURCE_COUNTRIES = "DRC"
NEIGHBOURS = ["Uganda", "South Sudan", "Central African Republic", "Rwanda",
              "Republic of the Congo", "Burundi", "Tanzania", "Zambia", "Angola"]
QLEVELS = [90, 80, 70, 60, 50, 40, 30, 20, 10]
QCOLS = [f"lo{q}" for q in QLEVELS] + ["median"] + [f"hi{q}" for q in reversed(QLEVELS)]
QPROBS = [(100 - q) / 200 for q in QLEVELS] + [0.5] + [(100 + q) / 200 for q in reversed(QLEVELS)]

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "forecasts", "all")
RUN_SUFFIX = ""                               # "_v2", "_v3", ... on a re-run
STAMP = FORECAST_DATE.isoformat()
SEED = 20261104
N_PATHS = 40000

# =============================================================================
# 1. DATA  (all reported confirmed counts; sources in the reasoning file)
# =============================================================================
# Daily cumulative confirmed cases / deaths, INSP SitReps (report-date basis),
# keyed on the PDF's own "Date de rapportage".  Sources: INSP SitReps
# N-0108..N-0164 (URLs in the reasoning file).  7 Sep-24 Oct values are also
# carried identically by the epiforecasts BVDOutbreakSize observations file
# (release v3.1.0, data cut SitRep 163 / 24 Oct, published 27 Oct); 19, 21,
# 24, 25 Oct by the INRB-UMIE BDBV2026-Data national series (build 27 Oct);
# 20 Oct by WHO DON 622 (9,704 / 4,687); 25 Oct by ECDC (27 Oct 16:30) and
# US CDC (27 Oct), both 10,060 / 4,887.
DAILY_ROWS = [
    # date,        cum cases, cum deaths, SitRep
    ("2026-08-30", 6100, 2950, "N-0108"),
    ("2026-08-31", 6186, 3007, "N-0109"),
    ("2026-09-01", 6250, 3039, "N-0110"),
    ("2026-09-02", 6342, 3072, "N-0111"),
    ("2026-09-03", 6436, 3095, "N-0112"),
    ("2026-09-04", 6522, 3134, "N-0113"),
    ("2026-09-05", 6604, 3175, "N-0114"),
    ("2026-09-06", 6686, 3226, "N-0115"),
    ("2026-09-07", 6757, 3267, "N-0116"),
    ("2026-09-08", 6843, 3310, "N-0117"),
    ("2026-09-09", 6942, 3349, "N-0118"),
    ("2026-09-10", 7022, 3398, "N-0119"),
    ("2026-09-11", 7113, 3437, "N-0120"),
    ("2026-09-12", 7200, 3475, "N-0121"),
    ("2026-09-13", 7258, 3510, "N-0122"),
    ("2026-09-14", 7345, 3545, "N-0123"),
    ("2026-09-15", 7404, 3577, "N-0124"),
    ("2026-09-16", 7475, 3605, "N-0125"),
    ("2026-09-17", 7541, 3639, "N-0126"),
    ("2026-09-18", 7614, 3676, "N-0127"),
    ("2026-09-19", 7672, 3699, "N-0128"),
    ("2026-09-20", 7733, 3732, "N-0129"),
    ("2026-09-21", 7773, 3759, "N-0130"),
    ("2026-09-22", 7820, 3779, "N-0131"),
    ("2026-09-23", 7890, 3799, "N-0132"),
    ("2026-09-24", 7946, 3833, "N-0133"),
    ("2026-09-25", 7989, 3852, "N-0134"),
    ("2026-09-26", 8067, 3901, "N-0135"),
    ("2026-09-27", 8116, 3924, "N-0136"),   # anchor of run 09-30 (uploaded 2026-09-29T11:58Z)
    ("2026-09-28", 8171, 3954, "N-0137"),
    ("2026-09-29", 8224, 3982, "N-0138"),
    ("2026-09-30", 8300, 4018, "N-0139"),
    ("2026-10-01", 8376, 4042, "N-0140"),
    ("2026-10-02", 8442, 4080, "N-0141"),
    ("2026-10-03", 8544, 4114, "N-0142*"),  # N-0142 PDF never published; value = N-0143 cumulative
                                            # minus N-0143's stated 24h count (59 / 34)
    ("2026-10-04", 8603, 4148, "N-0143"),   # anchor of run 10-07
    ("2026-10-05", 8665, 4178, "N-0144"),
    ("2026-10-06", 8728, 4205, "N-0145"),
    ("2026-10-07", 8787, 4242, "N-0146"),
    ("2026-10-08", 8845, 4275, "N-0147"),
    ("2026-10-09", 8914, 4315, "N-0148"),
    ("2026-10-10", 8978, 4336, "N-0149"),
    ("2026-10-11", 9066, 4381, "N-0150"),   # anchor of run 10-14; headline box prints 9,065
    ("2026-10-12", 9144, 4410, "N-0151"),   # 9,065 + 79: the series silently loses one case here
    ("2026-10-13", 9212, 4441, "N-0152"),
    ("2026-10-14", 9277, 4478, "N-0153"),
    ("2026-10-15", 9348, 4510, "N-0154"),
    ("2026-10-16", 9415, 4536, "N-0155"),   # Nord-Ubangi (Wapinda) = 8th province
    ("2026-10-17", 9455, 4561, "N-0156"),
    ("2026-10-18", 9552, 4602, "N-0157"),   # anchor of run 10-21 (uploaded 2026-10-19T20:11Z)
    ("2026-10-19", 9637, 4646, "N-0158"),   # uploaded 2026-10-21T05:05Z; 85 (It 43, NK 33, HU 6, Tshopo 2, NU 1) / 44
    ("2026-10-20", 9704, 4687, "N-0159"),   # uploaded 2026-10-21T21:06Z; 67 (It 37, NK 29, Tshopo 1) / 41
    ("2026-10-21", 9765, 4727, "N-0160"),   # uploaded 2026-10-24T08:30Z; stated 71 / 41 but the cumulative
                                            # rises 61 / 40: Beni 553 -> 552 while stating 9 new cases, Beni
                                            # deaths 365 -> 372 while stating 8 (DATA_NOTE_BENI_REVISION)
    ("2026-10-22", 9816, 4757, "N-0161"),   # uploaded 2026-10-24T10:55Z; 51 / 30; positivity 9.4 %
    ("2026-10-23", 9876, 4803, "N-0162"),   # uploaded 2026-10-25T10:11Z (file named ..._163_23_10_2026); 60 / 46
    ("2026-10-24", 9964, 4841, "N-0163"),   # uploaded 2026-10-26T06:34Z; 88 (It 44, NK 39, HU 5) / 38
    ("2026-10-25", 10060, 4887, "N-0164"),  # uploaded 2026-10-27T08:09Z; ANCHOR (observed, no imputation);
                                            # 96 (NK 58: Beni 35, It 32, Tshopo 6) / 46 (40 community);
                                            # newest asset on insp.cd at the cutoff (N-0165/166 not uploaded
                                            # at 2026-10-28 00:40 UTC)
]
DAILY = {dt.date.fromisoformat(d): (c, m, s) for d, c, m, s in DAILY_ROWS}

# Weekly-new confirmed (Sunday-ending weeks).  Weeks to 13 Sep are the
# de-contaminated series carried by the previous runs' corrections register
# (raw values differ where WHO reconciliation batches or silent retrospective
# additions were stripped: wk30 raw 839/470, wk32 deaths raw 304, wk33 deaths
# raw 367).  Weeks 38-42 are computed from the daily tables of earlier runs;
# week 43 is computed from DAILY below.
WEEKLY_HIST = {
    dt.date(2026, 7, 26): (567, 296),
    dt.date(2026, 8, 2): (540, 257),
    dt.date(2026, 8, 9): (579, 289),
    dt.date(2026, 8, 16): (640, 364),
    dt.date(2026, 8, 23): (563, 302),
    dt.date(2026, 8, 30): (516, 270),
    dt.date(2026, 9, 6): (586, 276),
    dt.date(2026, 9, 13): (572, 284),
    dt.date(2026, 9, 20): (475, 222),
    dt.date(2026, 9, 27): (383, 192),
    dt.date(2026, 10, 4): (487, 224),      # includes the derived 3 Oct day (N-0142 never published)
    dt.date(2026, 10, 11): (463, 233),
    dt.date(2026, 10, 18): (486, 221),     # cumulative basis (stated 24-h counts sum to 487)
}
WEEKS_FROM_DAILY = [dt.date(2026, 10, 25)]  # week 43 = 10,060 - 9,552 = 508 / 4,887 - 4,602 = 285

# Observed days INSIDE the +1 window (Mon 26 / Tue 27 Oct): none — N-0165 and
# N-0166 do not exist on insp.cd at the forecast date.  (date, cases, deaths)
OBSERVED_IN_WINDOW = []

# Anchor imputation machinery (kept for runs whose anchor Sunday is unpublished).
# This run's anchor Sunday (25 Oct, N-0164) IS published, so IMPUTE_ANCHOR is
# False and ANCHOR_OVERRIDE is None; the day-of-week profile is still used for
# the partial-week share if OBSERVED_IN_WINDOW is non-empty.
IMPUTE_ANCHOR = False
IMPUTE_SHADE = 1.0
ANCHOR_OVERRIDE = None
# Silent revision inside week 43: N-0160 (21 Oct) states 71 cases / 41 deaths
# in 24 h but the cumulative rises 61 / 40 (Beni 553 -> 552 with 9 stated new
# cases; Beni deaths 365 -> 372 with 8 stated).  Week 43 is taken on the
# CUMULATIVE basis (508 / 285; the stated counts sum to 518 / 286) because the
# forecasts are scored against the cumulative series.  No reconciliation
# language appears in any of N-0158..N-0164.
DATA_NOTE_BENI_REVISION = ("N-0160: Beni cumulative -10 cases / -1 death against stated counts", -10, -1)
DOW_PROFILE_WEEKS = [dt.date(2026, 9, 20), dt.date(2026, 9, 27), dt.date(2026, 10, 4),
                     dt.date(2026, 10, 11), dt.date(2026, 10, 18), dt.date(2026, 10, 25)]

# Provincial cumulative confirmed cases / deaths at 25 Oct (INSP N-0164 Tableau 1)
# and provincial weekly-new cases for the Sunday-ending weeks 40..43 (INSP daily
# provincial tables, Tableau 1/2 of N-0136..N-0164; week 43 = 19-25 Oct, all
# seven days observed, cumulative basis).  Used for the border-relevance shares
# in Spillover.
PROVINCE_CUM_25OCT = {              # INSP N-0164 Tableau 1 (cases, deaths)
    "Ituri": (7211, 3370), "Nord-Kivu": (2309, 1293), "Haut-Uele": (436, 190),
    "Tshopo": (83, 27), "Bas-Uele": (13, 4), "Sud-Kivu": (3, 1), "Sud-Ubangi": (2, 1),
    "Nord-Ubangi": (3, 1),          # ZS Wapinda; third case 19 Oct (N-0158)
}
PROVINCE_WEEKLY_CASES = {           # wk40, wk41, wk42, wk43 (Sunday-ending); wk43 daily (stated):
    "Ituri": [268, 245, 266, 251],      # 43, 37, 40, 27, 28, 44, 32
    "Nord-Kivu": [188, 182, 173, 225],  # 33, 29, 27, 20, 29, 39, 58 (stated 235; -10 Beni revision)
    "Haut-Uele": [24, 24, 32, 21],      # 6, 0, 4, 4, 2, 5, 0
    "Tshopo": [7, 9, 14, 10],           # 2, 1, 0, 0, 1, 0, 6
    "Bas-Uele": [0, 3, 0, 0],
    "Sud-Kivu": [0, 0, 0, 0], "Sud-Ubangi": [0, 0, 0, 0],
    "Nord-Ubangi": [0, 0, 2, 1],        # 16 Oct x2, 19 Oct x1
}
# Health zones adjoining a neighbour's border ("border belt"): weekly-new
# confirmed cases in wk42 and wk43 (INSP Tableau 2 deltas, cumulative basis).
# Used for SPILL_PROXIMITY (Spillover): the belt's share of national incidence
# is what changed this week, not the provincial mix.
BORDER_BELT_WEEKLY = {
    "Uganda": {"Mutwanga": (1, 20), "Aru": (1, 13), "Mahagi": (0, 1), "Ariwara": (0, 0),
               "Tchomia": (0, 9)},                         # Kasindi/Mpondwe; West Nile; Lake Albert
    "South Sudan": {"Aru": (1, 13), "Dungu": (0, 0), "Watsa": (0, 0)},
    "Central African Republic": {"Wapinda": (2, 1), "Dakwa": (0, 0), "Yakoma": (0, 0),
                                 "Bosobolo": (0, 0)},
}
# Which provinces' incidence fronts which neighbour (weights sum to the share of
# national incidence deemed border-relevant; Ituri is split between the Uganda
# front (Lake Albert / Mahagi-Aru axis, ~all of Ituri's mobility eastward) and
# the South Sudan front (Aru/Ariwara, small)).
BORDER_PROVINCES = {
    "Uganda":                   {"Ituri": 0.60, "Nord-Kivu": 0.80, "Haut-Uele": 0.15},
    "South Sudan":              {"Ituri": 0.10, "Haut-Uele": 0.70, "Bas-Uele": 0.20},
    "Central African Republic": {"Bas-Uele": 0.60, "Haut-Uele": 0.10, "Sud-Ubangi": 0.50, "Tshopo": 0.05,
                                 "Nord-Ubangi": 0.70},
    "Rwanda":                   {"Nord-Kivu": 0.35, "Sud-Kivu": 0.50},
    "Republic of the Congo":    {"Sud-Ubangi": 0.50, "Tshopo": 0.10, "Nord-Ubangi": 0.10},
    "Burundi":                  {"Sud-Kivu": 0.50, "Nord-Kivu": 0.05},
    "Tanzania":                 {"Sud-Kivu": 0.20, "Nord-Kivu": 0.05, "Ituri": 0.02},
    "Zambia":                   {"Ituri": 0.02, "Nord-Kivu": 0.03, "Tshopo": 0.05},
    "Angola":                   {"Ituri": 0.02, "Nord-Kivu": 0.02, "Tshopo": 0.05},
}

# =============================================================================
# 2. PARAMS — every judgment call, named
# =============================================================================
P = dict(
    # ---- Numbers: weekly log-growth random walk with mean reversion ----------
    # Current weekly level (reported cases/week): weighted blend of the last two
    # weeks (most recent first).  Week 43 (508 on the cumulative basis; 518 by
    # the stated 24-hour counts, all seven days observed in INSP N-0158..N-0164)
    # and week 42 (486).  Week 43 closes with an 88 / 96 Saturday-Sunday pair
    # (Nord-Kivu 58 on the Sunday, positivity 30.7 %, Beni 35 of which 20
    # community deaths) after a flat 51-71 Tuesday-Friday, so the week's count
    # is read through a blend rather than taken alone: 0.7/0.3 -> 501 cases,
    # 266 deaths.  The last three weeks' mean is 486; the Mon-Fri run-rate of
    # week 43 (65/day = 455/week) sits below the blend, the weekend pair
    # (92/day) far above it.
    LEVEL_WEIGHTS=(0.7, 0.3),
    # Prior on the current weekly log-growth rate g0: centred on a shrunk
    # estimate of the recent trend with sd G0_SD.  The trend is the ordinary
    # least-squares slope of log(weekly cases) over the last TREND_WEEKS weeks.
    # TREND_WEEKS is 6 this run, i.e. the whole plateau since the series left
    # the 570-590 level (475, 383, 487, 463, 486, 508 -> +0.029/week).  The rule
    # (unchanged): the window is the current regime, never shorter than the
    # regime's lowest point plus its rebound.  Shorter windows now all read
    # upward (five-week +0.056, three-week +0.046, two-week end-point +0.046)
    # because the last three weeks rose 463 -> 486 -> 508 (+4.5 % each); WHO
    # AFRO SitRep 23's 21-day comparison flipped from -18.4 % to +10.4 % and
    # reads "a modest upward trend".  SHRINK_TREND 0.5: the no-change null has
    # beaten seven of thirteen directional calls in this series.  G0_SD 0.13:
    # the sd of the weekly log step over weeks 31-43 is 0.13.
    TREND_WEEKS=6,
    SHRINK_TREND=0.5,
    G0_SD=0.13,
    # Weekly innovation sd of the growth rate (random walk) and mean reversion
    # of g toward G_LONGRUN with coefficient PHI per week.  G_LONGRUN stays 0:
    # the published model (release v3.1.0, 27 Oct, data cut advanced to
    # SitRep 163 / 24 Oct) has Rt median 1.04 (30 % 0.91-1.04, 90 % 0.72-1.27),
    # growth -0.007 to +0.003 per day (30 %), Ituri P(R>1) 36 %, Nord-Kivu
    # 47 %, Tshopo 61 %, Nord-Ubangi 74 %; its Rt projected to 30 Oct is 0.99;
    # WHO DON 622 reads "sustained, high-level transmission continues"; UKHSA
    # "high and fluctuating".  Neither direction earns the long run.
    G_INNOV_SD=0.10,
    PHI=0.70,
    G_LONGRUN=0.0,
    # Negative-binomial overdispersion of weekly counts around the path mean
    # (size parameter).  Daily counts ranged 51-96 in week 43 and 40-97 in
    # week 42; the weekly log steps of the last four weeks are +0.24, -0.05,
    # +0.05, +0.04 (CV ~0.11 at 500/week with size 80).  Deaths: the weekly
    # log steps are +0.15, +0.04, -0.05, +0.25 and the week-43 death/case
    # ratio (0.57) is the highest since week 33 -> size 60 -> 50.
    NB_SIZE_CASES=80.0,
    NB_SIZE_DEATHS=50.0,
    # Reporting-shock mixture: each week, with prob P_SHOCK the reported count
    # is multiplied by a lognormal factor with sd SHOCK_SD (backlog dumps or
    # data-validation suppressions: 22 Jul WHO batch, 22 Aug incomplete day,
    # 26 Sep Mandima dump, 3 Oct unpublished day (102), the 40 / 97 pair of
    # 17-18 Oct, the -1 seam of 12 Oct, the -10 Beni revision of 21 Oct, the
    # 88 / 96 pair of 24-25 Oct with 27 post-mortem confirmations in Nord-Kivu
    # on the Sunday).  Held at 0.15: the +1/+2 windows carry named one-off
    # events on both sides — the Nord-Kivu health unions' strike notice
    # (expires ~29 Oct, Beni-Butembo-Lubero; no governor reply found), the
    # Nia-Nia "greve seche" (surveillance suspended since 23 Oct), the
    # Rwampara / Kasenyi ultimata (renewed 24 Oct), Bafwasende not transmitting
    # after the killing of a nurse (24-25 Oct), Ituri alert/contact data absent
    # from N-0164, 72 partners still barred, on the suppressing side; the
    # Nord-Kivu provincial ledger running 114 cases / 131 deaths above the
    # national table (2,423 / 1,424 vs 2,309 / 1,293 at 25 Oct), Mangina/Beni
    # community-death catch-up (WHO team access from ~8 Oct; Beni CTE at 200 %
    # of design), the Biakato laboratory, on the raising side.
    P_SHOCK=0.15,
    SHOCK_SD=0.22,
    # ---- Deaths: reported deaths = lagged cases x death-to-case ratio --------
    # Ratio of reported new deaths to reported new cases (same week + previous
    # week mix); centred on the recent mean with logit-normal uncertainty.
    DCR_LAG_WEIGHT=0.35,         # weight on previous week's cases
    DCR_MEAN=None,               # filled from data (recent 4-week mean)
    DCR_SD_LOGIT=0.15,           # between-week sd of the ratio (logit scale); weekly
                                 # ratios ran 0.46-0.57 over the last four weeks
                                 # (0.12 -> 0.15 after week 43's 0.57)
    DCR_DRIFT_PER_WEEK=0.0,      # no drift: Nord-Kivu (CFR 56 %) rising to 44 % of
                                 # new cases and the community-death share back up
                                 # to 64 % (87 % on 25 Oct) push the ratio up; the
                                 # four-week mean (0.51) already carries week 43;
                                 # the published model's delay-corrected confirmed
                                 # CFR is 47.0 %, so the week-43 ratio is read as
                                 # partly a community-death catch-up (35.5 % of the
                                 # week's cases were confirmed post mortem, 28 % in
                                 # week 42) that reverts toward the mean
    # ---- Turning points -------------------------------------------------------
    # Regime classification thresholds on log(new_+k / current level).
    TP_PLATEAU_BAND=0.15,        # |log ratio| <= band  -> "near-zero net change".
                                 # Tied to the reported series' own one-step noise:
                                 # the sd of the weekly log step over weeks 31-43
                                 # is 0.13, so a net change inside +-15 % is not
                                 # distinguishable from noise
    TP_EXCURSION_BAND=0.30,      # plateau regime only: an intermediate week counts as
                                 # an up-then-down / down-then-up excursion (-> the
                                 # 'plateau' event rather than continued_trend) only
                                 # if it left +-30 % of the current level, i.e. two
                                 # noise sds (week 40's own step was +0.24)
    TP_CURRENT_REGIME="plateau", # 475 -> 383 -> 487 -> 463 -> 486 -> 508: three
                                 # consecutive +4.5 % steps are a drift of a third
                                 # of one noise sd each; the six-week slope is
                                 # +0.029/week (doubling time ~24 weeks); the series
                                 # has sat in 383-640 for thirteen weeks; Rt
                                 # straddles 1 in the published model (0.72-1.27).
                                 # A drift this size inside the band is the
                                 # plateau regime, not a growth regime.
    TP_TREND_TOL=0.35,           # (used only in the 'decline'/'growth' branches)
    # ---- Spillover ------------------------------------------------------------
    # Weekly importation hazard for neighbour i on a path:
    #   h_i(k) = BASE_HAZARD_PER_CASE * DEST_SHARE_i * PROXIMITY_i
    #            * (national weekly cases on the path)
    # BASE_HAZARD_PER_CASE: posterior mean of export events per DRC case, Gamma
    # prior from Kivu 2018-20 (2 export events / 3,470 cases) updated with the
    # export events observed in this outbreak since Uganda's last import
    # (16 Jul): 1.9 weighted events over ~7,760 cases --
    #   (1) the Kenyan resident of DRC, Beni -> Kampala (2 Oct) -> Nairobi
    #       (3 Oct), confirmed in Kenya 6 Oct, index of a nine-case Kenyan
    #       cluster whose last case was reported 20 Oct (weight 1.0);
    #   (2) the Nigerian case confirmed in Abuja on 20 Oct: she was in Uganda
    #       (Kampala) 16 Sep - 3 Oct, her virus differs from the Kenyan index's
    #       "by only one mutation" (Nigeria's minister, 23 Oct), Switzerland
    #       says she was infected in Uganda, WHO / Africa CDC / Nigeria have
    #       no evidence of a DRC visit, Uganda says she went to eastern DRC;
    #       relatives from West Nile "who had been to Congo" visited her in
    #       Kampala.  Weight 0.9 -> 0.5: she is an export of this outbreak's
    #       virus, but half the probability now sits on a linked secondary
    #       infection on Ugandan soil rather than an independent DRC export;
    #   (3) the confirmed Mutwanga (Kasindi) patient who crossed into Uganda
    #       and died there (Mutwanga chief medical officer, 12 Oct): Uganda's
    #       Health Minister said on 26 Oct that Kasese District has "no
    #       confirmed cases or deaths, dismissing reports to the contrary";
    #       weight 0.7 -> 0.4 (not confirmed; not explicitly denied).
    SPILL_PRIOR_EVENTS=2.0,
    SPILL_PRIOR_CASES=3470.0,
    SPILL_OBS_EVENTS=1.9,        # Kenya 1.0 + Nigeria 0.5 + Kasindi -> Uganda 0.4
    SPILL_OBS_CASES=7760.0,      # DRC confirmed cases 17 Jul - 25 Oct (~2,300 -> 10,060)
    # Destination share of an export event: P(the exported case is confirmed
    # in country i | an export event occurs).  Shares sum to 1 over the nine
    # neighbours plus "other" (Kenya, Nigeria, overseas medevacs...), so that
    # the base rate is the rate of export events to ANY destination, as it is
    # measured.  Uganda 0.50 -> 0.55 and "other" 0.15 -> 0.11: the two October
    # air exports now look like one linked cluster (one mutation apart, both
    # through Entebbe on 3 Oct) rather than two independent ones, and both
    # realised exposures (Kampala transit; the Nigerian case's Uganda stay)
    # point at Uganda as the staging country.  CAR 0.07 -> 0.08: the second
    # confirmed Nord-Ubangi patient escaped isolation at HGR Wapinda (24 Oct,
    # still at large 26 Oct), suspects at Bosobolo and Yakoma (both Ubangi
    # river-border zones facing CAR), no CTE or isolation space in the
    # province, alert data "ND".  South Sudan 0.09 (Aru / Ania near the
    # tri-border; Watsa suspects uninvestigated; SIMEX done, readiness 72.5 %,
    # 23 of 23 alerts negative).  Rwanda 0.065 -> 0.06 (Kayna 0/330 contacts
    # seen but no case; Goma, Alimbongo, Sud-Kivu silent).  Others trimmed
    # pro rata.
    SPILL_DEST_SHARE={
        "Uganda": 0.55, "South Sudan": 0.09, "Central African Republic": 0.08,
        "Rwanda": 0.06, "Republic of the Congo": 0.04, "Burundi": 0.03,
        "Tanzania": 0.02, "Zambia": 0.01, "Angola": 0.01,
        "other": 0.11,
    },
    # Border-belt proximity multiplier on the hazard (1.0 = the base rate's
    # implicit border exposure).  The hazard is proportional to NATIONAL
    # weekly cases; this factor carries what changed inside the national
    # count: the share of incidence in zones that touch the neighbour's border
    # (BORDER_BELT_WEEKLY).  Uganda: Mutwanga 1 -> 20 in a week (Kasindi town,
    # at the Mpondwe crossing, 20 confirmed / 12 deaths on 26 Oct vs 5 on
    # 12 Oct; "La Frontiere" health area 9 / 6; a confirmed body in a shared
    # taxi intercepted at PoC Kasindi; no CTE until Bulongo is built), Aru
    # 1 -> 13 (Ania reference centre closed after ~15 cases incl. ~10 health
    # workers; West Nile / Arua-Koboko border), Tchomia 0 -> 9 (Lake Albert):
    # the belt went from 0.4 % to 8.5 % of national incidence.  Uganda's
    # 25 Oct measures (non-essential travel barred, 21-day self-paid
    # quarantine, transit ban) cut flow but raise the detection of what
    # crosses; net the multiplier is 1.3, not the belt's own ratio.  CAR 1.3:
    # a confirmed patient at large in Wapinda and suspects in two river-border
    # zones.  South Sudan 1.1 (Aru/Ania).  All others 1.0.
    SPILL_PROXIMITY={
        "Uganda": 1.3, "Central African Republic": 1.3, "South Sudan": 1.1,
    },
    # P(local transmission observed by +k | importation observed by +j), with a
    # one-week detection/generation lag: an importation in week j can yield a
    # reported locally acquired case from week j+1.  ONWARD_P is the per-import
    # probability of >=1 onward confirmed case within the window.
    SPILL_ONWARD_P={
        "Uganda": 0.35, "South Sudan": 0.45, "Central African Republic": 0.45,
        "Rwanda": 0.25, "Republic of the Congo": 0.40, "Burundi": 0.40,
        "Tanzania": 0.35, "Zambia": 0.35, "Angola": 0.35,
    },
    SPILL_LOCAL_LAG_WEEKS=1,
    # Uganda-specific exposures already realised before the cutoff, each a
    # (name, P(Uganda-confirmed imported case over the four weeks), cumulative
    # timing by horizon, P(>= 1 Uganda-confirmed locally acquired case),
    # cumulative timing).  Independent of the DRC path.  A Uganda-confirmed
    # secondary case counts for imported_case (any origin) as well as for
    # local_transmission.
    # (a) KAMPALA transit of the Kenya-confirmed index (2-3 Oct): CLOSED —
    #     Uganda's 60 contacts completed 21 days and were discharged (reported
    #     27 Oct); retired (was 0.015).
    # (b) NIGERIA case / possible Ugandan acquisition: she stayed in Kansanga
    #     (Kampala) 16 Sep - 3 Oct; Switzerland: infected "whilst travelling to
    #     Uganda"; one mutation from the Kenyan index; West Nile relatives
    #     "who had been to Congo" visited her; Uganda is tracing her phone
    #     contacts, "especially Congolese numbers", and calls the tracing
    #     "extremely difficult".  P(infected in Uganda) ~0.5 (was 0.10) x
    #     P(the undetected chain that infected her yields a Uganda-confirmed
    #     case by +4) ~0.08 (her own Uganda contacts' 21-day window from 3 Oct
    #     closed ~24 Oct with no case; the source chain would be three
    #     generations on with nothing detected) = 0.04 (was 0.035), spread
    #     over +1..+4.
    # (c) KASINDI escapee: two more weeks with no Ugandan confirmation and the
    #     Health Minister's 26 Oct statement that Kasese has no confirmed
    #     cases or deaths; import component 0.05 -> 0.02, local component
    #     0.06 -> 0.02 (an unsafe burial ~10 Oct would have produced
    #     detectable secondary cases by now).
    UG_EXPOSURES=[
        # chain-type exposures carry their probability in the LOCAL slot only:
        # a Uganda-confirmed secondary case enters imported_case through the
        # local term below, so an import-slot entry would double count it
        ("Nigeria case / possible Ugandan acquisition", 0.0, (1.0, 1.0, 1.0, 1.0), 0.04, (0.35, 0.65, 0.85, 1.00)),
        ("Kasindi escapee import", 0.02, (0.50, 0.80, 1.00, 1.00), 0.0, (1.0, 1.0, 1.0, 1.0)),
        ("Kasindi escapee local", 0.02, (0.50, 0.80, 1.00, 1.00), 0.02, (0.50, 0.80, 1.00, 1.00)),
    ],
    # ---- Underreporting -------------------------------------------------------
    # Signals are (median reporting rate, logit sd) pairs, combined by
    # precision weighting on the logit scale, then widened by UR_EXTRA_SD to
    # reflect shared blind spots.
    UR_SIGNALS_CASES=[
        # epiforecasts joint model, confirmed-pipeline ascertainment
        # p_drc_national 30 % 0.530-0.628, 60 % 0.469-0.705, 90 % 0.381-0.841
        # (release v3.1.0, 27 Oct, data cut 24 Oct); cumulative infections
        # 14,202-29,642 (90 %), "1.4-3.0x the 9,876 confirmed"
        ("epiforecasts p_drc", 0.58, 0.50),
        # epiforecasts onset-triangle "median modelled onset ascertainment"
        # 90 % 0.27-0.557 (same release)
        ("epiforecasts onset-triangle ascertainment", 0.40, 0.55),
        # MoH officials, 13 Oct (AP): confirmed cases "only about a third of
        # all cases"; no newer statement (AP 27 Oct repeats the Africa CDC
        # "80 % outside monitored contacts" line instead)
        ("MoH 'confirmed = one third of all cases'", 0.35, 0.60),
        # Chain visibility: AP / Africa CDC (27 Oct) "about 80 % of new cases
        # come from outside monitored contacts" (benchmark >= 95 %; was
        # "> 70 %" on 6-11 Oct); national contact follow-up 77.8 % (19 Oct) ->
        # 89.1 % (22 Oct, with the Nord-Kivu denominator cut by 8,000 in a day)
        # -> 81.6 % (25 Oct, Ituri not transmitting); Kayna 0 of 330 and
        # Manguredjipa 0 of 71 (24 Oct); Bunia 26 % (18 Oct); 184 of week
        # 43's 518 stated cases (35.5 %) were confirmed post mortem (28 % in
        # week 42).  0.38 -> 0.36.
        ("chain visibility (known-contact share)", 0.36, 0.60),
        # Alert cascade: INSP SE41 table: 61.2 % of validated alerts tested
        # (3,301 / 5,394, 28 Sep - 18 Oct; MMWR had 72 % for Jul-Aug) x share
        # of true cases that raise an alert at all (~0.75); WHO AFRO SitRep
        # 23: 48 % of investigated suspects isolated within 24 h; 107
        # validated suspects not investigated on 25 Oct (100 in Nord-Kivu),
        # 626 unverified Nord-Kivu alerts on 23 Oct; Nord-Kivu bulletin 22
        # Oct: 188 suspects (51 dead), 124 sampled; Nia-Nia surveillance
        # suspended by strike from 23 Oct; Bafwasende not transmitting.
        # 0.55 -> 0.50.
        ("alert cascade", 0.50, 0.50),
        # CFR coherence: observed confirmed CFR 48.6 %, delay-corrected 47.0 %
        # (43.4-51.0), structural 52.2 % (40.7-63.3) in the model vs the HCW
        # cohort 28 % and historical BDBV 30-50 %; given death reporting ~0.8,
        # a true CFR of 35-45 % implies rr_c ~0.6-0.75.  0.62 -> 0.60 (week 43's
        # 0.57 death/case ratio widens the gap between observed and plausible
        # true CFR).
        ("CFR coherence", 0.60, 0.50),
    ],
    UR_SIGNALS_DEATHS=[
        # epiforecasts death_ascertainment 90 % 0.792-0.953 (v3.1.0)
        ("epiforecasts death_ascertainment", 0.89, 0.45),
        # Community-death channel: 64 % of week 43's confirmed deaths were
        # community deaths (184 of 286; 87 % on 25 Oct); DON 622: 307 of 482
        # (64 %) since 8 Oct; AP (27 Oct): "at least half of recorded deaths
        # occurred among people never admitted"; Ituri EDS completion 59-74 %,
        # 17-29 % of bodies at alerted deaths not swabbed, 21-23 failed EDS /
        # day; Nord-Kivu 44-57 EDS carried over daily for lack of consent;
        # the Nord-Kivu provincial ledger (1,424 deaths at 25 Oct) runs 10 %
        # above the INSP table (1,293); an unswabbed or un-alerted community
        # death is never counted (DRC reports zero probable deaths).
        # 0.70 -> 0.68.
        ("community-death capture", 0.68, 0.50),
        # CFR coherence: rr_d = rr_c x observed CFR / true CFR with rr_c ~0.5
        # and true CFR 35-45 %
        ("CFR coherence", 0.68, 0.60),
    ],
    UR_EXTRA_SD=0.35,            # shared blind spots of all surveillance-derived signals
    # ---- Late reporting -------------------------------------------------------
    # Onset -> confirmed-report delay for eventually-reported cases: gamma with
    # uncertain mean (lognormal) and shape; plus a slow "backlog" component.
    # Mean 7.0 d (shape 2.2; was 7.3), mixed with the 9 % backlog component
    # below, gives an overall share of eventual reports arriving within 7 days
    # of onset of ~0.55, matching the published model's 0.516-0.582 (v3.1.0,
    # data cut 24 Oct; was 0.526-0.542) and its report-to-receipt 4.0-6.3 d;
    # Biakato (Mandima) and the 26-lab network shorten the fast path.  The
    # backlog share rises 0.08 -> 0.09: the -10 Beni revision, the Nord-Kivu
    # provincial ledger 114 cases above the national table, Bafwasende not
    # transmitting, Ituri's alert/contact sections absent from N-0164, the
    # Nia-Nia strike (confirmations deferred, not lost), 3 confirmed patients
    # fled care in Bafwasende, the escaped Wapinda patient.
    LR_CASE_DELAY_MEAN=7.0, LR_CASE_DELAY_MEAN_SD_LOG=0.15, LR_CASE_DELAY_SHAPE=2.2,
    LR_CASE_BACKLOG_P=0.09, LR_CASE_BACKLOG_P_SD_LOG=0.5, LR_CASE_BACKLOG_MEAN=21.0,
    # Death -> confirmed-death report delay: in-care deaths next day, community
    # deaths by post-mortem swab in 1-4 d; the visible queue grew (Nord-Kivu
    # 44-57 carried-over EDS every day of week 43, Ituri 21-23 failures/day,
    # 17-29 % of bodies not swabbed) -> backlog p 0.07 -> 0.08
    LR_DEATH_DELAY_MEAN=3.3, LR_DEATH_DELAY_MEAN_SD_LOG=0.20, LR_DEATH_DELAY_SHAPE=1.6,
    LR_DEATH_BACKLOG_P=0.08, LR_DEATH_BACKLOG_P_SD_LOG=0.5, LR_DEATH_BACKLOG_MEAN=18.0,
    LR_PUBLICATION_LAG_DAYS=0,   # sitrep publication lag is NOT counted: counts
                                 # are keyed on the reporting date
)


# =============================================================================
# 3. HELPERS
# =============================================================================
def qstr(vals, dp):
    return [f"{v:.{dp}f}" for v in vals]


def quantiles(x, integer=False):
    q = np.quantile(np.asarray(x, dtype=float), QPROBS)
    q = np.maximum.accumulate(q)               # enforce ordering (already sorted)
    if integer:
        q = np.rint(q).astype(int)
        q = np.maximum.accumulate(q)
        q = np.maximum(q, 0)
    return q


def write_csv(sub, header, rows):
    path = os.path.join(OUT, sub, f"{STAMP}{RUN_SUFFIX}_full.csv")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    print(f"wrote {os.path.relpath(path, ROOT)}  ({len(rows)} rows)")
    return path


def nb_draw(rng, mean, size):
    """Negative binomial with mean `mean` and size (dispersion) parameter."""
    mean = np.maximum(mean, 1e-9)
    p = size / (size + mean)
    return rng.negative_binomial(size, p)


def logit(p):
    return math.log(p / (1 - p))


def expit(x):
    return 1.0 / (1.0 + np.exp(-x))


def dfa(k):
    return (HORIZON_DATES[k - 1] - ANCHOR_DATE).days


# =============================================================================
# 4. NUMBERS — joint simulation of reported weekly-new cases and deaths
# =============================================================================
def simulate_numbers(rng, D):
    """Return dict with arrays [N_PATHS, 4] of new cases / deaths per horizon
    week and cumulative counts, plus the weekly growth factors used."""
    n = N_PATHS
    level_c = D["level_cases"]           # current weekly level (cases)
    g0_mean = D["g0_mean"]

    # growth-rate path: g_k = G_LONGRUN + PHI*(g_{k-1}-G_LONGRUN) + eps
    g = np.empty((n, 4))
    g_prev = rng.normal(g0_mean, P["G0_SD"], n)
    for k in range(4):
        g_prev = P["G_LONGRUN"] + P["PHI"] * (g_prev - P["G_LONGRUN"]) \
            + rng.normal(0.0, P["G_INNOV_SD"], n)
        g[:, k] = g_prev

    # expected weekly cases along the path
    lam = np.empty((n, 4))
    lam[:, 0] = level_c * np.exp(g[:, 0])
    for k in range(1, 4):
        lam[:, k] = lam[:, k - 1] * np.exp(g[:, k])

    # reporting shocks (multiplicative, occasional)
    shock = np.where(rng.random((n, 4)) < P["P_SHOCK"],
                     np.exp(rng.normal(0.0, P["SHOCK_SD"], (n, 4))), 1.0)
    lam_rep = lam * shock

    new_c = nb_draw(rng, lam_rep, P["NB_SIZE_CASES"]).astype(float)

    # partially observed +1 week: observed days are fixed, remainder simulated
    obs_c = D["obs_in_window_cases"]
    obs_d = D["obs_in_window_deaths"]
    rem_share_c = D["remaining_share_cases"]   # share of the week's cases still to come
    rem_share_d = D["remaining_share_deaths"]
    if obs_c is not None:
        new_c[:, 0] = obs_c + nb_draw(rng, lam_rep[:, 0] * rem_share_c,
                                      P["NB_SIZE_CASES"] * rem_share_c)

    # deaths: ratio to (mix of this week's and last week's cases)
    dcr_logit = rng.normal(logit(P["DCR_MEAN"]), P["DCR_SD_LOGIT"], (n, 4)) \
        + P["DCR_DRIFT_PER_WEEK"] * np.arange(1, 5)
    dcr = expit(dcr_logit)
    prev_c = np.concatenate([np.full((n, 1), D["last_week_cases"]), new_c[:, :3]], axis=1)
    base = (1 - P["DCR_LAG_WEIGHT"]) * new_c + P["DCR_LAG_WEIGHT"] * prev_c
    mu_d = dcr * base
    new_d = nb_draw(rng, mu_d, P["NB_SIZE_DEATHS"]).astype(float)
    if obs_d is not None:
        new_d[:, 0] = obs_d + nb_draw(rng, mu_d[:, 0] * rem_share_d,
                                      P["NB_SIZE_DEATHS"] * rem_share_d)

    cum_c = D["anchor_cases"] + np.cumsum(new_c, axis=1)
    cum_d = D["anchor_deaths"] + np.cumsum(new_d, axis=1)
    return dict(new_c=new_c, new_d=new_d, cum_c=cum_c, cum_d=cum_d, g=g, lam=lam)


def emit_numbers(S, D):
    header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
              "type", "horizon", "horizon_date"] + QCOLS
    rows = []
    for metric, new, cum in (("cases", S["new_c"], S["cum_c"]),
                             ("deaths", S["new_d"], S["cum_d"])):
        for typ, arr in (("new", new), ("cumulative", cum)):
            for k in HORIZONS:
                q = quantiles(arr[:, k - 1], integer=True)
                rows.append([STAMP, ANCHOR_DATE.isoformat(), dfa(k), COUNTRY, metric, typ,
                             f"+{k}", HORIZON_DATES[k - 1].isoformat()] + [int(v) for v in q])
    return write_csv("numbers", header, rows), rows


# =============================================================================
# 5. TURNING POINTS — classify each path
# =============================================================================
def classify_paths(new, current_level, trend_g):
    """Return dict event -> probability array over horizons [4], from paths.

    Regimes are defined on the NET change of the weekly-new reported series at
    the END of +k relative to the current level (log ratio r_k):
      plateau        |r_k| <= band                  (net near-zero change; this
                     includes up-then-down and down-then-up excursions)
      reacceleration r_k >  band                    (net upward / rebound)
      steeper        r_k < -band                    (net downward)
    The current regime (P["TP_CURRENT_REGIME"]) decides which of these is
    "continued_trend":
      'decline'  -> continued_trend = net downward paths within TP_TREND_TOL of
                    the extrapolated trend k*trend_g; paths falling much faster
                    than the trend are peak_decline (the turn accelerates into
                    a collapse); paths rising above +band are reacceleration;
                    |r_k| <= band is plateau (the decline stalls).
      'plateau'  -> continued_trend = |r_k| <= band with no excursion beyond
                    TP_EXCURSION_BAND at an intermediate horizon; up-then-back
                    (or down-then-back) beyond that wider band = plateau;
                    r_k > band = reacceleration; r_k < -band = peak_decline.
                    (At +1 there is no intermediate horizon, so 'plateau' is 0
                    and every inside-band path is continued_trend.)
      'growth'   -> mirror image of 'decline'.
    """
    band = P["TP_PLATEAU_BAND"]
    tol = P["TP_TREND_TOL"]
    regime = P["TP_CURRENT_REGIME"]
    n = new.shape[0]
    r = np.log(np.maximum(new, 0.5) / current_level)          # [n,4]
    out = {e: np.zeros(4) for e in ("continued_trend", "reacceleration", "plateau",
                                    "peak_decline")}
    for k in range(4):
        rk = r[:, k]
        if regime == "decline":
            trend = trend_g * (k + 1)                           # expected log ratio
            reacc = rk > band
            plat = np.abs(rk) <= band
            down = rk < -band
            cont = down & (rk >= trend - tol)                   # decline persists (gentler or as expected)
            peak = down & (rk < trend - tol)                    # collapse far steeper than trend
        elif regime == "growth":
            trend = trend_g * (k + 1)
            peak = rk < -band
            plat = np.abs(rk) <= band
            up = rk > band
            cont = up & (rk <= trend + tol)
            reacc = up & (rk > trend + tol)
        else:  # plateau
            reacc = rk > band
            peak = rk < -band
            inside = np.abs(rk) <= band
            exc_band = P["TP_EXCURSION_BAND"]
            excursion = np.any(np.abs(r[:, :k]) > exc_band, axis=1) if k > 0 else np.zeros(n, bool)
            plat = inside & excursion                            # up-then-down / down-then-up
            cont = inside & ~excursion                           # the plateau simply persists
        for e, m in (("continued_trend", cont), ("reacceleration", reacc),
                     ("plateau", plat), ("peak_decline", peak)):
            out[e][k] = m.mean()
    return out


def emit_turning_points(S, D):
    header = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric",
              "event", "horizon", "horizon_date", "probability"]
    rows = []
    probs = {}
    for metric, new, lvl, tg in (("cases", S["new_c"], D["level_cases"], D["trend_g_cases"]),
                                 ("deaths", S["new_d"], D["level_deaths"], D["trend_g_deaths"])):
        c = classify_paths(new, lvl, tg)
        probs[metric] = c
        for k in HORIZONS:
            i = k - 1
            reacc, plat, peak = c["reacceleration"][i], c["plateau"][i], c["peak_decline"][i]
            # round components first, derive the aggregates from the rounded
            # components so the identities hold exactly in the CSV
            reacc_r, plat_r, peak_r = round(reacc, 2), round(plat, 2), round(peak, 2)
            any_r = round(reacc_r + plat_r + peak_r, 2)
            cont_r = round(1.0 - any_r, 2)
            for event, p in (("continued_trend", cont_r), ("any_substantial_change", any_r),
                             ("plateau", plat_r), ("peak_decline", peak_r),
                             ("reacceleration", reacc_r)):
                rows.append([STAMP, ANCHOR_DATE.isoformat(), dfa(k), COUNTRY, metric, event,
                             f"+{k}", HORIZON_DATES[k - 1].isoformat(), f"{p:.2f}"])
    return write_csv("turning_points", header, rows), rows, probs


# =============================================================================
# 6. SPILLOVER — hazard driven by the simulated DRC trajectory
# =============================================================================
def simulate_spread(rng, S, D):
    """Per-neighbour weekly importation hazard on every simulated DRC path.

    h_i(k) = H_i,now * I_i(k) / I_i(now)
      H_i,now = BASE_PER_CASE * LEVEL_CASES_NOW * DEST_SHARE_i * PROXIMITY_i
                (the current weekly hazard of a confirmed importation in i;
                 BASE_PER_CASE is the rate of export events to any destination,
                 DEST_SHARE_i the share confirmed in country i and PROXIMITY_i
                 the border-belt multiplier, 1.0 unless named in
                 P["SPILL_PROXIMITY"])
      I_i(k)  = border-relevant DRC weekly incidence for neighbour i on the
                path = national weekly cases(k) * border_share_i(k) where the
                provincial mix is held at its current value, so
                I_i(k)/I_i(now) = new_cases(k) / level_now.
    P(import by +k) = 1 - exp(-sum_{j<=k} h_i(j)); ANY_NEIGHBOUR is computed
    on each path (neighbours conditionally independent given the DRC path)
    and then averaged, so the shared DRC trajectory induces the dependence.
    """
    n = N_PATHS
    base = (P["SPILL_PRIOR_EVENTS"] + P["SPILL_OBS_EVENTS"]) / \
           (P["SPILL_PRIOR_CASES"] + P["SPILL_OBS_CASES"])
    new_c = S["new_c"]                                           # [n,4]
    ratio = new_c / D["level_cases"]                             # trajectory factor
    imported, local = {}, {}
    lag = P["SPILL_LOCAL_LAG_WEEKS"]
    assert abs(sum(P["SPILL_DEST_SHARE"].values()) - 1.0) < 1e-9
    for nb in NEIGHBOURS:
        prox = P["SPILL_PROXIMITY"].get(nb, 1.0)
        H_now = base * D["level_cases"] * P["SPILL_DEST_SHARE"][nb] * prox
        haz = H_now * ratio
        H = np.cumsum(haz, axis=1)
        p_imp = 1.0 - np.exp(-H)
        p_loc = np.zeros_like(p_imp)
        for k in range(4):
            j = k - lag
            if j >= 0:
                p_loc[:, k] = p_imp[:, j] * P["SPILL_ONWARD_P"][nb]
            # importation during week k-lag+1 itself with an onward confirmed
            # case before the horizon (partial credit D["same_week_w"])
            jj = k - lag + 1
            if 0 <= jj <= k:
                inc = p_imp[:, jj] - (p_imp[:, jj - 1] if jj >= 1 else 0.0)
                p_loc[:, k] += inc * P["SPILL_ONWARD_P"][nb] * D["same_week_w"]
        if nb == "Uganda":
            # exposures already realised before the cutoff (P["UG_EXPOSURES"]):
            # independent of the DRC path.  A Uganda-confirmed secondary case
            # counts for imported_case (any origin) too.
            for _name, p_i, cum_i, p_l, cum_l in P["UG_EXPOSURES"]:
                ex_imp = p_i * np.array(cum_i)
                ex_loc = p_l * np.array(cum_l)
                p_imp = 1.0 - (1.0 - p_imp) * (1.0 - ex_imp) * (1.0 - ex_loc)
                p_loc = 1.0 - (1.0 - p_loc) * (1.0 - ex_loc)
        imported[nb] = p_imp
        local[nb] = np.minimum(p_loc, p_imp)
    any_imp = 1.0 - np.prod([1.0 - imported[nb] for nb in NEIGHBOURS], axis=0)
    any_loc = 1.0 - np.prod([1.0 - local[nb] for nb in NEIGHBOURS], axis=0)
    res = {nb: (imported[nb].mean(axis=0), local[nb].mean(axis=0)) for nb in NEIGHBOURS}
    res["ANY_NEIGHBOUR"] = (any_imp.mean(axis=0), any_loc.mean(axis=0))
    res["_H_now"] = {nb: base * D["level_cases"] * P["SPILL_DEST_SHARE"][nb]
                     * P["SPILL_PROXIMITY"].get(nb, 1.0) for nb in NEIGHBOURS}
    return res, base


def emit_spread(SP):
    header = ["forecast_date", "anchor_date", "days_from_anchor", "source_countries",
              "neighbour_country", "event", "horizon", "horizon_date", "probability"]
    rows = []
    rounded = {}
    for nb in NEIGHBOURS:
        imp, loc = SP[nb]
        imp = np.round(np.maximum.accumulate(imp), 3)
        loc = np.round(np.minimum(np.maximum.accumulate(loc), imp), 3)
        rounded[nb] = (imp, loc)
    # ANY_NEIGHBOUR: path-averaged value, then held inside the bounds implied by
    # the ROUNDED per-neighbour values (max_i p_i <= ANY <= min(1, sum_i p_i))
    any_imp, any_loc = SP["ANY_NEIGHBOUR"]
    any_r = []
    for idx, arr in ((0, any_imp), (1, any_loc)):
        a = np.round(np.maximum.accumulate(arr), 3)
        lo = np.max([rounded[nb][idx] for nb in NEIGHBOURS], axis=0)
        hi = np.minimum(1.0, np.sum([rounded[nb][idx] for nb in NEIGHBOURS], axis=0))
        a = np.clip(a, lo, hi)
        a = np.maximum.accumulate(a)
        any_r.append(a)
    any_r[1] = np.minimum(any_r[1], any_r[0])
    rounded["ANY_NEIGHBOUR"] = tuple(any_r)
    for nb in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        imp, loc = rounded[nb]
        for event, ser in (("imported_case", imp), ("local_transmission", loc)):
            for k in HORIZONS:
                rows.append([STAMP, ANCHOR_DATE.isoformat(), dfa(k), SOURCE_COUNTRIES, nb, event,
                             f"+{k}", HORIZON_DATES[k - 1].isoformat(), f"{ser[k - 1]:.3f}"])
    return write_csv("spread", header, rows), rows


# =============================================================================
# 7. UNDERREPORTING — one reporting-rate distribution per metric
# =============================================================================
def reporting_rate_draws(rng, signals, extra_sd):
    """Precision-weighted combination of (median, logit-sd) signals on the logit
    scale, widened by extra_sd (shared blind spots), returned as draws."""
    m = np.array([logit(s[1]) for s in signals])
    sd = np.array([s[2] for s in signals])
    w = 1.0 / sd ** 2
    mu = float((w * m).sum() / w.sum())
    post_sd = math.sqrt(1.0 / w.sum() + extra_sd ** 2)
    return expit(rng.normal(mu, post_sd, N_PATHS)), mu, post_sd


def emit_underreporting(rng):
    header = ["forecast_date", "anchor_date", "country", "metric", "quantity"] + QCOLS
    rows = []
    draws = {}
    for metric, sig in (("cases", P["UR_SIGNALS_CASES"]), ("deaths", P["UR_SIGNALS_DEATHS"])):
        rr, mu, sd = reporting_rate_draws(rng, sig, P["UR_EXTRA_SD"])
        rr = np.clip(rr, 1e-3, 1.0)
        draws[metric] = (rr, mu, sd)
        q_rr = quantiles(rr)
        # monotone transforms: quantiles flip
        q_ur = 1.0 - q_rr[::-1]
        q_uf = 1.0 / q_rr[::-1]
        for quantity, q, dp in (("reporting_rate", q_rr, 3), ("underreporting_rate", q_ur, 3),
                                ("underreporting_factor", q_uf, 2)):
            rows.append([STAMP, ANCHOR_DATE.isoformat(), COUNTRY, metric, quantity] + qstr(q, dp))
    return write_csv("underreporting", header, rows), rows, draws


# =============================================================================
# 8. LATE REPORTING — delay simulation of the current-week cohort
# =============================================================================
def simulate_late(rng, mean, mean_sd_log, shape, backlog_p, backlog_p_sd_log, backlog_mean,
                  n_cohort=400):
    """For each scenario (path): draw delay parameters, simulate a cohort of
    n_cohort eventually-reported events with occurrence uniformly over the 7
    days of the week, and compute the share reported by day 0 (week end), 7,
    14, 21, 28 after the week end."""
    n = N_PATHS
    mu = mean * np.exp(rng.normal(0, mean_sd_log, n))
    bp = np.clip(backlog_p * np.exp(rng.normal(0, backlog_p_sd_log, n)), 0, 0.5)
    # occurrence day within the week: 0..6 (day 6 = week-ending day), time from
    # occurrence to week end = 6 - day + U(0,1)
    frac_reported = np.empty((n, 5))
    for i in range(n):
        occ = rng.integers(0, 7, n_cohort) + rng.random(n_cohort)     # in [0,7)
        t_to_weekend = 7.0 - occ
        fast = rng.gamma(shape, mu[i] / shape, n_cohort)
        slow = rng.gamma(2.0, backlog_mean / 2.0, n_cohort)
        delay = np.where(rng.random(n_cohort) < bp[i], slow, fast)
        report_after_weekend = delay - t_to_weekend                  # days after week end
        for j, cut in enumerate((0, 7, 14, 21, 28)):
            frac_reported[i, j] = (report_after_weekend <= cut).mean()
    still = 1.0 - frac_reported                                    # [n,5]: k=0..4
    late = still[:, :4] - still[:, 1:]                             # incremental +1..+4
    return still, late


def emit_late(rng):
    header = ["forecast_date", "anchor_date", "current_week_ending", "country", "metric",
              "quantity", "horizon", "horizon_week_ending"] + QCOLS
    rows = []
    sims = {}
    for metric, kw in (("cases", dict(mean=P["LR_CASE_DELAY_MEAN"], mean_sd_log=P["LR_CASE_DELAY_MEAN_SD_LOG"],
                                      shape=P["LR_CASE_DELAY_SHAPE"], backlog_p=P["LR_CASE_BACKLOG_P"],
                                      backlog_p_sd_log=P["LR_CASE_BACKLOG_P_SD_LOG"],
                                      backlog_mean=P["LR_CASE_BACKLOG_MEAN"])),
                       ("deaths", dict(mean=P["LR_DEATH_DELAY_MEAN"], mean_sd_log=P["LR_DEATH_DELAY_MEAN_SD_LOG"],
                                       shape=P["LR_DEATH_DELAY_SHAPE"], backlog_p=P["LR_DEATH_BACKLOG_P"],
                                       backlog_p_sd_log=P["LR_DEATH_BACKLOG_P_SD_LOG"],
                                       backlog_mean=P["LR_DEATH_BACKLOG_MEAN"]))):
        still, late = simulate_late(rng, **kw)
        sims[metric] = (still, late)
        base = [STAMP, ANCHOR_DATE.isoformat(), CURRENT_WEEK_ENDING.isoformat(), COUNTRY, metric]
        rows.append(base + ["unreported_this_week", "0", CURRENT_WEEK_ENDING.isoformat()]
                    + qstr(quantiles(still[:, 0]), 3))
        for k in HORIZONS:
            rows.append(base + ["late_report_fraction", f"+{k}", HORIZON_DATES[k - 1].isoformat()]
                        + qstr(quantiles(late[:, k - 1]), 3))
        for k in HORIZONS:
            rows.append(base + ["still_unreported_fraction", f"+{k}", HORIZON_DATES[k - 1].isoformat()]
                        + qstr(quantiles(still[:, k]), 3))
    return write_csv("future_underreporting", header, rows), rows, sims


# =============================================================================
# 9. SELF-CHECK
# =============================================================================
def selfcheck(paths, D):
    ok = True
    def fail(msg):
        nonlocal ok
        ok = False
        print("FAIL:", msg)

    def read(p):
        with open(p) as fh:
            r = list(csv.reader(fh))
        return r[0], r[1:]

    # numbers
    h, rows = read(paths["numbers"])
    exp_h = ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "type",
             "horizon", "horizon_date"] + QCOLS
    if h != exp_h: fail("numbers header")
    if len(rows) != 16: fail("numbers rows")
    qi = {c: h.index(c) for c in QCOLS}
    tab = {}
    for r in rows:
        vals = [int(r[qi[c]]) for c in QCOLS]
        if any(b < a for a, b in zip(vals, vals[1:])): fail(f"numbers ordering {r[4:7]}")
        if any(v < 0 for v in vals): fail("negative count")
        tab[(r[4], r[5], r[6])] = vals
    for metric, anchor in (("cases", D["anchor_cases"]), ("deaths", D["anchor_deaths"])):
        prev = None
        for k in HORIZONS:
            cum = tab[(metric, "cumulative", f"+{k}")]
            if any(v < anchor for v in cum): fail("cumulative < anchor")
            if prev is not None and any(b < a for a, b in zip(prev, cum)): fail("cumulative non-monotone")
            prev = cum
        new1 = tab[(metric, "new", "+1")]
        cum1 = tab[(metric, "cumulative", "+1")]
        if any(a + anchor != b for a, b in zip(new1, cum1)): fail("+1 cumulative != anchor + new")

    # turning points
    h, rows = read(paths["turning_points"])
    if h != ["forecast_date", "anchor_date", "days_from_anchor", "country", "metric", "event",
             "horizon", "horizon_date", "probability"]: fail("tp header")
    if len(rows) != 40: fail("tp rows")
    tp = {(r[4], r[5], r[6]): float(r[8]) for r in rows}
    for metric in ("cases", "deaths"):
        for k in HORIZONS:
            g = lambda e: tp[(metric, e, f"+{k}")]
            if abs(g("continued_trend") + g("any_substantial_change") - 1) > 1e-9: fail("tp sum 1")
            if abs(g("plateau") + g("peak_decline") + g("reacceleration") - g("any_substantial_change")) > 1e-9:
                fail("tp components")
            if any(not (0 <= g(e) <= 1) for e in ("continued_trend", "any_substantial_change", "plateau",
                                                   "peak_decline", "reacceleration")): fail("tp range")

    # spread
    h, rows = read(paths["spread"])
    if h != ["forecast_date", "anchor_date", "days_from_anchor", "source_countries", "neighbour_country",
             "event", "horizon", "horizon_date", "probability"]: fail("spread header")
    if len(rows) != 80: fail("spread rows")
    sp = {(r[4], r[5], r[6]): float(r[8]) for r in rows}
    for nb in NEIGHBOURS + ["ANY_NEIGHBOUR"]:
        for ev in ("imported_case", "local_transmission"):
            ser = [sp[(nb, ev, f"+{k}")] for k in HORIZONS]
            if any(b < a for a, b in zip(ser, ser[1:])): fail(f"spread non-decreasing {nb} {ev}")
        for k in HORIZONS:
            if sp[(nb, "local_transmission", f"+{k}")] > sp[(nb, "imported_case", f"+{k}")] + 1e-9:
                fail(f"local > imported {nb}")
    for ev in ("imported_case", "local_transmission"):
        for k in HORIZONS:
            ps = [sp[(nb, ev, f"+{k}")] for nb in NEIGHBOURS]
            a = sp[("ANY_NEIGHBOUR", ev, f"+{k}")]
            if not (max(ps) - 1e-9 <= a <= min(1.0, sum(ps)) + 1e-9): fail(f"ANY bounds {ev} +{k}")

    # underreporting
    h, rows = read(paths["underreporting"])
    if h != ["forecast_date", "anchor_date", "country", "metric", "quantity"] + QCOLS: fail("ur header")
    if len(rows) != 6: fail("ur rows")
    ur = {(r[3], r[4]): [float(v) for v in r[5:]] for r in rows}
    for metric in ("cases", "deaths"):
        rr, u, f = ur[(metric, "reporting_rate")], ur[(metric, "underreporting_rate")], ur[(metric, "underreporting_factor")]
        for name, v in (("rr", rr), ("ur", u), ("uf", f)):
            if any(b < a for a, b in zip(v, v[1:])): fail(f"ur ordering {metric} {name}")
        if any(abs((1 - rr[::-1][i]) - u[i]) > 0.0015 for i in range(19)): fail(f"ur transform {metric}")
        if any(abs((1 / rr[::-1][i]) - f[i]) > 0.02 for i in range(19)): fail(f"uf transform {metric}")
        if not (0 < rr[0] and rr[-1] <= 1): fail("rr range")

    # late reporting
    h, rows = read(paths["future_underreporting"])
    if h != ["forecast_date", "anchor_date", "current_week_ending", "country", "metric", "quantity",
             "horizon", "horizon_week_ending"] + QCOLS: fail("late header")
    if len(rows) != 18: fail("late rows")
    lr = {(r[4], r[5], r[6]): [float(v) for v in r[8:]] for r in rows}
    for metric in ("cases", "deaths"):
        u0 = lr[(metric, "unreported_this_week", "0")]
        prev = u0
        for k in HORIZONS:
            s = lr[(metric, "still_unreported_fraction", f"+{k}")]
            if any(b > a + 1e-9 for a, b in zip(prev, s)): fail(f"still increasing {metric} +{k}")
            prev = s
            for v in s + lr[(metric, "late_report_fraction", f"+{k}")] + u0:
                if not (0 <= v <= 1): fail("late range")
        med = lambda q, k: lr[(metric, q, k)][9]
        gap = med("unreported_this_week", "0") - sum(med("late_report_fraction", f"+{k}") for k in HORIZONS) \
            - med("still_unreported_fraction", "+4")
        print(f"  late-reporting median identity gap ({metric}): {gap:+.3f} (holds exactly on scenarios)")

    # shared frame columns
    for p in paths.values():
        _, rows = read(p)
        if any(r[0] != STAMP or r[1] != ANCHOR_DATE.isoformat() for r in rows): fail(f"frame {p}")
    print("SELF-CHECK", "PASSED" if ok else "FAILED")
    return ok


# =============================================================================
# 10. CONFIGURE — derive data-driven inputs from DATA + PARAMS
# =============================================================================
def weekly_from_daily(end):
    start = end - dt.timedelta(days=7)
    return (DAILY[end][0] - DAILY[start][0], DAILY[end][1] - DAILY[start][1])


def dow_profile():
    """Mon..Sun share of the week's reported new cases / deaths over DOW_PROFILE_WEEKS."""
    cs = np.zeros(7); ds = np.zeros(7)
    for end in DOW_PROFILE_WEEKS:
        for i in range(7):
            day = end - dt.timedelta(days=6 - i)
            prev = day - dt.timedelta(days=1)
            cs[i] += DAILY[day][0] - DAILY[prev][0]
            ds[i] += DAILY[day][1] - DAILY[prev][1]
    return cs / cs.sum(), ds / ds.sum()


def impute_anchor():
    """Append the unpublished anchor Sunday to DAILY from the day-of-week profile."""
    sc, sd = dow_profile()
    sat = ANCHOR_DATE - dt.timedelta(days=1)
    mon_prev = ANCHOR_DATE - dt.timedelta(days=7)        # previous Sunday
    obs_c = DAILY[sat][0] - DAILY[mon_prev][0]           # Mon..Sat observed
    obs_d = DAILY[sat][1] - DAILY[mon_prev][1]
    sun_c = int(round(obs_c * sc[6] / (1 - sc[6]) * IMPUTE_SHADE))
    sun_d = int(round(obs_d * sd[6] / (1 - sd[6]) * IMPUTE_SHADE))
    DAILY[ANCHOR_DATE] = (DAILY[sat][0] + sun_c, DAILY[sat][1] + sun_d, "imputed")
    return dict(dow_cases=list(np.round(sc, 3)), dow_deaths=list(np.round(sd, 3)),
                obs_mon_sat=(obs_c, obs_d), sunday=(sun_c, sun_d))


def configure():
    D = {}
    if IMPUTE_ANCHOR and ANCHOR_DATE not in DAILY:
        D["imputation"] = impute_anchor()
        if ANCHOR_OVERRIDE is not None:
            D["imputation"]["replaced_by"] = ANCHOR_OVERRIDE
            DAILY[ANCHOR_DATE] = (ANCHOR_OVERRIDE[0], ANCHOR_OVERRIDE[1], ANCHOR_OVERRIDE[2])
    weeks = dict(WEEKLY_HIST)
    for end in WEEKS_FROM_DAILY:
        weeks[end] = weekly_from_daily(end)
    D["weekly"] = weeks
    ends = sorted(weeks)
    wc = np.array([weeks[e][0] for e in ends], float)
    wd = np.array([weeks[e][1] for e in ends], float)
    D["anchor_cases"], D["anchor_deaths"] = DAILY[ANCHOR_DATE][0], DAILY[ANCHOR_DATE][1]
    D["last_week_cases"] = wc[-1]

    # current level: weighted recent weeks (most recent first)
    w = np.array(P["LEVEL_WEIGHTS"])
    D["level_cases"] = float((w * wc[-1:-1 - len(w):-1]).sum() / w.sum())
    D["level_deaths"] = float((w * wd[-1:-1 - len(w):-1]).sum() / w.sum())
    # observed trend: OLS slope of log(weekly count) over the last TREND_WEEKS
    # weeks (per week), shrunk; the two-week end-point slope is printed too
    tw = P["TREND_WEEKS"]
    x = np.arange(tw) - (tw - 1) / 2.0
    slope_c = float((x * (np.log(wc[-tw:]) - np.log(wc[-tw:]).mean())).sum() / (x * x).sum())
    slope_d = float((x * (np.log(wd[-tw:]) - np.log(wd[-tw:]).mean())).sum() / (x * x).sum())
    D["obs_slope_cases"], D["obs_slope_deaths"] = slope_c, slope_d
    D["slope2_cases"] = 0.5 * math.log(wc[-1] / wc[-3])
    # slopes over alternative windows, printed for the reasoning file
    D["slopes_by_window"] = {}
    for tw2 in (3, 4, 5, 6, 7):
        x2 = np.arange(tw2) - (tw2 - 1) / 2.0
        D["slopes_by_window"][tw2] = round(float((x2 * (np.log(wc[-tw2:]) - np.log(wc[-tw2:]).mean())).sum()
                                                 / (x2 * x2).sum()), 4)
    D["log_step_sd"] = float(np.std(np.diff(np.log(wc[1:]))))   # weeks 31.. (wk30 -> wk31 excluded: wk30 is the
                                                                 # corrected WHO-batch week)
    # border-belt share of national incidence, wk42 -> wk43 (reasoning file)
    D["belt_share"] = {nb: (sum(v[0] for v in z.values()) / wc[-2], sum(v[1] for v in z.values()) / wc[-1])
                       for nb, z in BORDER_BELT_WEEKLY.items()}
    D["g0_mean"] = P["SHRINK_TREND"] * slope_c
    # trend used for the turning-point classifier: the expected weekly
    # log-growth of the central path (mean of g over horizons)
    # (computed after simulation from the paths; placeholder here)
    D["trend_g_cases"] = None
    D["trend_g_deaths"] = None

    # death-to-case ratio: recent 4-week mean of deaths / (mixed cases)
    mix = (1 - P["DCR_LAG_WEIGHT"]) * wc[-4:] + P["DCR_LAG_WEIGHT"] * wc[-5:-1]
    P["DCR_MEAN"] = float(wd[-4:].sum() / mix.sum())
    D["dcr_recent"] = list(np.round(wd[-4:] / mix, 3))

    # partial +1 week
    if OBSERVED_IN_WINDOW:
        nobs = len(OBSERVED_IN_WINDOW)
        D["obs_in_window_cases"] = float(sum(r[1] for r in OBSERVED_IN_WINDOW))
        D["obs_in_window_deaths"] = float(sum(r[2] for r in OBSERVED_IN_WINDOW))
        sc, sd = dow_profile()
        D["remaining_share_cases"] = float(sum(sc[nobs:]))
        D["remaining_share_deaths"] = float(sum(sd[nobs:]))
    else:
        D["obs_in_window_cases"] = D["obs_in_window_deaths"] = None
        D["remaining_share_cases"] = D["remaining_share_deaths"] = 1.0

    # border-relevance shares from the last two weeks' provincial incidence
    prov_recent = {p: v[-2] + v[-1] for p, v in PROVINCE_WEEKLY_CASES.items()}
    tot = sum(prov_recent.values())
    D["province_share"] = {p: v / tot for p, v in prov_recent.items()}
    D["border_share"] = {nb: sum(wt * D["province_share"][p] for p, wt in fr.items())
                         for nb, fr in BORDER_PROVINCES.items()}
    D["same_week_w"] = 0.35   # share of a within-week importation that can yield a
                              # confirmed onward case before the same week ends
    return D


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    rng = np.random.default_rng(SEED)
    D = configure()
    print(f"anchor {ANCHOR_DATE}: {D['anchor_cases']} / {D['anchor_deaths']}  imputation: {D.get('imputation')}")
    print("weekly:", {k.isoformat(): v for k, v in D['weekly'].items()})
    print(f"level cases {D['level_cases']:.1f}, deaths {D['level_deaths']:.1f}; "
          f"OLS slope ({P['TREND_WEEKS']} wk) {D['obs_slope_cases']:+.3f}/{D['obs_slope_deaths']:+.3f} (2-wk end-point {D['slope2_cases']:+.3f}); g0_mean {D['g0_mean']:+.3f}; "
          f"DCR_MEAN {P['DCR_MEAN']:.3f} (recent {D['dcr_recent']})")
    print("border shares:", {k: round(v, 3) for k, v in D["border_share"].items()})
    print("OLS slopes by window:", D["slopes_by_window"], " log-step sd:", round(D["log_step_sd"], 3))
    print("border-belt share of national incidence wk42 -> wk43:",
          {k: (round(a, 4), round(b, 4)) for k, (a, b) in D["belt_share"].items()})

    S = simulate_numbers(rng, D)
    # trend for the classifier = median weekly log-growth of the simulated paths
    D["trend_g_cases"] = float(np.median(S["g"]))
    D["trend_g_deaths"] = float(np.median(S["g"]))
    print(f"median path growth g = {D['trend_g_cases']:+.3f}/week; regime = {P['TP_CURRENT_REGIME']}")
    for k in range(4):
        print(f"  +{k+1} new cases q05/50/95:", np.round(np.quantile(S['new_c'][:, k], [.05, .5, .95])),
              " deaths:", np.round(np.quantile(S['new_d'][:, k], [.05, .5, .95])))

    paths = {}
    paths["numbers"], _ = emit_numbers(S, D)
    paths["turning_points"], _, tp = emit_turning_points(S, D)
    SP, base = simulate_spread(rng, S, D)
    print(f"spillover base hazard per DRC case: {base:.2e}")
    paths["spread"], _ = emit_spread(SP)
    paths["underreporting"], _, ur = emit_underreporting(rng)
    paths["future_underreporting"], _, lr = emit_late(rng)

    # reconciliation printout: implied share of cohort's true cases reported by +k
    for metric in ("cases", "deaths"):
        rr_med = float(np.median(ur[metric][0]))
        still_med = np.median(lr[metric][0], axis=0)
        print(f"{metric}: reporting_rate median {rr_med:.3f}; implied true-cohort share reported by +k:",
              [round(rr_med * (1 - still_med[k]), 3) for k in range(1, 5)])
    if a.check:
        ok = selfcheck(paths, D)
        sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
