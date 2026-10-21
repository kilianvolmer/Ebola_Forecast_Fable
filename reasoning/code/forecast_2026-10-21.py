#!/usr/bin/env python3
"""
BDBV (Bundibugyo virus disease) 2026 DRC outbreak — forecast run 2026-10-21.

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
                     week-42 onset / death cohort

Every judgment call is a named parameter in the PARAMS block below, with the
evidence it rests on in the adjacent comment and in
reasoning/2026-10-21_all-forecast-full.md.  No forecast value is typed in:
everything is produced by the code from DATA + PARAMS.

Run:  python3 reasoning/code/forecast_2026-10-21.py        (writes the five CSVs)
      python3 reasoning/code/forecast_2026-10-21.py --check (also runs self-checks)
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
FORECAST_DATE = dt.date(2026, 10, 21)         # Wednesday, ISO week 43
ANCHOR_DATE = dt.date(2026, 10, 18)           # Sunday, end of epi week 42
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
SEED = 20261021
N_PATHS = 40000

# =============================================================================
# 1. DATA  (all reported confirmed counts; sources in the reasoning file)
# =============================================================================
# Daily cumulative confirmed cases / deaths, INSP SitReps (report-date basis),
# keyed on the PDF's own "Date de rapportage".  Sources: INSP SitReps
# N-0109..N-0136 (URLs in the reasoning file); 7 Sep-26 Sep values are also
# carried identically by the epiforecasts BVDOutbreakSize observations file
# (data cut 26 Sep, published 29 Sep) and 20 Sep by WHO AFRO SitRep 19
# (7,733 / 3,732), 23 Sep by WHO DON 618 (7,890 / 3,799).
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
    ("2026-09-27", 8116, 3924, "N-0136"),   # previous anchor (uploaded 2026-09-29T11:58Z)
    ("2026-09-28", 8171, 3954, "N-0137"),   # uploaded 2026-10-01T04:42Z
    ("2026-09-29", 8224, 3982, "N-0138"),   # uploaded 2026-10-01T04:43Z
    ("2026-09-30", 8300, 4018, "N-0139"),   # uploaded 2026-10-02T22:30Z
    ("2026-10-01", 8376, 4042, "N-0140"),   # uploaded 2026-10-02T22:32Z
    ("2026-10-02", 8442, 4080, "N-0141"),   # uploaded 2026-10-04T09:20Z
    ("2026-10-03", 8544, 4114, "N-0142*"),  # N-0142 PDF not on insp.cd (404); value = N-0143 cumulative
                                            # minus N-0143's stated 24h count (59 / 34), and equal to the
                                            # INSP 3 Oct figures relayed by RT en francais (5 Oct) / CIDRAP (6 Oct)
    ("2026-10-04", 8603, 4148, "N-0143"),   # previous anchor (uploaded 2026-10-06T09:23Z)
    ("2026-10-05", 8665, 4178, "N-0144"),   # uploaded 2026-10-07T11:19Z (file "-2")
    ("2026-10-06", 8728, 4205, "N-0145"),   # uploaded 2026-10-08T02:31Z
    ("2026-10-07", 8787, 4242, "N-0146"),   # uploaded 2026-10-09T16:33Z (re-uploaded "-1" 11 Oct, identical)
    ("2026-10-08", 8845, 4275, "N-0147"),   # uploaded 2026-10-11T14:29Z
    ("2026-10-09", 8914, 4315, "N-0148"),   # uploaded 2026-10-11T14:31Z
    ("2026-10-10", 8978, 4336, "N-0149"),   # uploaded 2026-10-11T22:55Z
    ("2026-10-11", 9066, 4381, "N-0150"),   # uploaded 2026-10-14T08:13Z; previous anchor (the MoH figure of
                                            # 13 Oct, confirmed by the SitRep: 88 / 45).  The headline box and
                                            # Tableau 1 print 9,065, the narrative and Tableau 2 9,066
    ("2026-10-12", 9144, 4410, "N-0151"),   # uploaded 2026-10-14T08:16Z; 9,065 + 79 = 9,144, i.e. the series
                                            # silently loses one case here (DATA_NOTE_MINUS_ONE)
    ("2026-10-13", 9212, 4441, "N-0152"),   # uploaded 2026-10-15T16:38Z
    ("2026-10-14", 9277, 4478, "N-0153"),   # uploaded 2026-10-16T06:50Z
    ("2026-10-15", 9348, 4510, "N-0154"),   # uploaded 2026-10-17T10:53Z
    ("2026-10-16", 9415, 4536, "N-0155"),   # uploaded 2026-10-18T08:21Z; Nord-Ubangi (Wapinda) = 8th province
    ("2026-10-17", 9455, 4561, "N-0156"),   # uploaded 2026-10-19T08:58Z; 40 cases, lowest day since 21 Sep
    ("2026-10-18", 9552, 4602, "N-0157"),   # uploaded 2026-10-19T20:11Z; ANCHOR (observed, no imputation);
                                            # 97 cases (NK 48: Beni 18, Vuhovi 15), newest asset on insp.cd
                                            # at the cutoff (N-0158 not uploaded at 2026-10-21 00:10 UTC)
]
DAILY = {dt.date.fromisoformat(d): (c, m, s) for d, c, m, s in DAILY_ROWS}

# Weekly-new confirmed (Sunday-ending weeks).  Weeks to 13 Sep are the
# de-contaminated series carried by the previous runs' corrections register
# (raw values differ where WHO reconciliation batches or silent retrospective
# additions were stripped: wk30 raw 839/470, wk32 deaths raw 304, wk33 deaths
# raw 367).  Weeks 38-39 are computed from DAILY.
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
    dt.date(2026, 10, 11): (463, 233),     # N-0150 confirmed the Sunday 11 Oct = 88 / 45
}

# Observed days INSIDE the +1 window (Mon 19 / Tue 20 Oct): none — N-0158 and
# N-0159 do not exist on insp.cd at the forecast date.  (date, cases, deaths)
OBSERVED_IN_WINDOW = []

# Anchor imputation machinery (kept for runs whose anchor Sunday is unpublished).
# This run's anchor Sunday (18 Oct, N-0157) IS published, so IMPUTE_ANCHOR is
# False and ANCHOR_OVERRIDE is None; the day-of-week profile is still used for
# the partial-week share if OBSERVED_IN_WINDOW is non-empty.
IMPUTE_ANCHOR = False
IMPUTE_SHADE = 1.0
ANCHOR_OVERRIDE = None
# The cumulative series lost one case between N-0150 (9,066 in Tableau 2 / text,
# 9,065 in the headline box) and N-0151 (9,144 = 9,065 + 79).  Week 42 is taken
# on the CUMULATIVE basis (9,552 - 9,066 = 486; the stated 24-hour counts sum to
# 487) because the forecasts are scored against the cumulative series.
DATA_NOTE_MINUS_ONE = ("N-0150 box 9,065 vs Tableau 2 9,066; N-0151 carries 9,065 forward", -1)
DOW_PROFILE_WEEKS = [dt.date(2026, 9, 13), dt.date(2026, 9, 20), dt.date(2026, 9, 27),
                     dt.date(2026, 10, 4), dt.date(2026, 10, 11), dt.date(2026, 10, 18)]

# Provincial cumulative confirmed cases / deaths at 18 Oct (INSP N-0157 Tableau 1)
# and provincial weekly-new cases for the Sunday-ending weeks 39..42 (INSP daily
# provincial tables, Tableau 1/2 of N-0129..N-0157; week 42 = 12-18 Oct, all
# seven days observed).  Used for the border-relevance shares in Spillover.
PROVINCE_CUM_18OCT = {              # INSP N-0157 Tableau 1 (cases, deaths)
    "Ituri": (6960, 3217), "Nord-Kivu": (2084, 1176), "Haut-Uele": (415, 177),
    "Tshopo": (73, 25), "Bas-Uele": (13, 4), "Sud-Kivu": (3, 1), "Sud-Ubangi": (2, 1),
    "Nord-Ubangi": (2, 1),          # ZS Wapinda, first cases 16 Oct (N-0155)
}
PROVINCE_WEEKLY_CASES = {           # wk39, wk40, wk41, wk42 (Sunday-ending); wk42 daily:
    "Ituri": [235, 268, 245, 266],      # 40, 41, 31, 41, 44, 27, 42
    "Nord-Kivu": [116, 188, 182, 173],  # 27, 25, 28, 22, 14, 9, 48
    "Haut-Uele": [24, 24, 24, 32],      # 8, 2, 5, 1, 7, 2, 7
    "Tshopo": [4, 7, 9, 14],            # 4, 0, 1, 7, 0, 2, 0
    "Bas-Uele": [3, 0, 3, 0],
    "Sud-Kivu": [0, 0, 0, 0], "Sud-Ubangi": [1, 0, 0, 0],
    "Nord-Ubangi": [0, 0, 0, 2],        # 16 Oct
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
    # weeks (most recent first).  Week 42 (486 on the cumulative basis; 487 by
    # the stated 24-hour counts, all seven days observed in INSP N-0151..N-0157)
    # and week 41 (463, now fully published).  Week 42 closes with a 40 / 97
    # Saturday-Sunday pair (positivity 9.7 % then 19.4 %; Vuhovi 15 in one day
    # after zero all week; 30 of the Sunday's 97 were community deaths), so the
    # week's count is read through a blend rather than taken alone: 0.7/0.3 ->
    # 479 cases, 225 deaths.  The last three weeks' mean is 479 as well.
    LEVEL_WEIGHTS=(0.7, 0.3),
    # Prior on the current weekly log-growth rate g0: centred on a shrunk
    # estimate of the recent trend with sd G0_SD.  The trend is the ordinary
    # least-squares slope of log(weekly cases) over the last TREND_WEEKS weeks.
    # TREND_WEEKS is 5 this run, i.e. the whole plateau since the series left
    # the 570-590 level (475, 383, 487, 463, 486 -> +0.024/week).  A four-week
    # window (+0.066/week) would start on the strike-depressed week 39 and read
    # its recovery as growth; the three-week slope (487, 463, 486) is -0.001 and
    # the two-week end-point slope is -0.001.  The rule is: the window is the
    # current regime, never shorter than the regime's lowest point plus its
    # rebound.  SHRINK_TREND 0.5: the no-change null has beaten six of twelve
    # directional calls in this series.  G0_SD 0.13: the sd of the weekly log
    # step over weeks 31-42 is 0.14.
    TREND_WEEKS=5,
    SHRINK_TREND=0.5,
    G0_SD=0.13,
    # Weekly innovation sd of the growth rate (random walk) and mean reversion
    # of g toward G_LONGRUN with coefficient PHI per week.  G_LONGRUN stays 0:
    # the published model (dev build 16 Oct, data cut still 10 Oct) has Rt
    # 1.05-1.20 (30 %), 0.83-1.52 (90 %), growth -0.013 to +0.035 per day (90 %),
    # Ituri R 0.93-1.07 (P>1 48 %), Nord-Kivu 1.12-1.34 (80 %), Haut-Uele
    # 0.84-1.04 (41 %); WHO AFRO SitRep 22 reads "no sustained downward
    # trajectory ... repeated declines and rebounds"; the 21-day comparison is
    # -18 %; WHO's Regional Director (18 Oct): "pockets ... going down, but
    # geographically it's spreading out".  Neither direction earns the long run.
    G_INNOV_SD=0.10,
    PHI=0.70,
    G_LONGRUN=0.0,
    # Negative-binomial overdispersion of weekly counts around the path mean
    # (size parameter).  Daily counts ranged 40-97 in week 42 and 58-88 in
    # week 41; the weekly log steps of the last four weeks are -0.21, +0.24,
    # -0.05, +0.05 (CV ~0.11 at 480/week with size 80).
    NB_SIZE_CASES=80.0,
    NB_SIZE_DEATHS=60.0,
    # Reporting-shock mixture: each week, with prob P_SHOCK the reported count
    # is multiplied by a lognormal factor with sd SHOCK_SD (backlog dumps or
    # data-validation suppressions: 22 Jul WHO batch, 22 Aug incomplete day,
    # 26 Sep Mandima dump, 3 Oct unpublished day (102), the 40 / 97 Saturday-
    # Sunday of 17-18 Oct, the -1 silent loss between N-0150 and N-0151; ECDC:
    # data "under continuous review and harmonisation").  Raised 0.12 -> 0.15
    # this run because the +1/+2 windows carry named one-off events on both
    # sides: the Nord-Kivu "Journee Stop Ebola" of 19 Oct and the one-week
    # Nord-Kivu entry ban from Ituri (19 Oct), 72 of 97 implementing partners
    # barred pending accreditation (15 Oct), the Bunia provider strike (14 Oct),
    # the Rwampara 48-hour ultimatum (20 Oct) and the Nord-Kivu unions' strike
    # notice (expires ~29 Oct) on the suppressing side; the Biakato laboratory
    # (operational 15 Oct, Mandima samples no longer travel >100 km) and the
    # MSF Elikya CTE closure (31 Oct, patients redistributed) on the other.
    P_SHOCK=0.15,
    SHOCK_SD=0.22,
    # ---- Deaths: reported deaths = lagged cases x death-to-case ratio --------
    # Ratio of reported new deaths to reported new cases (same week + previous
    # week mix); centred on the recent mean with logit-normal uncertainty.
    DCR_LAG_WEIGHT=0.35,         # weight on previous week's cases
    DCR_MEAN=None,               # filled from data (recent 4-week mean)
    DCR_SD_LOGIT=0.12,           # between-week sd of the ratio (logit scale); weekly
                                 # ratios ran 0.46-0.50, daily deaths/cases 0.27-0.63
    DCR_DRIFT_PER_WEEK=0.0,      # no drift: Nord-Kivu (CFR 56 %) holding ~36 % of
                                 # new cases pushes the ratio up, the community-
                                 # death share easing (67 % -> 61 % of week 42's
                                 # deaths) pushes it down; the published model's
                                 # delay-corrected confirmed CFR is 46.5 %
    # ---- Turning points -------------------------------------------------------
    # Regime classification thresholds on log(new_+k / current level).
    TP_PLATEAU_BAND=0.15,        # |log ratio| <= band  -> "near-zero net change".
                                 # Tied to the reported series' own one-step noise:
                                 # the sd of the weekly log step over weeks 31-42
                                 # is 0.14, so a net change inside +-15 % is not
                                 # distinguishable from noise
    TP_EXCURSION_BAND=0.30,      # plateau regime only: an intermediate week counts as
                                 # an up-then-down / down-then-up excursion (-> the
                                 # 'plateau' event rather than continued_trend) only
                                 # if it left +-30 % of the current level, i.e. two
                                 # noise sds (week 40's own step was +0.24)
    TP_CURRENT_REGIME="plateau", # 475 -> 383 -> 487 -> 463 -> 486: net change over
                                 # three weeks -0.2 %, over two weeks +5 %; the
                                 # last three weeks sit within 487 +- 12; the
                                 # series has sat in 383-640 for twelve weeks;
                                 # Rt straddles 1 in the published model
                                 # (0.83-1.52, 90 %)
    TP_TREND_TOL=0.35,           # (used only in the 'decline'/'growth' branches)
    # ---- Spillover ------------------------------------------------------------
    # Weekly importation hazard for neighbour i on a path:
    #   h_i(k) = BASE_HAZARD_PER_CASE * DEST_SHARE_i * (national weekly cases
    #            on the path)
    # BASE_HAZARD_PER_CASE: posterior mean of export events per DRC case, Gamma
    # prior from Kivu 2018-20 (2 export events / 3,470 cases) updated with the
    # export events observed in this outbreak since Uganda's last import
    # (16 Jul): 2.6 weighted events over ~7,250 cases --
    #   (1) the Kenyan resident of DRC, Beni -> Kampala (2 Oct) -> Nairobi
    #       (3 Oct), confirmed in Kenya 6 Oct, now the index of a nine-case
    #       Kenyan cluster (weight 1.0);
    #   (2) the Nigerian traveller confirmed in Abuja on 20 Oct (onset 7 Oct),
    #       who per Uganda's MoH "travelled to eastern DRC for business" and
    #       transited Uganda asymptomatic in early October; Nigeria's minister
    #       "presume[s] it is likely that it was picked up in Uganda" and WHO AFRO
    #       says the source "is under investigation" (weight 0.9: a DRC
    #       acquisition is the reading of every agency that places her in DRC,
    #       but it is not established);
    #   (3) the confirmed Mutwanga (Kasindi) patient who crossed into Uganda and
    #       died there (Mutwanga chief medical officer, 12 Oct), still neither
    #       confirmed nor denied by any Ugandan source at the cutoff (weight 0.7).
    SPILL_PRIOR_EVENTS=2.0,
    SPILL_PRIOR_CASES=3470.0,
    SPILL_OBS_EVENTS=2.6,        # Kenya 1.0 + Nigeria 0.9 + Kasindi -> Uganda 0.7
    SPILL_OBS_CASES=7250.0,      # DRC confirmed cases 17 Jul - 18 Oct (~2,300 -> 9,552)
    # Destination share of an export event: P(the exported case is confirmed
    # in country i | an export event occurs).  Shares sum to 1 over the nine
    # neighbours plus "other" (Kenya, Nigeria, overseas medevacs...), so that
    # the base rate is the rate of export events to ANY destination, as it is
    # measured (Kivu 2018-20: both events in Uganda; this outbreak: Kenya,
    # Nigeria, and the unconfirmed Kasindi death in Uganda).  Both realised
    # October exports were air exports CONFIRMED outside the neighbour set
    # after transiting Uganda, so "other" rises 0.06 -> 0.15 and Uganda's
    # share falls 0.58 -> 0.50 (a Dirichlet-style update: of 3.6 weighted
    # events ever observed, 2.7 were confirmed in Uganda, 1.9 elsewhere, and
    # the 2026 events weigh more for the current travel pattern).  Uganda still
    # carries the majority: Mutwanga HZ is at 31 confirmed (9 in Kasindi town,
    # 20 Oct; INSP table 24), no CTE in Kasindi until the Bulongo CTE opens
    # (~29 Oct), two Ugandan drivers back from DRC isolated at Bwera (15 Oct),
    # Kasindi/Mpondwe cargo-only since late May with no reopening, and every
    # 2026 export passed through Uganda.  South Sudan: Dungu (1 case, silent
    # since), Wamba/Isiro rising, simulation exercise 19-23 Oct, no alert.
    # CAR rises 0.055 -> 0.07: Nord-Ubangi (Wapinda, 2 cases, 16 Oct) is the
    # eighth province and fronts CAR directly, plus Dakwa (Bas-Uele).  Rwanda
    # 0.07 -> 0.065: Kayna/Alimbongo silent all week, Goma no case, new
    # unofficial Goma-Gisenyi restrictions since 10 Oct.  RoC / Burundi /
    # Tanzania / Zambia / Angola trimmed pro rata (no DRC-side exposure change;
    # Tanzania's advisory 18 widened screening to all arrivals, 17 Oct).
    SPILL_DEST_SHARE={
        "Uganda": 0.50, "South Sudan": 0.09, "Central African Republic": 0.07,
        "Rwanda": 0.065, "Republic of the Congo": 0.04, "Burundi": 0.035,
        "Tanzania": 0.025, "Zambia": 0.0125, "Angola": 0.0125,
        "other": 0.15,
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
    # (a) KAMPALA transit of the Kenya-confirmed index on 2-3 Oct (< 24 h):
    #     Uganda announced no contact or case by 20 Oct; 5 of the index's 128
    #     contacts are outside Kenya (ECDC CDTR wk42); the 21-day window from
    #     the transit closes 23-24 Oct.  Residual 0.015, almost all in +1.
    # (b) NIGERIA transit: the Abuja case transited Uganda asymptomatic in
    #     early October (onset 7 Oct); an asymptomatic transit transmits
    #     nothing, so the exposure is the alternative reading that she was
    #     infected IN Uganda (Nigeria's minister: "likely ... picked up in
    #     Uganda"), which would mean an undetected Ugandan chain; P(infected in
    #     Uganda) ~0.10 x P(that chain yields a Uganda-confirmed case by +4)
    #     ~0.35 = 0.035, spread over +1..+3 (Uganda is "awaiting her itinerary").
    # (c) KASINDI escapee: a confirmed Mutwanga case who crossed into Uganda,
    #     died and was buried there (reported 12 Oct).  One more week has
    #     passed with no Ugandan confirmation and the Kasindi mayor (20 Oct)
    #     says only that Uganda "took measures at the borders"; the import
    #     component (Uganda publishing the case) falls 0.10 -> 0.05 and the
    #     local component (secondary cases from an unsafe burial ~10 Oct;
    #     incubation mean 6.3 d, sd 3.5 d, plus 3-5 d to confirmation) falls
    #     0.10 -> 0.06, mostly in +1..+2.
    UG_EXPOSURES=[
        # chain-type exposures carry their probability in the LOCAL slot only:
        # a Uganda-confirmed secondary case enters imported_case through the
        # local term below, so an import-slot entry would double count it
        ("Kampala transit (Kenya index)", 0.0, (1.0, 1.0, 1.0, 1.0), 0.015, (0.80, 1.00, 1.00, 1.00)),
        ("Nigeria case transit / possible Ugandan acquisition", 0.0, (1.0, 1.0, 1.0, 1.0), 0.035, (0.35, 0.70, 0.90, 1.00)),
        ("Kasindi escapee import", 0.05, (0.55, 0.85, 1.00, 1.00), 0.0, (1.0, 1.0, 1.0, 1.0)),
        ("Kasindi escapee local", 0.06, (0.50, 0.85, 1.00, 1.00), 0.06, (0.50, 0.85, 1.00, 1.00)),
    ],
    # ---- Underreporting -------------------------------------------------------
    # Signals are (median reporting rate, logit sd) pairs, combined by
    # precision weighting on the logit scale, then widened by UR_EXTRA_SD to
    # reflect shared blind spots.
    UR_SIGNALS_CASES=[
        # epiforecasts joint model, confirmed-pipeline ascertainment p_drc
        # 30 % 0.51-0.62, 60 % 0.45-0.69, 90 % 0.37-0.82 (dev build 16 Oct,
        # data cut unchanged at 10 Oct); cumulative infections 18,406-21,567
        # (30 %) vs 8,978 confirmed at the cut
        ("epiforecasts p_drc", 0.56, 0.50),
        # epiforecasts onset-triangle "modelled onset ascertainment (median)"
        # 30 % 0.340-0.402, 90 % 0.251-0.527 (same build)
        ("epiforecasts onset-triangle ascertainment", 0.37, 0.55),
        # MoH officials, 13 Oct (AP): confirmed cases "only about a third of
        # all cases"; Africa CDC 8 Oct: "so many other people who are becoming
        # sick, who are not tested, treated, or listed"; no newer statement
        ("MoH 'confirmed = one third of all cases'", 0.35, 0.60),
        # Chain visibility: Africa CDC 6 Oct ">70 % of new cases found in the
        # community among people not previously listed as contacts" (repeated
        # 11 Oct); national contact follow-up fell to 76.9 % on 18 Oct (Ituri
        # 69.9 %, Bunia 26.0 % = 936 of 3,599; 1,727 Nord-Kivu contacts "never
        # seen", 1,495 of them in Beni; Manguredjipa 0 of 215); 135 of week
        # 42's 487 cases (28 %) were confirmed post mortem.  0.40 -> 0.38.
        ("chain visibility (known-contact share)", 0.38, 0.60),
        # Alert cascade: 72 % of validated alerts tested (MMWR 75(35)) x share of
        # true cases that generate an alert at all (~0.75); 6-26 validated
        # suspects a day not investigated in Ituri this week; Biakato laboratory
        # operational from 15 Oct (Mandima samples no longer travel >100 km)
        # offsets Bafwasende (investigations of cases 65-70 blocked by threats)
        ("alert cascade", 0.55, 0.50),
        # CFR coherence: observed confirmed CFR 48.3 %, delay-corrected 46.5 %
        # (epiforecasts), structural CFR 0.47-0.52 (30 %) in the model vs the
        # HCW cohort 28 % and historical BDBV 30-50 %; given death reporting
        # ~0.8, a true CFR of 35-45 % implies rr_c ~0.6-0.75
        ("CFR coherence", 0.62, 0.50),
    ],
    UR_SIGNALS_DEATHS=[
        # epiforecasts death_ascertainment 30 % 0.879-0.914, 90 % 0.801-0.953
        ("epiforecasts death_ascertainment", 0.895, 0.45),
        # Community-death channel: 61-71 % of confirmed deaths are community
        # deaths (DON 619: 264 of 372 since 25 Sep; INSP week 42: 135 of 221);
        # Ituri: 16-24 % of bodies at alerted deaths not swabbed (16 of 67 on
        # 18 Oct, 21 of 90 on 15 Oct), 21-31 EDS failures/day, EDS completion
        # 58-83 %; Nord-Kivu: 40-47 EDS carried over daily for lack of family
        # consent, 55-63 % of alerted deaths in non-dedicated facilities; the
        # Nord-Kivu governor's provincial ledger (1,252 deaths at 17 Oct) runs
        # 6 % above the INSP table (1,176 at 18 Oct); an unswabbed or
        # un-alerted community death is never counted (DRC reports zero
        # probable deaths)
        ("community-death capture", 0.70, 0.50),
        # CFR coherence: rr_d = rr_c x observed CFR / true CFR with rr_c ~0.5
        # and true CFR 35-45 %
        ("CFR coherence", 0.68, 0.60),
    ],
    UR_EXTRA_SD=0.35,            # shared blind spots of all surveillance-derived signals
    # ---- Late reporting -------------------------------------------------------
    # Onset -> confirmed-report delay for eventually-reported cases: gamma with
    # uncertain mean (lognormal) and shape; plus a slow "backlog" component.
    # Mean 7.3 d (shape 2.2), mixed with the 8 % backlog component below, gives
    # an overall share of eventual reports arriving within 7 days of onset of
    # ~0.53, matching the published model's 0.526-0.542 (30 % CrI; 16 Oct
    # build on the unchanged 10 Oct data cut).  Unchanged this run: the Biakato
    # laboratory (15 Oct) shortens Mandima's path, but Bafwasende (6 confirmed
    # lost to follow-up, investigations blocked), Nord-Ubangi (new province,
    # Gbadolite PCR only just installed), Nord-Kivu's 71 % data completeness
    # on 18 Oct and the 40 / 97 Saturday-Sunday pair keep the backlog share
    # at 0.08.
    LR_CASE_DELAY_MEAN=7.3, LR_CASE_DELAY_MEAN_SD_LOG=0.15, LR_CASE_DELAY_SHAPE=2.2,
    LR_CASE_BACKLOG_P=0.08, LR_CASE_BACKLOG_P_SD_LOG=0.5, LR_CASE_BACKLOG_MEAN=21.0,
    # Death -> confirmed-death report delay: in-care deaths next day, community
    # deaths by post-mortem swab in 1-4 d; the visible queue persists (Ituri
    # 21-31 EDS failures/day, Nord-Kivu 40-47 carried-over EDS every day of
    # week 42)
    LR_DEATH_DELAY_MEAN=3.3, LR_DEATH_DELAY_MEAN_SD_LOG=0.20, LR_DEATH_DELAY_SHAPE=1.6,
    LR_DEATH_BACKLOG_P=0.07, LR_DEATH_BACKLOG_P_SD_LOG=0.5, LR_DEATH_BACKLOG_MEAN=18.0,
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
      H_i,now = BASE_PER_CASE * LEVEL_CASES_NOW * DEST_SHARE_i
                (the current weekly hazard of a confirmed importation in i;
                 BASE_PER_CASE is the rate of export events to any destination
                 and DEST_SHARE_i the share confirmed in country i)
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
        H_now = base * D["level_cases"] * P["SPILL_DEST_SHARE"][nb]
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
    res["_H_now"] = {nb: base * D["level_cases"] * P["SPILL_DEST_SHARE"][nb] for nb in NEIGHBOURS}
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
    for end in (dt.date(2026, 10, 18),):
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
