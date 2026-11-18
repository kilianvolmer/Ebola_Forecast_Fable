#!/usr/bin/env python3
"""
BDBV (Bundibugyo virus disease) 2026 DRC outbreak — forecast run 2026-11-18.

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
                     week-46 onset / death cohort

Every judgment call is a named parameter in the PARAMS block below, with the
evidence it rests on in the adjacent comment and in
reasoning/2026-11-18_all-forecast-full.md.  No forecast value is typed in:
everything is produced by the code from DATA + PARAMS.

Run:  python3 reasoning/code/forecast_2026-11-18.py        (writes the five CSVs)
      python3 reasoning/code/forecast_2026-11-18.py --check (also runs self-checks)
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
FORECAST_DATE = dt.date(2026, 11, 18)         # Wednesday, ISO week 47
ANCHOR_DATE = dt.date(2026, 11, 15)           # Sunday, end of epi week 46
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
SEED = 20261118
N_PATHS = 40000

# =============================================================================
# 1. DATA  (all reported confirmed counts; sources in the reasoning file)
# =============================================================================
# Daily cumulative confirmed cases / deaths, INSP SitReps (report-date basis),
# keyed on the PDF's own "Date de rapportage".  Sources: INSP SitReps
# N-0108..N-0179 (URLs in the reasoning file).  Cross-checks for 2-9 Nov are
# listed in the reasoning file (ECDC updates of 5, 6, 9 and 10 Nov; WHO DON
# 625 of 6 Nov; US CDC 10 Nov; INRB-UMIE BDBV2026-Data).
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
    ("2026-09-27", 8116, 3924, "N-0136"),   # anchor of run 09-30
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
    ("2026-10-18", 9552, 4602, "N-0157"),   # anchor of run 10-21
    ("2026-10-19", 9637, 4646, "N-0158"),
    ("2026-10-20", 9704, 4687, "N-0159"),
    ("2026-10-21", 9765, 4727, "N-0160"),   # stated 71 / 41 but the cumulative rises 61 / 40 (-10 / -1 Beni revision)
    ("2026-10-22", 9816, 4757, "N-0161"),
    ("2026-10-23", 9876, 4803, "N-0162"),
    ("2026-10-24", 9964, 4841, "N-0163"),
    ("2026-10-25", 10060, 4887, "N-0164"),  # anchor of run 10-28
    ("2026-10-26", 10141, 4928, "N-0165"),
    ("2026-10-27", 10193, 4960, "N-0166"),
    ("2026-10-28", 10274, 4992, "N-0167"),  # stated 78 but the cumulative rises 81 (+3 silent Yakoma entry)
    ("2026-10-29", 10351, 5026, "N-0168"),
    ("2026-10-30", 10414, 5058, "N-0169"),  # PDF prints 5,372 deaths (Ituri harmonisation, +314 net), reverted by N-0170;
                                            # 5,058 = 5,026 + 32 is the value on the series the anchors sit on
    ("2026-10-31", 10467, 5103, "N-0170"),
    ("2026-11-01", 10532, 5126, "N-0171"),  # uploaded 2026-11-03T09:41Z; anchor of run 11-04; 65 / 23
    ("2026-11-02", 10606, 5164, "N-0172*"), # N-0172 NEVER PUBLISHED on insp.cd (media API, posts API, the Ebola page
                                            # and eight guessed file names all empty at 2026-11-11); value =
                                            # N-0173 cumulative minus N-0173's stated 24h count (62 / 34), i.e. an
                                            # implied 74 / 38 for the day (DATA_NOTE_N0172)
    ("2026-11-03", 10668, 5198, "N-0173"),  # uploaded 2026-11-05T07:16Z; 62 (NK 36, It 23, HU 3) / 34 (18 community + 16 CTE);
                                            # 22 cases / 10 deaths parked under Biena for one day, moved to Beni in N-0174
                                            # (province totals unaffected)
    ("2026-11-04", 10741, 5230, "N-0174"),  # uploaded 2026-11-06T10:27Z; 73 (NK 36, It 30, HU 6, Tshopo 1) / 32 (23 + 9);
                                            # Mahagi notifies a case after 91 days
    ("2026-11-05", 10803, 5267, "N-0175"),  # uploaded 2026-11-07T07:24Z; 62 (NK 32, It 28, HU 1, Tshopo 1) / 37 (22 + 15)
    ("2026-11-06", 10879, 5302, "N-0176"),  # uploaded 2026-11-08T15:49Z; 76 (It 47, NK 24, HU 4, NU 1) / 35 (22 + 13);
                                            # ADF attack on Cantine / Kelekele (Mabalako-Beni) night 5-6 Nov: patients and
                                            # high-risk contacts fled an observation centre; response activities of
                                            # 6 Nov suspended (WHO)
    ("2026-11-07", 10920, 5323, "N-0177"),  # uploaded 2026-11-09T05:17Z ("final_corrige", unresolved editor notes);
                                            # 41 (It 24, NK 12, HU 5) / 21 (12 + 9); positivity 9.7 %; contact
                                            # follow-up 69.8 % (lowest of the outbreak's recent record)
    ("2026-11-08", 10990, 5354, "N-0178"),  # uploaded 2026-11-10T07:53Z; ANCHOR (observed, no imputation);
                                            # 70 (It 40, NK 23, HU 5, Tshopo 2) / 31 (22 + 9); 614 samples;
                                            # lab paragraphs copy-forwarded from N-0177; NK EDS "donnees du 05/11"
    ("2026-11-09", 11042, 5387, "N-0179"),  # uploaded 2026-11-10T21:50Z; 52 (It 30, NK 17, HU 5) / 33 (19 + 14);
                                            # the newest asset on insp.cd at the cutoff (N-0180 not uploaded at
                                            # 2026-11-11); the only observed day inside the +1 window
]
DAILY = {dt.date.fromisoformat(d): (c, m, s) for d, c, m, s in DAILY_ROWS}

# Weekly-new confirmed (Sunday-ending weeks).  Weeks to 13 Sep are the
# de-contaminated series carried by the previous runs' corrections register
# (raw values differ where WHO reconciliation batches or silent retrospective
# additions were stripped: wk30 raw 839/470, wk32 deaths raw 304, wk33 deaths
# raw 367).  Weeks 38-44 are computed from the daily tables of earlier runs;
# week 45 is computed from DAILY below.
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
    dt.date(2026, 10, 25): (508, 285),     # cumulative basis (stated 518 / 286; -10 / -1 Beni revision in N-0160)
    dt.date(2026, 11, 1): (472, 239),      # cumulative basis (stated 469 / 239; +3 silent Yakoma entry in N-0167)
}
WEEKS_FROM_DAILY = [dt.date(2026, 11, 8)]   # week 45 = 10,990 - 10,532 = 458 / 5,354 - 5,126 = 228
                                            # (stated 24-h counts N-0173..N-0178 sum to 384 / 190; the
                                            # never-published 2 Nov accounts for exactly the remainder, 74 / 38;
                                            # every published daily step reconciles nationally and per province)

# Observed days INSIDE the +1 window: Mon 9 Nov (N-0179, uploaded 10 Nov
# 21:50 UTC): 52 cases / 33 deaths.  (date, cases, deaths)
OBSERVED_IN_WINDOW = [("2026-11-09", 52, 33)]

# Anchor imputation machinery (kept for runs whose anchor Sunday is unpublished).
# This run's anchor Sunday (8 Nov, N-0178) IS published, so IMPUTE_ANCHOR is
# False and ANCHOR_OVERRIDE is None; the day-of-week profile is used for the
# partial-week share because OBSERVED_IN_WINDOW is non-empty.
IMPUTE_ANCHOR = False
IMPUTE_SHADE = 1.0
ANCHOR_OVERRIDE = None
# Data notes for week 45.  (i) N-0172 (2 Nov) was never published; the 2 Nov
# row is implied by subtraction from N-0173 and the week's total (458 / 228)
# is the difference of two OBSERVED Sundays, so the gap does not touch the
# weekly series.  (ii) The Ituri death harmonisation of N-0169 (+314 net,
# 5,372 printed on 30 Oct, reverted in N-0170) was NOT re-applied in any of
# N-0173..N-0179: Ituri deaths rose 3,492 -> 3,628 in step with the stated
# daily deaths, the national CFR printed 48.7-48.8 % every day, the 493
# "A ventiler" CTE deaths are still unallocated in every Tableau 2, INSP's own
# weekly SE43 product (uploaded 10 Nov) repeats the reverted 31 Oct figure
# (10,467 / 5,103), and ECDC's 9-10 Nov updates dropped the harmonisation note
# in favour of "data ... under continuous review and harmonisation".  Nine
# further reports on the old series lower the re-application risk carried by
# P["DEATH_REVISION_*"].  (iii) N-0173 parked 22 cases / 10 deaths under Biena
# for one day (moved to Beni in N-0174); province totals unaffected.
DATA_NOTE_N0172 = ("N-0172 (2 Nov) never published; implied 74 / 38 by subtraction from N-0173", 74, 38)
DATA_NOTE_ITURI_HARMONISATION = ("N-0169: Ituri deaths 3,436 -> 3,769 (+333 incl. 19 stated), reverted in N-0170, "
                                 "not re-applied through N-0179 (9 Nov); 'A ventiler' 493 unchanged", +314, 5372)
DATA_NOTE_BIENA = ("N-0173: 22 cases / 10 deaths under Biena for one day, moved to Beni in N-0174", 0, 0)
DOW_PROFILE_WEEKS = [dt.date(2026, 10, 4), dt.date(2026, 10, 11), dt.date(2026, 10, 18),
                     dt.date(2026, 10, 25), dt.date(2026, 11, 1), dt.date(2026, 11, 8)]

# Provincial cumulative confirmed cases / deaths at 8 Nov (INSP N-0178 Tableau 1)
# and provincial weekly-new cases for the Sunday-ending weeks 42..45 (INSP daily
# provincial tables, Tableau 1/2 of N-0150..N-0178; week 45 = 2-8 Nov, six
# published days plus the implied 2 Nov day, cumulative basis).  Used for the
# border-relevance shares in Spillover.
PROVINCE_CUM_8NOV = {               # INSP N-0178 Tableau 1 (cases, deaths), un-harmonised death series
    "Ituri": (7654, 3613), "Nord-Kivu": (2720, 1488), "Haut-Uele": (491, 214),
    "Tshopo": (98, 32), "Bas-Uele": (13, 4), "Sud-Kivu": (3, 1), "Sud-Ubangi": (2, 1),
    "Nord-Ubangi": (9, 1),          # Wapinda 5 + Yakoma 4
}
PROVINCE_WEEKLY_CASES = {           # wk42, wk43, wk44, wk45 (Sunday-ending); wk45 daily (2 Nov implied):
    "Ituri": [266, 251, 220, 223],      # 31*, 23, 30, 28, 47, 24, 40
    "Nord-Kivu": [173, 225, 209, 202],  # 39*, 36, 36, 32, 24, 12, 23
    "Haut-Uele": [32, 21, 31, 24],      # 0*, 3, 6, 1, 4, 5, 5
    "Tshopo": [14, 10, 9, 6],           # 2*, 0, 1, 1, 0, 0, 2
    "Bas-Uele": [0, 0, 0, 0],
    "Sud-Kivu": [0, 0, 0, 0], "Sud-Ubangi": [0, 0, 0, 0],
    "Nord-Ubangi": [2, 1, 3, 3],        # 2* (Wapinda 3 -> 5), 0, 0, 0, 1 (Yakoma), 0, 0
}
# Health zones adjoining a neighbour's border ("border belt"): weekly-new
# confirmed cases in wk44 and wk45 (INSP Tableau 2 deltas, cumulative basis).
# Used for SPILL_PROXIMITY (Spillover): the belt's share of national incidence
# is what changed, not the provincial mix.
BORDER_BELT_WEEKLY = {
    "Uganda": {"Mutwanga": (22, 35), "Aru": (0, 0), "Mahagi": (0, 1), "Ariwara": (0, 0),
               "Tchomia": (1, 0)},                         # Kasindi/Mpondwe; West Nile; Lake Albert
    "South Sudan": {"Aru": (0, 0), "Dungu": (0, 0), "Watsa": (0, 0)},
    "Central African Republic": {"Wapinda": (0, 2), "Dakwa": (0, 0), "Yakoma": (3, 1),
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
    # weeks (most recent first).  Week 45 (458 on the cumulative basis, the
    # difference of two observed Sundays; 384 by the six published 24-hour
    # counts plus an implied 74 for the never-published 2 Nov) and week 44
    # (472).  Week 45's days were 74*, 62, 73, 62, 76, 41, 70: six days at
    # 62-76 and one day (Sat 7 Nov) at 41 with positivity 9.7 %, Nord-Kivu at
    # 12 cases, national contact follow-up at 69.8 % and the response's
    # activities of 6 Nov suspended after the ADF attack on Cantine /
    # Kelekele (Mabalako-Beni) — a day the run reads as partly an artefact;
    # Sunday 8 Nov printed 70 on 614 samples, Monday 9 Nov 52.  The blend
    # 0.7/0.3 -> 462 cases, 231 deaths; the last three weeks' mean is 479, the
    # last-eight-day run-rate (65.1/day = 456/week) sits on the week.  The same
    # weights apply to deaths.
    LEVEL_WEIGHTS=(0.7, 0.3),
    # Prior on the current weekly log-growth rate g0: centred on a shrunk
    # estimate of the recent trend with sd G0_SD.  The trend is the ordinary
    # least-squares slope of log(weekly cases) over the last TREND_WEEKS weeks.
    # TREND_WEEKS is 8 this run, i.e. the whole plateau since the series left
    # the 570-590 level (475, 383, 487, 463, 486, 508, 472, 458 -> +0.005/week).
    # The rule (unchanged): the window is the current regime, never shorter
    # than the regime's lowest point plus its rebound.  Two consecutive
    # declines (-7 %, -3 %) after three +4.5 % steps; the Minister (Council of
    # Ministers, 6 Nov): "un recul de la transmission dans plusieurs foyers";
    # the incident manager: "la baisse, sur un plan general"; Katwa's MCZ:
    # "la tendance commence a chuter"; against that Beni 103, Mandima 79,
    # Mutwanga 35, Mambasa 30 all rose and INSP's own SE43 table (EpiEstim
    # 5-25 Oct) has Beni 1.16 [1.02-1.31], Mandima 1.08, Bunia 1.06, Mutwanga
    # 1.76, Oicha 1.39.  SHRINK_TREND 0.5: the no-change null has beaten eight
    # of fifteen directional calls in this series.  G0_SD 0.13: the sd of the
    # weekly log step over weeks 31-45 is 0.12.
    TREND_WEEKS=8,
    SHRINK_TREND=0.5,
    G0_SD=0.13,
    # Weekly innovation sd of the growth rate (random walk) and mean reversion
    # of g toward G_LONGRUN with coefficient PHI per week.  G_LONGRUN stays 0:
    # the reported series has now fallen two weeks running (508 -> 472 -> 458)
    # and the government reads a retreat, but (a) the week-45 count carries a
    # response stoppage (6 Nov suspended, 7 Nov at 41) and a never-published
    # day, (b) ~180 patients and every monitored contact of the Kelekele
    # observation centre dispersed into the community on 5-6 Nov, six
    # confirmed cases fled transfer at Oicha and Mandima's patients "s'evadent",
    # which seeds chains that surface in +2..+3, (c) Beni (103), Mandima (79),
    # Mutwanga (35) and Mambasa (30) are at or near their weekly records while
    # Bunia (35), Katwa (7), Butembo (7) and Rwampara (16) fall, (d) the
    # published model (results build 10 Nov, data cut SitRep 176 / 6 Nov) has
    # Rt 30 % 1.00-1.13, 60 % 0.93-1.21, 90 % 0.79-1.42, growth 0.000-0.009
    # per day (30 %), Nord-Kivu P(R>1) 71 %, Ituri 44 %, Beni 69 %, Mutwanga
    # 78 %, Oicha 54 %, Mandima 25 %, Bunia 23 % -- straddling 1 and lower
    # than its 1.13 of a week ago -- while its case stream keeps running high
    # (its 668 for 31 Oct-6 Nov missed against 465 observed, 90 % coverage 0;
    # pooled bias +0.40; its 577 (416-786) for 7-13 Nov is 25 % above this
    # run's level).  Neither direction earns the long run; the drift enters
    # through g0 only.
    G_INNOV_SD=0.10,
    PHI=0.70,
    G_LONGRUN=0.0,
    # Negative-binomial overdispersion of weekly counts around the path mean
    # (size parameter).  Daily counts ranged 41-76 in week 45 and 52-81 in
    # week 44; the weekly log steps of the last four weeks are +0.04, -0.07,
    # -0.03 (CV ~0.11 at 460/week with size 80).  Deaths: the weekly log steps
    # are -0.05, +0.25, -0.18, -0.05 and the death/case ratio ran 0.46 -> 0.57
    # -> 0.49 -> 0.49 -> size 50 kept.
    NB_SIZE_CASES=80.0,
    NB_SIZE_DEATHS=50.0,
    # Reporting-shock mixture: each week, with prob P_SHOCK the reported count
    # is multiplied by a lognormal factor with sd SHOCK_SD (backlog dumps or
    # data-validation suppressions: 22 Jul WHO batch, 22 Aug incomplete day,
    # 26 Sep Mandima dump, 3 Oct unpublished day (102), the 40 / 97 pair of
    # 17-18 Oct, the -1 seam of 12 Oct, the -10 Beni revision of 21 Oct, the
    # 88 / 96 pair of 24-25 Oct, the +3 silent Yakoma entry of 28 Oct, the
    # 30-31 Oct death harmonisation/reversion, the never-published 2 Nov
    # (74 implied) and the 41 of 7 Nov).  Raised 0.15 -> 0.18: the +1/+2
    # windows carry MORE named one-off events than last week — on the
    # suppressing side the Butembo / Katwa / Musienene CTE, transit-centre and
    # PCI-WASH staff's "greve seche illimitee" announced for Thu 12 Nov (ACP,
    # Reporter.cd 10 Nov), the suspended activities in Beni / Mabalako after
    # the 5-6 Nov ADF attack (three Mabalako health centres burned, WHO 7-10
    # Nov), the Oicha CTE memorandum (four months unpaid), the Kasenyi CTE
    # strike all week, Nia-Nia's "greve seche" (since 22 Oct), Bas-Uele and
    # Tshopo strikes (N-0178: "greves dans les quatre provinces"), Tshopo's
    # EDS pillar at 0 of 10 (9 Nov), Djugu / Fataki access restricted (OCHA 9
    # Nov), the Nizi and Bunia-Kasenyi roads cut (8 Nov), N-0177's unresolved
    # editor notes and N-0178's copy-forwarded laboratory section; on the
    # raising side the ~180 dispersed Kelekele patients and contacts (one
    # confirmed, suspects, high-risk contacts) and Oicha's six fugitives
    # turning up as confirmed cases or swabbed community deaths, the Nord-Kivu
    # provincial ledger running 100-160 cases / 210-250 deaths above the
    # national table (2,754 / 1,649 at 5 Nov; 2,826 / 1,738 on 10 Nov vs INSP
    # 2,720 / 1,488 at 8 Nov), Mandima's own ledger (> 520 / > 300 vs INSP
    # 570 / 299 — the deaths side far above), Mambasa's 18 pending
    # community-death alerts, the batched three-day ECDC bundle of 9 Nov
    # signalling lumpy SitRep release, and a catch-up of the 6-7 Nov stoppage.
    # Symmetric by design.  The DEATH-SPECIFIC revision risk (the Ituri
    # harmonisation) is carried separately by DEATH_REVISION_* below.
    P_SHOCK=0.18,
    SHOCK_SD=0.22,
    # ---- Deaths: reported deaths = lagged cases x death-to-case ratio --------
    # Ratio of reported new deaths to reported new cases (same week + previous
    # week mix); centred on the recent mean with logit-normal uncertainty.
    DCR_LAG_WEIGHT=0.35,         # weight on previous week's cases
    DCR_MEAN=None,               # filled from data (recent 4-week mean)
    DCR_SD_LOGIT=0.15,           # between-week sd of the ratio (logit scale); weekly
                                 # ratios ran 0.46-0.57 over the last four weeks
                                 # (0.462, 0.570, 0.493, 0.493)
    DCR_DRIFT_PER_WEEK=0.0,      # no drift: week 45's ratio (0.49) repeated week
                                 # 44's; Nord-Kivu (CFR 54.7 %) at 44 % of new cases
                                 # and the community-death share at 65 % (WHO DON 625:
                                 # 335 of 512 deaths since 21 Oct; 119 of the week's
                                 # 190 stated deaths swab-positive community deaths)
                                 # hold the ratio near 0.5; the published model's
                                 # delay-corrected confirmed CFR is 47.7 % (44.4-51.2)
                                 # on the un-harmonised series (naive 48.7 %)
    # ---- Deaths: Ituri harmonisation revision risk --------------------------
    # INSP N-0169 (30 Oct) applied a +314 net Ituri death "harmonisation"
    # (3,436 -> 3,769 incl. 19 stated; national 5,372) and N-0170 (31 Oct)
    # silently reverted it.  Since then NINE further SitReps (N-0171,
    # N-0173..N-0179, 1-9 Nov) have stayed on the old series (Ituri deaths
    # 3,492 -> 3,628 in step with the stated daily deaths; national CFR
    # 48.7-48.8 % every day; the 493 "A ventiler" CTE deaths still unallocated
    # in every Tableau 2), INSP's own weekly SE43 product (uploaded 10 Nov)
    # repeats the reverted 10,467 / 5,103, ECDC's 9-10 Nov updates dropped the
    # harmonisation note ("data ... under continuous review and harmonisation"),
    # and no DRC official explained, re-applied or withdrew it (Council of
    # Ministers 6 Nov silent).  Against that, the 493 are plainly meant to be
    # allocated, the footnote lived in N-0170/171, and Africa CDC / AFP /
    # Bloomberg / the published model adopted 5,372.  The forecasts are scored
    # on the INSP cumulative series, so a re-application is a +314 step in
    # reported deaths in the week it lands.  Cumulative probability that it
    # lands by the end of +1..+4, lowered from (0.20, 0.32, 0.40, 0.45) after
    # a week in which the +1 hazard (0.20) did not realise and the evidence
    # above accrued (hazard declining 0.07, 0.06, 0.05, 0.03):
    DEATH_REVISION_P_CUM=(0.07, 0.13, 0.18, 0.21),
    DEATH_REVISION_SIZE=314.0,   # ECDC's figure; N-0169 Tableau 1 implies 3,769 - 3,436 - 19 = 314
    DEATH_REVISION_SIZE_SD_LOG=0.15,  # headline text (3,750) vs table (3,769); a re-done
                                      # exercise after two more weeks of unallocated CTE
                                      # deaths could move by a few tens either way
    # ---- Turning points -------------------------------------------------------
    # Regime classification thresholds on log(new_+k / current level).
    TP_PLATEAU_BAND=0.15,        # |log ratio| <= band  -> "near-zero net change".
                                 # Tied to the reported series' own one-step noise:
                                 # the sd of the weekly log step over weeks 31-45
                                 # is 0.12, so a net change inside +-15 % is not
                                 # distinguishable from noise
    TP_EXCURSION_BAND=0.30,      # plateau regime only: an intermediate week counts as
                                 # an up-then-down / down-then-up excursion (-> the
                                 # 'plateau' event rather than continued_trend) only
                                 # if it left +-30 % of the current level, i.e. two
                                 # noise sds (week 40's own step was +0.24)
    TP_CURRENT_REGIME="plateau", # 475 -> 383 -> 487 -> 463 -> 486 -> 508 -> 472 -> 458:
                                 # eight weeks inside 383-508, the last two steps
                                 # -7 % and -3 % after three +4.5 % steps; the
                                 # eight-week slope is +0.005/week; the two-week
                                 # end-point slope -0.05/week (a halving time of
                                 # ~14 weeks if it were a trend, which two steps
                                 # inside one noise sd each do not establish).
                                 # A drift this size inside the band is the
                                 # plateau regime, not a decline regime.
    TP_TREND_TOL=0.35,           # (used only in the 'decline'/'growth' branches)
    # ---- Spillover ------------------------------------------------------------
    # Weekly importation hazard for neighbour i on a path:
    #   h_i(k) = BASE_HAZARD_PER_CASE * DEST_SHARE_i * PROXIMITY_i
    #            * (national weekly cases on the path)
    # BASE_HAZARD_PER_CASE: posterior mean of export events per DRC case, Gamma
    # prior from Kivu 2018-20 (2 export events / 3,470 cases) updated with the
    # export events observed in this outbreak since Uganda's last import
    # (16 Jul): 1.9 weighted events over ~8,690 cases.  No new export event
    # 2-11 Nov: WHO DON 625 (6 Nov) "No new country has reported cases";
    # ECDC (10 Nov) and US CDC (10 Nov) list the same five countries plus the
    # UK.  The British doctor confirmed in DRC and medevacked to London on
    # 5 Nov is NOT an export event (confirmed before travel, a controlled
    # evacuation, like the French case in August); Israel's two returnees,
    # Nigeria's Adamawa / Rivers suspects, South Sudan's Morobo (yellow fever)
    # and Aweil samples and Burundi's three suspects all tested negative --
    #   (1) the Kenyan resident of DRC, Beni -> Kampala (2 Oct) -> Nairobi
    #       (3 Oct), confirmed in Kenya 6 Oct, index of a nine-case Kenyan
    #       cluster whose last case was reported 20 Oct (weight 1.0);
    #   (2) the Nigerian case confirmed in Abuja on 20 Oct (in Kampala 16 Sep -
    #       3 Oct; one mutation from the Kenyan index; Switzerland says
    #       infected in Uganda; Uganda says eastern DRC): weight 0.5;
    #   (3) the confirmed Mutwanga (Kasindi) patient who crossed into Uganda
    #       and died there (Mutwanga MCZ, 12 Oct; Kasese "no confirmed cases or
    #       deaths", Uganda's Health Minister 26 Oct): weight 0.4.
    SPILL_PRIOR_EVENTS=2.0,
    SPILL_PRIOR_CASES=3470.0,
    SPILL_OBS_EVENTS=1.9,        # Kenya 1.0 + Nigeria 0.5 + Kasindi -> Uganda 0.4
    SPILL_OBS_CASES=8690.0,      # DRC confirmed cases 17 Jul - 8 Nov (~2,300 -> 10,990)
    # Destination share of an export event: P(the exported case is confirmed
    # in country i | an export event occurs).  Shares sum to 1 over the nine
    # neighbours plus "other" (Kenya, Nigeria, overseas medevacs...), so that
    # the base rate is the rate of export events to ANY destination, as it is
    # measured.  Uganda 0.55 (unchanged): still the only neighbour with
    # realised precedent and the staging country of both October air exports;
    # Mutwanga printed a record 35 this week (101 cumulative; the ACP's 68 of
    # 3 Nov already superseded), the two Kasindi escapees of 30 Oct remain
    # unaccounted for, IOM (10 Nov): 95 % of the 71 mobile confirmed cases its
    # posts detected used informal routes and Kasese has 13 informal crossings
    # among 17 priority points of entry; but Aru 0 and Tchomia 0 again, the
    # Uganda border "reste fermee aux Congolais", the Bulongo CTE (Ugandan
    # support) and Lubiriha transit centre were due to open the week of 3 Nov
    # and a Budaka (eastern Uganda) suspect who returned from DRC tested
    # negative on a first sample (4 Nov).  CAR 0.09 (unchanged): Nord-Ubangi
    # 6 -> 9 (Wapinda 3 -> 5, Yakoma 3 -> 4), the Wapinda escapee at large, the
    # province still without a CTE (12 isolated at HGR Wapinda), Bas-Uele's
    # minister flags the Yakoma-Monga-CAR movement; CAR silent since 30 Oct.
    # South Sudan 0.09 -> 0.08: the Morobo samples resolved as yellow fever
    # (10 Nov), Aweil negative (5 Nov), Aru / Ariwara / Dungu / Watsa 0 again,
    # Haut-Uele 24; the Morobo patient's Ariwara trip shows the corridor is
    # live, hence not lower.  "other" 0.10 -> 0.11 (the UK medevac shows the
    # overseas channel is active even if it is not an export event).
    SPILL_DEST_SHARE={
        "Uganda": 0.55, "South Sudan": 0.08, "Central African Republic": 0.09,
        "Rwanda": 0.06, "Republic of the Congo": 0.04, "Burundi": 0.03,
        "Tanzania": 0.02, "Zambia": 0.01, "Angola": 0.01,
        "other": 0.11,
    },
    # Border-belt proximity multiplier on the hazard (1.0 = the base rate's
    # implicit border exposure).  The hazard is proportional to NATIONAL
    # weekly cases; this factor carries what changed inside the national
    # count: the share of incidence in zones that touch the neighbour's border
    # (BORDER_BELT_WEEKLY).  Uganda 1.3 -> 1.4: the belt rose from 4.9 % of
    # national incidence in week 44 to 7.9 % in week 45 (Mutwanga 22 -> 35,
    # Mahagi 0 -> 1; Aru, Ariwara, Tchomia 0), Mutwanga's CTE is at the HGR
    # with Bulongo opening, the two Kasindi escapees unaccounted for, and the
    # Beni-Oicha-Kasindi axis is where displacement from the Cantine attack
    # flows; against it the border measures and Ugandan teams at Kasindi.
    # CAR 1.4 (kept): a second week with cases in both Ubangi-river zones.
    # South Sudan 1.0 (kept): the belt is at 0 for a second week.  All others
    # 1.0.
    SPILL_PROXIMITY={
        "Uganda": 1.4, "Central African Republic": 1.4, "South Sudan": 1.0,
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
    # (b) NIGERIA case / possible Ugandan acquisition: 0.02 -> 0.01 (a further
    #     week with no Ugandan case; Nigeria's own contacts finish 13 Nov; the
    #     West Nile relatives' windows closed; Uganda published nothing).
    # (c) KASINDI escapee of 12 Oct: retired (four weeks of Ugandan silence;
    #     0.01 -> 0).
    # (d) KASINDI escapees of 30 Oct: no report of recapture or crossing in
    #     any Congolese or Ugandan outlet; one more week of silence: import
    #     0.03 -> 0.02, local 0.02 -> 0.015; timing re-centred.
    # (e) NEW: BUDAKA (eastern Uganda) suspect who "recently returned from
    #     DRC", isolated 31 Oct at Nasanga HC III, first sample negative, fled
    #     before the second sample (Daily Monitor / KFM 4 Nov); no follow-up
    #     found: P(confirmed) 0.01, front-loaded.
    UG_EXPOSURES=[
        # chain-type exposures carry their probability in the LOCAL slot only:
        # a Uganda-confirmed secondary case enters imported_case through the
        # local term below, so an import-slot entry would double count it
        ("Nigeria case / possible Ugandan acquisition", 0.0, (1.0, 1.0, 1.0, 1.0), 0.01, (0.40, 0.70, 0.90, 1.00)),
        ("Kasindi 30-Oct two escapees import", 0.02, (0.45, 0.80, 0.95, 1.00), 0.0, (1.0, 1.0, 1.0, 1.0)),
        ("Kasindi 30-Oct two escapees local", 0.015, (0.45, 0.80, 0.95, 1.00), 0.015, (0.30, 0.65, 0.90, 1.00)),
        ("Budaka absconder (first sample negative)", 0.01, (0.60, 0.90, 1.00, 1.00), 0.0, (1.0, 1.0, 1.0, 1.0)),
    ],
    # ---- Underreporting -------------------------------------------------------
    # Signals are (median reporting rate, logit sd) pairs, combined by
    # precision weighting on the logit scale, then widened by UR_EXTRA_SD to
    # reflect shared blind spots.
    UR_SIGNALS_CASES=[
        # epiforecasts joint model, confirmed-pipeline ascertainment
        # p_drc_national 30 % 0.525-0.637, 60 % 0.468-0.709, 90 % 0.388-0.829
        # (results build of 10 Nov, release results-3494, data cut SitRep 176 /
        # 6 Nov; cumulative infections 30 % 20,483-24,238, 90 % 15,981-32,304
        # against 10,879 confirmed).  Unchanged at 0.58.
        ("epiforecasts p_drc", 0.58, 0.50),
        # epiforecasts onset-triangle "median modelled onset ascertainment"
        # 30 % 0.369-0.437, 60 % 0.332-0.482, 90 % 0.274-0.561 (same build;
        # onset fit flagged, R-hat 2.03); 0.39 -> 0.40
        ("epiforecasts onset-triangle ascertainment", 0.40, 0.55),
        # MoH officials, 13 Oct (AP): confirmed cases "only about a third of
        # all cases"; no newer statement
        ("MoH 'confirmed = one third of all cases'", 0.35, 0.60),
        # Chain visibility: Africa CDC / AP (31 Oct) "about 80 % of new cases
        # are coming from outside the chain of monitored contacts" (benchmark
        # >= 95 %); national contact follow-up fell 83.9 % (3 Nov) -> 82.7 ->
        # 82.6 -> 75.4 -> 69.8 % (7 Nov) -> 79.2 -> 79.7 % (9 Nov); Nord-Kivu
        # 62.3 % on 7 Nov, Beni 65-67 %, Kayna 0 of 141, Lubero 0 of 301,
        # Mangala 0 of 659 (4 Nov), Tshopo 46-56 %; every monitored contact
        # of the Kelekele observation centre dispersed (5-6 Nov); 119 of the
        # week's 190 stated deaths (63 %) were swab-positive community deaths
        # and ~31 % of stated cases were post-mortem confirmations.  0.36 -> 0.35.
        ("chain visibility (known-contact share)", 0.35, 0.60),
        # Alert cascade: INSP SE41 table: 61.2 % of validated alerts tested
        # (3,301 / 5,394, 28 Sep - 18 Oct; MMWR had 72 % for Jul-Aug) x share
        # of true cases that raise an alert at all (~0.75); week 45: response
        # activities suspended 6 Nov in Beni / Mabalako (three health centres
        # burned), 262 validated suspects printed "non investigues" on 6 Nov
        # (Ituri 99, Nord-Kivu 149), Tshopo EDS 0 of 10 on 9 Nov ("le pilier
        # se degrade"), strikes "dans les quatre provinces" (N-0178), Nia-Nia
        # and Kasenyi dark, Bafwasende still suspended, Djugu / Fataki access
        # restricted, Nizi and Kasenyi roads cut, PoC refusal 30-43 % at
        # Mongbwalu; samples 3,471 on the six published days (~580/day, up
        # from ~440) is the one counter-signal.  0.48 -> 0.46.
        ("alert cascade", 0.46, 0.50),
        # CFR coherence: observed confirmed CFR 48.7 %, delay-corrected 47.7 %
        # (44.4-51.2), structural 52.3 % (40.8-63.5) in the model, vs the HCW cohort 28 % (Uganda-run units report CFR 15-18 %) and
        # historical BDBV 30-50 %; given death reporting ~0.8, a true CFR of
        # 35-45 % implies rr_c ~0.6-0.75.  Unchanged at 0.60.
        ("CFR coherence", 0.60, 0.50),
    ],
    UR_SIGNALS_DEATHS=[
        # epiforecasts death_ascertainment 30 % 0.881-0.917, 60 % 0.853-0.933,
        # 90 % 0.793-0.954 (build of 10 Nov, data cut 6 Nov; the model now
        # SKIPS the 30 Oct harmonised value, so this is fitted on the
        # un-harmonised series); 0.89 -> 0.90
        ("epiforecasts death_ascertainment", 0.90, 0.45),
        # Community-death channel: WHO DON 625: 335 of 512 deaths since 21 Oct
        # (65 %) were community deaths; 119 of the week's 190 stated deaths
        # swab-positive community deaths; Ituri EDS completion 59-83 %, 23
        # swab failures on 9 Nov (18 %), Bunia 13 of 28 postponed; Nord-Kivu
        # 16-28 EDS postponed daily, Beni EDS teams attacked, rumours of
        # empty coffins; Tshopo 0 of 10 EDS on 9 Nov with 10 failures;
        # Bas-Uele 0 (reticence); Mambasa 18 community-death alerts pending
        # EDS (2 Nov); the Nord-Kivu provincial ledger 1,649 deaths at 5 Nov
        # and 1,738 on 10 Nov vs INSP 1,488 at 8 Nov (+210-250, CFR 60 % vs
        # 55 %); Mandima's ledger > 300 deaths vs INSP 299 after a week in
        # which INSP added 35; an unswabbed or un-alerted community death is
        # never counted (DRC reports zero probable deaths).  0.66 -> 0.64.
        ("community-death capture", 0.64, 0.50),
        # CFR coherence: rr_d = rr_c x observed CFR / true CFR with rr_c ~0.5
        # and true CFR 35-45 %
        ("CFR coherence", 0.68, 0.60),
    ],
    UR_EXTRA_SD=0.35,            # shared blind spots of all surveillance-derived signals
    # ---- Late reporting -------------------------------------------------------
    # Onset -> confirmed-report delay for eventually-reported cases: gamma with
    # uncertain mean (lognormal) and shape; plus a slow "backlog" component.
    # Mean 7.0 d (shape 2.2), mixed with the backlog component below, gives an
    # overall share of eventual reports arriving within 7 days of onset of
    # ~0.54, matching the published model's 0.519-0.586 (30 % 0.543-0.559;
    # build 10 Nov, data cut 6 Nov).  The backlog share rises 0.10 -> 0.12: the response's activities
    # were suspended on 6 Nov in Beni / Mabalako and the 7 Nov day printed 41
    # (confirmations of week-45 onsets deferred, not lost), ~180 Kelekele
    # patients and their contacts dispersed (those found later are confirmed
    # late, often post mortem), six Oicha fugitives, Mandima escapees, the
    # Butembo / Katwa / Musienene strike from 12 Nov (sampling at the transit
    # centres stops), the Kasenyi CTE strike, Nia-Nia's strike, Bafwasende's
    # suspended response, the Nizi / Kasenyi roads cut, N-0172 never
    # published, N-0178's copy-forwarded laboratory section, Mambasa's 18
    # pending community-death alerts, the Nord-Kivu provincial ledger 100-160
    # cases above the national table.
    LR_CASE_DELAY_MEAN=7.0, LR_CASE_DELAY_MEAN_SD_LOG=0.15, LR_CASE_DELAY_SHAPE=2.2,
    LR_CASE_BACKLOG_P=0.12, LR_CASE_BACKLOG_P_SD_LOG=0.5, LR_CASE_BACKLOG_MEAN=21.0,
    # Death -> confirmed-death report delay: in-care deaths next day, community
    # deaths by post-mortem swab in 1-4 d; the visible queue persists (Nord-
    # Kivu 16-28 EDS postponed daily, Ituri 9-20 postponed and 4-23 swab
    # failures/day, Tshopo 10 of 10 failed on 9 Nov, Mambasa 18 pending) and
    # the Ituri harmonisation showed that CTE deaths of confirmed patients can
    # sit for weeks "en cours de ventilation" (493 still unallocated) before
    # entering a zone's table -> backlog p 0.10 -> 0.12, backlog mean 21 d
    # kept.  (The harmonisation's +314 are deaths of earlier cohorts; for the
    # week-45 cohort the same channel is the backlog component.)
    LR_DEATH_DELAY_MEAN=3.3, LR_DEATH_DELAY_MEAN_SD_LOG=0.20, LR_DEATH_DELAY_SHAPE=1.6,
    LR_DEATH_BACKLOG_P=0.12, LR_DEATH_BACKLOG_P_SD_LOG=0.5, LR_DEATH_BACKLOG_MEAN=21.0,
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

    # Ituri death-harmonisation revision: on each path the +DEATH_REVISION_SIZE
    # step re-enters the INSP cumulative series in at most one horizon week
    # (cumulative probability DEATH_REVISION_P_CUM by the end of +k), landing
    # in that week's reported new deaths.  Cases are untouched (N-0169 left
    # the Ituri case total unchanged).
    u = rng.random(n)
    pcum = np.array(P["DEATH_REVISION_P_CUM"])
    rev_week = np.full(n, -1)
    for k in range(3, -1, -1):
        rev_week = np.where(u < pcum[k], k, rev_week)
    rev_size = P["DEATH_REVISION_SIZE"] * np.exp(rng.normal(0.0, P["DEATH_REVISION_SIZE_SD_LOG"], n))
    rev_add = np.zeros((n, 4))
    for k in range(4):
        rev_add[:, k] = np.where(rev_week == k, np.rint(rev_size), 0.0)
    new_d_organic = new_d.copy()
    new_d = new_d + rev_add

    cum_c = D["anchor_cases"] + np.cumsum(new_c, axis=1)
    cum_d = D["anchor_deaths"] + np.cumsum(new_d, axis=1)
    return dict(new_c=new_c, new_d=new_d, cum_c=cum_c, cum_d=cum_d, g=g, lam=lam,
                new_d_organic=new_d_organic, rev_week=rev_week)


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
    for tw2 in (3, 4, 5, 6, 7, 8):
        x2 = np.arange(tw2) - (tw2 - 1) / 2.0
        D["slopes_by_window"][tw2] = round(float((x2 * (np.log(wc[-tw2:]) - np.log(wc[-tw2:]).mean())).sum()
                                                 / (x2 * x2).sum()), 4)
    D["log_step_sd"] = float(np.std(np.diff(np.log(wc[1:]))))   # weeks 31.. (wk30 -> wk31 excluded: wk30 is the
                                                                 # corrected WHO-batch week)
    # border-belt share of national incidence, wk44 -> wk45 (reasoning file)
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


# +1 weekly-new cases: realised vs forecast median, runs 07-28 .. 11-04 (wk31..wk45)
TRACK_RECORD = [(540, 770), (579, 535), (640, 530), (563, 729), (516, 610), (586, 498), (572, 594),
                (475, 597), (383, 455), (487, 354), (463, 452), (486, 470), (508, 480), (472, 504), (458, 483)]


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
    print("border-belt share of national incidence wk44 -> wk45:",
          {k: (round(a, 4), round(b, 4)) for k, (a, b) in D["belt_share"].items()})

    lr_ = np.log([r / f for r, f in TRACK_RECORD])
    print(f"track record +1 cases, {len(TRACK_RECORD)} runs: geometric-mean realised/forecast "
          f"{math.exp(lr_.mean()):.3f}, log-sd {lr_.std():.3f}")
    S = simulate_numbers(rng, D)
    print(f"death revision landed on {np.mean(S['rev_week'] >= 0):.3f} of paths "
          f"(by +1..+4: {[round(float(np.mean(S['rev_week'] <= k) - np.mean(S['rev_week'] < 0)), 3) for k in range(4)]})")
    # trend for the classifier = median weekly log-growth of the simulated paths
    D["trend_g_cases"] = float(np.median(S["g"]))
    D["trend_g_deaths"] = float(np.median(S["g"]))
    print(f"median path growth g = {D['trend_g_cases']:+.3f}/week; regime = {P['TP_CURRENT_REGIME']}")
    for k in range(4):
        print(f"  +{k+1} new cases q05/50/95:", np.round(np.quantile(S['new_c'][:, k], [.05, .5, .95])),
              " deaths:", np.round(np.quantile(S['new_d'][:, k], [.05, .5, .95])),
              " deaths excl. revision:", np.round(np.quantile(S['new_d_organic'][:, k], [.05, .5, .95])))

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
