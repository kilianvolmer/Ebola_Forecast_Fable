#!/usr/bin/env python3
"""
BDBV (Bundibugyo virus disease) 2026 DRC outbreak — forecast run 2026-11-25.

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
reasoning/2026-11-25_all-forecast-full.md.  No forecast value is typed in:
everything is produced by the code from DATA + PARAMS.

Run:  python3 reasoning/code/forecast_2026-11-25.py        (writes the five CSVs)
      python3 reasoning/code/forecast_2026-11-25.py --check (also runs self-checks)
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
FORECAST_DATE = dt.date(2026, 11, 25)         # Wednesday, ISO week 48
ANCHOR_DATE = dt.date(2026, 11, 22)           # Sunday, end of epi week 47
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
SEED = 20261125
N_PATHS = 40000

# =============================================================================
# 1. DATA  (all reported confirmed counts; sources in the reasoning file)
# =============================================================================
# Daily cumulative confirmed cases / deaths, INSP SitReps (report-date basis),
# keyed on the PDF's own "Date de rapportage".  Sources: INSP SitReps
# N-0108..N-0186 (URLs in the reasoning file).  Cross-checks for 9-16 Nov are
# listed in the reasoning file (ECDC updates of 12, 13 and 16 Nov; US CDC
# 17 Nov; INRB-UMIE BDBV2026-Data; WHO AFRO SitRep 25 to 7 Nov).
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
    ("2026-11-01", 10532, 5126, "N-0171"),  # anchor of run 11-04; 65 / 23
    ("2026-11-02", 10606, 5164, "N-0172*"), # N-0172 NEVER PUBLISHED on insp.cd (still absent at 2026-11-18); value =
                                            # N-0173 cumulative minus N-0173's stated 24h count (62 / 34), i.e. an
                                            # implied 74 / 38 for the day
    ("2026-11-03", 10668, 5198, "N-0173"),  # 62 / 34
    ("2026-11-04", 10741, 5230, "N-0174"),  # 73 / 32
    ("2026-11-05", 10803, 5267, "N-0175"),  # 62 / 37
    ("2026-11-06", 10879, 5302, "N-0176"),  # 76 / 35; ADF attack on Cantine / Kelekele (Mabalako-Beni) night 5-6 Nov
    ("2026-11-07", 10920, 5323, "N-0177"),  # 41 / 21; response activities of 6 Nov suspended; contacts 69.8 %
    ("2026-11-08", 10990, 5354, "N-0178"),  # anchor of run 11-11 (observed); 70 / 31
    ("2026-11-09", 11042, 5387, "N-0179"),  # uploaded 2026-11-10T21:50Z; 52 (It 30, NK 17, HU 5) / 33 (19 community + 14 CTE);
                                            # Ituri Tableau 3: 179 validated suspects, 109 investigated; Kasenyi CTE strike;
                                            # "salaires de septembre impayes (Ituri, Haut-Uele), 3 mois de retard au Nord-Kivu"
    ("2026-11-10", 11114, 5433, "N-0180"),  # uploaded 2026-11-12T05:33Z; 72 (It 44, NK 24, HU 3, NU 1 [Wapinda 5 -> 6]) / 46 (30 + 16);
                                            # NK 604 hospitalised, 252 confirmed outside CTE/CT
    ("2026-11-11", 11197, 5471, "N-0181"),  # uploaded 2026-11-12T22:56Z; 83 (NK 41 [Mangala 15, Beni 14], It 37, HU 5) / 38 (28 + 10);
                                            # NEW ZONE Watsa (Haut-Uele): 2 cases, both community deaths -> 68 zones
    ("2026-11-12", 11254, 5505, "N-0182"),  # uploaded 2026-11-14T14:16Z; 57 (NK 26, It 25, HU 4, Tsh 2) / 34 (19 + 15);
                                            # alerts notified only 2,390 (NK 655 vs ~2,400 usual); Mudzi Bala PoC incident
    ("2026-11-13", 11316, 5532, "N-0183"),  # uploaded 2026-11-15T22:04Z; 62 (It 40, HU 13 [Watsa +7], NK 7, Tsh 2) / 27 (14 + 13);
                                            # NK only 150 samples (250-311 other days), 4 % positivity: a detection dip
    ("2026-11-14", 11376, 5568, "N-0184"),  # uploaded 2026-11-15T22:11Z; 60 (It 28, NK 25, Tsh 5, HU 2) / 36 (14 + 22);
                                            # Ituri contacts under follow-up printed 5,298 (11,510 before, 16,222 after)
    ("2026-11-15", 11432, 5593, "N-0185"),  # uploaded 2026-11-17T12:02Z; ANCHOR (observed, no imputation);
                                            # 56 (NK 29, It 23, HU 3, Tsh 1) / 25 (18 + 7); 435 samples (12.9 %); contacts
                                            # 85.1 % (NK 76.7 %); Lubunga (Tshopo) printed "1 case / 2** deaths" with the
                                            # footnote "**En cours d'harmonisation" (DATA_NOTE_LUBUNGA); Pawa CTE: 5 escapes;
                                            # Tchomia strike; Ituri 21 swab failures (24.7 %)
    ("2026-11-16", 11504, 5630, "N-0186"),  # uploaded 2026-11-17T19:12Z (newest asset on insp.cd at the cutoff; N-0187 not
                                            # uploaded at 2026-11-18); 72 (NK 36 [Beni 11, Oicha 10, Mutwanga 10], It 30
                                            # [Mangala 10 re-sample positives], HU 6) / 39 STATED but the cumulative rises
                                            # only +37: Tshopo deaths revised 35 -> 33 (Lubunga 2 -> 0, footnote dropped);
                                            # the only observed day inside the +1 window (OBSERVED_IN_WINDOW: 72 / 37)
]
DAILY = {dt.date.fromisoformat(d): (c, m, s) for d, c, m, s in DAILY_ROWS}

# Weekly-new confirmed (Sunday-ending weeks).  Weeks to 13 Sep are the
# de-contaminated series carried by the previous runs' corrections register
# (raw values differ where WHO reconciliation batches or silent retrospective
# additions were stripped: wk30 raw 839/470, wk32 deaths raw 304, wk33 deaths
# raw 367).  Weeks 38-45 are computed from the daily tables of earlier runs;
# week 46 is computed from DAILY below.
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
    dt.date(2026, 11, 8): (458, 228),      # cumulative basis; N-0172 (2 Nov) never published (implied 74 / 38)
}
WEEKS_FROM_DAILY = [dt.date(2026, 11, 15)]  # week 46 = 11,432 - 10,990 = 442 / 5,593 - 5,354 = 239
                                            # (the seven stated 24-h counts N-0179..N-0185 sum to exactly 442 / 239;
                                            # every daily step reconciles nationally, per province and per zone)

# Observed days INSIDE the +1 window: Mon 16 Nov (N-0186, uploaded 17 Nov
# 19:12 UTC): 72 cases / 37 deaths on the CUMULATIVE basis (the SitRep states
# 39 deaths; the cumulative rose 5,593 -> 5,630 because Tshopo's two Lubunga
# "harmonisation" deaths of 15 Nov were withdrawn).  The forecasts are scored
# on the cumulative series, so 37 is the number that enters +1.  (date, cases, deaths)
OBSERVED_IN_WINDOW = [("2026-11-16", 72, 37)]

# Anchor imputation machinery (kept for runs whose anchor Sunday is unpublished).
# This run's anchor Sunday (15 Nov, N-0185) IS published, so IMPUTE_ANCHOR is
# False and ANCHOR_OVERRIDE is None; the day-of-week profile is used for the
# partial-week share because OBSERVED_IN_WINDOW is non-empty.
IMPUTE_ANCHOR = False
IMPUTE_SHADE = 1.0
ANCHOR_OVERRIDE = None
# Data notes for week 46.  (i) No publication gap: N-0179..N-0186 all exist
# (N-0172 of 2 Nov is still the only unpublished SitRep).  (ii) The Ituri death
# harmonisation of N-0169 (+314 net, reverted in N-0170) was NOT re-applied in
# any of N-0179..N-0186: Ituri deaths rose 3,613 -> 3,738 in step with the
# stated daily deaths, national CFR 48.8-48.9 % every day, the 493 "A ventiler"
# CTE deaths unchanged in every Tableau 2 (now footnoted "en cours de
# ventilation").  Sixteen reports on the old series lower the re-application
# risk carried by P["DEATH_REVISION_*"].  (iii) The anchor's 5,593 deaths
# include 2 Lubunga (Tshopo) deaths flagged "En cours d'harmonisation" on
# 15 Nov and silently withdrawn on 16 Nov; the anchor is kept at the printed
# 5,593 (the scored series) and Monday 16 Nov enters as +37 on the cumulative
# basis.  (iv) The 13 Nov Nord-Kivu count of 7 (150 samples) is a detection
# dip, not a revision.
DATA_NOTE_N0172 = ("N-0172 (2 Nov) never published; implied 74 / 38 by subtraction from N-0173", 74, 38)
DATA_NOTE_ITURI_HARMONISATION = ("N-0169: Ituri deaths 3,436 -> 3,769 (+333 incl. 19 stated), reverted in N-0170, "
                                 "not re-applied through N-0186 (16 Nov); 'A ventiler' 493 unchanged", +314, 5372)
DATA_NOTE_LUBUNGA = ("N-0185: Lubunga 1 case / 2 deaths '**En cours d'harmonisation'; N-0186 reverts to 1 / 0: "
                     "Tshopo deaths 35 -> 33, stated 39 vs cumulative +37 on 16 Nov", -2, 5593)
DOW_PROFILE_WEEKS = [dt.date(2026, 10, 11), dt.date(2026, 10, 18), dt.date(2026, 10, 25),
                     dt.date(2026, 11, 1), dt.date(2026, 11, 8), dt.date(2026, 11, 15)]

# Provincial cumulative confirmed cases / deaths at 15 Nov (INSP N-0185 Tableau 1)
# and provincial weekly-new cases for the Sunday-ending weeks 43..46 (INSP daily
# provincial tables, Tableau 1/2 of N-0157..N-0185; week 46 = 9-15 Nov, seven
# published days, cumulative basis).  Used for the border-relevance shares in
# Spillover.
PROVINCE_CUM_15NOV = {              # INSP N-0185 Tableau 1 (cases, deaths), un-harmonised death series
    "Ituri": (7881, 3725), "Nord-Kivu": (2889, 1601), "Haut-Uele": (526, 225),
    "Tshopo": (108, 35), "Bas-Uele": (13, 4), "Sud-Kivu": (3, 1), "Sud-Ubangi": (2, 1),
    "Nord-Ubangi": (10, 1),         # Wapinda 6 + Yakoma 4
}
PROVINCE_WEEKLY_CASES = {           # wk43, wk44, wk45, wk46 (Sunday-ending); wk46 daily 9..15 Nov:
    "Ituri": [251, 220, 223, 227],      # 30, 44, 37, 25, 40, 28, 23
    "Nord-Kivu": [225, 209, 202, 169],  # 17, 24, 41, 26, 7, 25, 29
    "Haut-Uele": [21, 31, 24, 35],      # 5, 3, 5, 4, 13, 2, 3  (Watsa new zone 11 Nov: 9 in the week)
    "Tshopo": [10, 9, 6, 10],           # 0, 0, 0, 2, 2, 5, 1
    "Bas-Uele": [0, 0, 0, 0],
    "Sud-Kivu": [0, 0, 0, 0], "Sud-Ubangi": [0, 0, 0, 0],
    "Nord-Ubangi": [1, 3, 3, 1],        # 0, 1 (Wapinda), 0, 0, 0, 0, 0
}
# Health zones adjoining a neighbour's border ("border belt"): weekly-new
# confirmed cases in wk45 and wk46 (INSP Tableau 2 deltas, cumulative basis).
# Used for SPILL_PROXIMITY (Spillover): the belt's share of national incidence
# is what changed, not the provincial mix.
BORDER_BELT_WEEKLY = {
    "Uganda": {"Mutwanga": (35, 14), "Aru": (0, 1), "Mahagi": (1, 0), "Ariwara": (0, 0),
               "Tchomia": (0, 0)},                         # Kasindi/Mpondwe; West Nile; Lake Albert
    "South Sudan": {"Aru": (0, 1), "Dungu": (0, 0), "Watsa": (0, 9)},   # Watsa: Durba (Kibali) health-worker cluster
    "Central African Republic": {"Wapinda": (2, 1), "Dakwa": (0, 0), "Yakoma": (1, 0),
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
    # weeks (most recent first).  Week 46 (442 on the cumulative basis, the
    # difference of two observed Sundays; the seven stated 24-hour counts sum
    # to exactly 442) and week 45 (458).  Week 46's days were 52, 72, 83, 57,
    # 62, 60, 56: no stoppage day and no unpublished day this week; the one
    # soft day is Fri 13 Nov (Nord-Kivu 7 cases on 150 samples against
    # 250-311 on the other days, a detection dip that rebounded to 25 / 29 /
    # 36).  The blend 0.7/0.3 -> 446.8 cases, 235.7 deaths; the last three
    # weeks' mean is 457, the last-eight-day run-rate (64.3/day = 450/week)
    # sits on the blend, Monday 16 Nov's 72 (the highest Monday since 20 Oct)
    # implies ~470 on the day-of-week profile.  The same weights apply to
    # deaths (239 / 228).
    LEVEL_WEIGHTS=(0.7, 0.3),
    # Prior on the current weekly log-growth rate g0: centred on a shrunk
    # estimate of the recent trend with sd G0_SD.  The trend is the ordinary
    # least-squares slope of log(weekly cases) over the last TREND_WEEKS weeks.
    # TREND_WEEKS is 9 this run, i.e. the whole plateau since the series left
    # the 570-590 level (475, 383, 487, 463, 486, 508, 472, 458, 442 ->
    # +0.005/week).  The rule (unchanged): the window is the current regime,
    # never shorter than the regime's lowest point plus its rebound.  Three
    # consecutive declines now (-7 %, -3 %, -3.5 %; the 3-, 4- and 5-week
    # slopes are -0.033, -0.045, -0.029/week) after three +4.5 % steps; the
    # nine-week slope is +0.005 because the week-39 trough (383) sits in the
    # window.  SHRINK_TREND 0.5: the no-change null has beaten eight of
    # sixteen directional calls in this series.  G0_SD 0.13: the sd of the
    # weekly log step over weeks 31-46 is 0.117.
    TREND_WEEKS=9,
    SHRINK_TREND=0.5,
    G0_SD=0.13,
    # Weekly innovation sd of the growth rate (random walk) and mean reversion
    # of g toward G_LONGRUN with coefficient PHI per week.  G_LONGRUN moves
    # 0.0 -> -0.01/week (the first non-zero attractor since the 09-30 run):
    # (a) three sub-noise declines in a row (508 -> 472 -> 458 -> 442, the
    # last two without a stoppage artefact), (b) the published model (results
    # build 17 Nov, data cut SitRep 184 / 14 Nov) has Rt 30 % 0.90-1.02, 60 %
    # 0.82-1.11, 90 % 0.69-1.28 and growth -0.008 to +0.002 per day (30 %),
    # down from 1.00-1.13 a week earlier, with Ituri P(R > 1) 38 %, Nord-Kivu
    # 33 %, Beni 21 %, Mandima 19 %, Bunia 29 % and only Haut-Uele (62 %) and
    # Nord-Ubangi (72 %) more likely growing than not, (c) WHO / Africa CDC /
    # UN joint statement (15 Nov): rapid transmission "halted" in Mongbwalu,
    # Nyankunde, Nizi, Rwampara and Butembo, Bunia's new cases "halved"
    # (Bunia printed 51 after 35 in INSP, though), Beni 103 -> 71, Mutwanga 35
    # -> 14, Mandima 79 -> 65, Mambasa 30 -> 24, Nord-Kivu 202 -> 169; INSP's
    # SE44 weekly: cases -9.9 % week on week, line-list deaths 19 Oct - 8 Nov
    # -23 % on the prior 21 days.  Against a steeper attractor: Haut-Uele
    # 24 -> 35 with a new health-worker cluster at Durba / Watsa (14 positives
    # among Polyclinique Baviere staff per local reports, only 9 in the
    # table), Mangala 21 -> 31, Oicha 13 -> 25, Bunia 35 -> 51, Katwa 7 -> 12,
    # Monday 16 Nov at 72 with Oicha / Mutwanga / Mangala +10 each, Africa CDC
    # "still not under control" with > 80 % of new cases outside contact
    # lists, > 1,000 contacts lost after Cantine-Aloya, the Butembo / Katwa /
    # Musienene "greve seche" (12 Nov, full stoppage from 16 Nov) removing
    # care rather than only detection, Nord-Kivu beds 72-79 % with 153-252
    # confirmed patients outside CTE/CT, and the model's case stream still
    # biased high (+0.42 pooled; 491 (347-686) for 15-21 Nov vs this run's
    # +1 median).  -0.01/week with PHI 0.7 moves the central path -2 % by +4:
    # the direction of the long run is now earned at the margin, not more.
    G_INNOV_SD=0.10,
    PHI=0.70,
    G_LONGRUN=-0.01,
    # Negative-binomial overdispersion of weekly counts around the path mean
    # (size parameter).  Daily counts ranged 52-83 in week 46 and 41-76 in
    # week 45; the weekly log steps of the last four weeks are +0.04, -0.07,
    # -0.03, -0.04 (CV ~0.11 at 450/week with size 80).  Deaths: the weekly
    # log steps are +0.25, -0.18, -0.05, +0.05 and the death/case ratio ran
    # 0.57 -> 0.49 -> 0.49 -> 0.53 -> size 50 kept.
    NB_SIZE_CASES=80.0,
    NB_SIZE_DEATHS=50.0,
    # Reporting-shock mixture: each week, with prob P_SHOCK the reported count
    # is multiplied by a lognormal factor with sd SHOCK_SD (backlog dumps or
    # data-validation suppressions: 22 Jul WHO batch, 22 Aug incomplete day,
    # 26 Sep Mandima dump, 3 Oct unpublished day (102), the 40 / 97 pair of
    # 17-18 Oct, the -1 seam of 12 Oct, the -10 Beni revision of 21 Oct, the
    # 88 / 96 pair of 24-25 Oct, the +3 silent Yakoma entry of 28 Oct, the
    # 30-31 Oct death harmonisation/reversion, the never-published 2 Nov, the
    # 41 of 7 Nov, the Nord-Kivu 7 of 13 Nov (150 samples) and the Lubunga
    # +2 / -2 of 15-16 Nov).  Kept at 0.18: the +1/+2 windows carry as many
    # named one-off events as last week — on the suppressing side the
    # Butembo / Katwa / Musienene CTE, transit-centre and PCI-WASH staff's
    # "greve seche" (started 12 Nov, minimum service 13-15 Nov, full stoppage
    # resumed 16 Nov, unsettled at 17 Nov; never mentioned in the SitReps),
    # Lwemba (Mandima) facilities suspending consultations / lab from 16 Nov
    # after death threats, the Durba / Watsa response team stoned out of
    # Nganya (17 Nov), the Komanda-Yedi control points paralysed since 12 Nov,
    # Kasenyi and Tchomia CTE strikes, Tshopo's EDS pillar at 0 on four days,
    # Bas-Uele's at 0 all week, Pawa's five escapees, Mabalako's activities
    # still suspended, "retards generalises de paiement" in four provinces
    # (N-0186); on the raising side the Durba / Watsa health-worker cluster
    # (14 positives reported locally, 9 in the table), Mandima's civil-society
    # ledger (627 / 445 at 15 Nov vs INSP 635 / 317 — the deaths side +128),
    # the Nord-Kivu provincial ledger (2,791 / 1,691 at 7 Nov vs INSP 2,720 /
    # 1,488 at 8 Nov: +70 / +200), Mangala's re-sample positives (+10 on 16
    # Nov), the > 1,000 lost contacts and 3 unaccounted confirmed cases of
    # Cantine-Aloya surfacing as community deaths, and the paired SitRep
    # releases (183/184 and 185/186 each landed together).  Symmetric by
    # design.  The DEATH-SPECIFIC revision risk (the Ituri harmonisation or an
    # equivalent provincial reconciliation) is carried separately by
    # DEATH_REVISION_* below.
    P_SHOCK=0.18,
    SHOCK_SD=0.22,
    # ---- Deaths: reported deaths = lagged cases x death-to-case ratio --------
    # Ratio of reported new deaths to reported new cases (same week + previous
    # week mix); centred on the recent mean with logit-normal uncertainty.
    DCR_LAG_WEIGHT=0.35,         # weight on previous week's cases
    DCR_MEAN=None,               # filled from data (recent 4-week mean)
    DCR_SD_LOGIT=0.15,           # between-week sd of the ratio (logit scale); weekly
                                 # ratios ran 0.49-0.57 over the last four weeks
                                 # (0.570, 0.493, 0.493, 0.534)
    DCR_DRIFT_PER_WEEK=0.0,      # no drift: week 46's ratio (0.53) is inside the
                                 # range of the last four; Nord-Kivu (CFR 55.4 %) at
                                 # 38 % of new cases (44 % last week) and the
                                 # community-death share at 59 % (63 %) pull the
                                 # ratio down a little, CTE deaths (97 in the week,
                                 # 22 on 14 Nov) pull it up; the published model's
                                 # delay-corrected confirmed CFR is 47.7 % (44.3-51.3)
                                 # on the un-harmonised series (naive 48.9 %)
    # ---- Deaths: Ituri harmonisation / provincial reconciliation risk ---------
    # INSP N-0169 (30 Oct) applied a +314 net Ituri death "harmonisation"
    # (3,436 -> 3,769 incl. 19 stated; national 5,372) and N-0170 (31 Oct)
    # silently reverted it.  Since then SIXTEEN further SitReps (N-0171,
    # N-0173..N-0186, 1-16 Nov) have stayed on the old series (Ituri deaths
    # 3,492 -> 3,738 in step with the stated daily deaths; national CFR
    # 48.7-48.9 % every day; the 493 "A ventiler" CTE deaths unallocated in
    # every Tableau 2, now footnoted "en cours de ventilation"), INSP's weekly
    # SE43 and SE44 products are on the reverted series, ECDC's updates keep
    # only "data ... under continuous review and harmonisation", and no DRC
    # official has explained, re-applied or withdrawn it.  Two further
    # reconciliation channels of the same kind are open: the Nord-Kivu
    # provincial ledger (+200 deaths above the national table at 7-8 Nov) and
    # Mandima's civil-society ledger (445 deaths vs INSP 317 at 15 Nov), and
    # the Lubunga "harmonisation" of 15-16 Nov (+2 then -2) shows the
    # mechanism is live at small scale.  The forecasts are scored on the INSP
    # cumulative series, so any such step is a jump in reported deaths in the
    # week it lands.  Cumulative probability that a step lands by the end of
    # +1..+4, lowered again from (0.07, 0.13, 0.18, 0.21) after a week in
    # which the +1 hazard (0.07) did not realise (hazard 0.05, 0.04, 0.03,
    # 0.02); the size distribution is widened to cover a provincial step of
    # 130-450 as well as the 314:
    DEATH_REVISION_P_CUM=(0.05, 0.09, 0.12, 0.14),
    DEATH_REVISION_SIZE=314.0,   # ECDC's figure; N-0169 Tableau 1 implies 3,769 - 3,436 - 19 = 314
    DEATH_REVISION_SIZE_SD_LOG=0.30,  # widened 0.15 -> 0.30: a Mandima-type (+128) or
                                      # Nord-Kivu-type (+200) reconciliation is now as
                                      # plausible a landing as the 314 itself
    # ---- Turning points -------------------------------------------------------
    # Regime classification thresholds on log(new_+k / current level).
    TP_PLATEAU_BAND=0.15,        # |log ratio| <= band  -> "near-zero net change".
                                 # Tied to the reported series' own one-step noise:
                                 # the sd of the weekly log step over weeks 31-46
                                 # is 0.117, so a net change inside +-15 % is not
                                 # distinguishable from noise
    TP_EXCURSION_BAND=0.30,      # plateau regime only: an intermediate week counts as
                                 # an up-then-down / down-then-up excursion (-> the
                                 # 'plateau' event rather than continued_trend) only
                                 # if it left +-30 % of the current level, i.e. two
                                 # noise sds (week 40's own step was +0.24)
    TP_CURRENT_REGIME="plateau", # 475 -> 383 -> 487 -> 463 -> 486 -> 508 -> 472 -> 458
                                 # -> 442: nine weeks inside 383-508, the last three
                                 # steps -7 %, -3 %, -3.5 % after three +4.5 % steps;
                                 # the nine-week slope is +0.005/week, the three-week
                                 # slope -0.033/week (a halving time of ~21 weeks if
                                 # it were a trend, which three steps each inside one
                                 # noise sd do not establish; the cumulative -13 %
                                 # over three weeks is just outside one sd of a
                                 # three-step random walk, 0.20).  A drift this size
                                 # inside the band is the plateau regime, not a
                                 # decline regime; the -0.01 attractor in Numbers is
                                 # the arithmetic expression of the same reading.
    TP_TREND_TOL=0.35,           # (used only in the 'decline'/'growth' branches)
    # ---- Spillover ------------------------------------------------------------
    # Weekly importation hazard for neighbour i on a path:
    #   h_i(k) = BASE_HAZARD_PER_CASE * DEST_SHARE_i * PROXIMITY_i
    #            * (national weekly cases on the path)
    # BASE_HAZARD_PER_CASE: posterior mean of export events per DRC case, Gamma
    # prior from Kivu 2018-20 (2 export events / 3,470 cases) updated with the
    # export events observed in this outbreak since Uganda's last import
    # (16 Jul): 1.9 weighted events over ~9,130 cases.  No new export event
    # 9-18 Nov: ECDC (11, 12, 13, 16 Nov) and US CDC (17 Nov) list the same
    # countries (DRC, Uganda 20 + 1 probable "no active cases", Kenya 9 / 2,
    # Nigeria 1, France 1 medevac, UK 1 medevac); WHO DG (17 Nov, third IHR
    # EC): "The risk beyond the DRC's borders is not theoretical" but no new
    # country; Kenya discharged its last patient and released its last
    # contacts on 11 Nov (42-day countdown to 23 Dec), Nigeria cleared all 62
    # contacts on 13 Nov; South Sudan's Yei alert (early Nov) has no published
    # result, its Morobo case was yellow fever; Burundi's three suspects were
    # negative; Uganda's minister (13 Nov): "no current suspected cases" --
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
    SPILL_OBS_CASES=9130.0,      # DRC confirmed cases 17 Jul - 15 Nov (~2,300 -> 11,432)
    # Destination share of an export event: P(the exported case is confirmed
    # in country i | an export event occurs).  Shares sum to 1 over the nine
    # neighbours plus "other" (Kenya, Nigeria, overseas medevacs...), so that
    # the base rate is the rate of export events to ANY destination, as it is
    # measured.  Uganda 0.55 (unchanged): still the only neighbour with
    # realised precedent and the staging country of both October air exports;
    # Mutwanga fell 35 -> 14 in the week but printed +10 on 16 Nov, Kasindi
    # commune alone has 60 confirmed since 14 Sep (national coordination
    # visit, 16 Nov) and Bulongo 6 / 1; the DRC border "will remain closed"
    # (Nebbi RDC, 14 Nov; Minister Ayume 13 Nov: reopening "could bring
    # another outbreak"), ten Congolese arrested after bypassing Bunagana
    # screening (6 Nov), Uganda-Rwanda joint drill at Katuna (10-12 Nov),
    # UNICEF on Kasese's 54 km porous border (17 Nov); Aru 1, Mahagi 0,
    # Tchomia 0.  South Sudan 0.08 -> 0.09: Watsa (Haut-Uele) is a new zone
    # with a health-worker cluster at Durba (9 in the table, 14 locally
    # reported) 150 km from the Aba / Faradje crossings, Haut-Uele 24 -> 35,
    # WHO AFRO (12 Nov) puts South Sudan's importation risk at 99 % with
    # readiness 72.5 %, six embassies issued a joint concern statement (12
    # Nov), Africa CDC (16 Nov) names South Sudan and CAR as "major concern";
    # Aru 1.  CAR 0.09 (unchanged): Nord-Ubangi 9 -> 10 (Wapinda 6), the CTE
    # there at 160 % occupancy (40 patients / 25 beds), CAR's ministry calls
    # the threat "de plus en plus croissante" (11 Nov); Yakoma 0 in the week.
    # "other" 0.11 -> 0.10.
    SPILL_DEST_SHARE={
        "Uganda": 0.55, "South Sudan": 0.09, "Central African Republic": 0.09,
        "Rwanda": 0.06, "Republic of the Congo": 0.04, "Burundi": 0.03,
        "Tanzania": 0.02, "Zambia": 0.01, "Angola": 0.01,
        "other": 0.10,
    },
    # Border-belt proximity multiplier on the hazard (1.0 = the base rate's
    # implicit border exposure).  The hazard is proportional to NATIONAL
    # weekly cases; this factor carries what changed inside the national
    # count: the share of incidence in zones that touch the neighbour's border
    # (BORDER_BELT_WEEKLY).  Uganda 1.4 -> 1.3: the belt fell from 7.9 % of
    # national incidence in week 45 to 3.4 % in week 46 (Mutwanga 35 -> 14,
    # Aru 0 -> 1, Mahagi 1 -> 0); not lower because Mutwanga printed +10 on
    # 16 Nov, Kasindi commune carries 60 confirmed and the two Kasindi
    # escapees of 30 Oct are still unaccounted for.  South Sudan 1.0 -> 1.2:
    # the belt went from 0 to 2.3 % (Watsa 9, Aru 1).  CAR 1.4 -> 1.3: the
    # belt fell 0.7 % -> 0.2 % (Wapinda 1, Yakoma 0), held above 1 by the
    # overfull Nord-Ubangi CTE and the ministry's warning.  All others 1.0.
    SPILL_PROXIMITY={
        "Uganda": 1.3, "Central African Republic": 1.3, "South Sudan": 1.2,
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
    # Exposures already realised before the cutoff, per neighbour, each a
    # (name, P(a confirmed imported case in that country over the four weeks),
    # cumulative timing by horizon, P(>= 1 confirmed locally acquired case),
    # cumulative timing).  Independent of the DRC path.  A neighbour-confirmed
    # secondary case counts for imported_case (any origin) as well as for
    # local_transmission.  (Generalised this run from UG_EXPOSURES to a dict
    # keyed by neighbour.)
    # Uganda: (b) NIGERIA chain / possible Ugandan acquisition: RETIRED (0.01
    #     -> 0): Nigeria's 62 contacts all cleared 13 Nov, the patient was
    #     discharged in Switzerland 11 Nov, Uganda published nothing in six
    #     weeks.  (d) KASINDI escapees of 30 Oct: a third week with no report
    #     of recapture or crossing in any Congolese or Ugandan outlet: import
    #     0.02 -> 0.01, local 0.015 -> 0.01.  (e) BUDAKA absconder (first
    #     sample negative, fled 4 Nov): no follow-up found in two weeks ->
    #     0.01 -> 0.005.
    # Burundi (new): INSP N-0182 / Sud-Kivu PoE: the body of a man who died in
    #     Bujumbura on 5 Nov was routed to Goma via Uvira (Kavimvira) on 10
    #     Nov and intercepted; no test result published.  P(a confirmed case
    #     attributed to Burundi) 0.005, front-loaded.
    EXPOSURES={
        "Uganda": [
            # chain-type exposures carry their probability in the LOCAL slot only:
            # a Uganda-confirmed secondary case enters imported_case through the
            # local term below, so an import-slot entry would double count it
            ("Kasindi 30-Oct two escapees import", 0.01, (0.50, 0.85, 1.00, 1.00), 0.0, (1.0, 1.0, 1.0, 1.0)),
            ("Kasindi 30-Oct two escapees local", 0.01, (0.50, 0.85, 1.00, 1.00), 0.01, (0.35, 0.70, 0.95, 1.00)),
            ("Budaka absconder (first sample negative)", 0.005, (0.70, 1.00, 1.00, 1.00), 0.0, (1.0, 1.0, 1.0, 1.0)),
        ],
        "Burundi": [
            ("Bujumbura death of 5 Nov, body intercepted at Kavimvira 10 Nov", 0.005, (0.80, 1.00, 1.00, 1.00), 0.0, (1.0, 1.0, 1.0, 1.0)),
        ],
    },
    # ---- Underreporting -------------------------------------------------------
    # Signals are (median reporting rate, logit sd) pairs, combined by
    # precision weighting on the logit scale, then widened by UR_EXTRA_SD to
    # reflect shared blind spots.
    UR_SIGNALS_CASES=[
        # epiforecasts joint model, confirmed-pipeline ascertainment
        # p_drc_national 30 % 0.512-0.624, 90 % 0.369-0.815 (results build of
        # 17 Nov, data cut SitRep 184 / 14 Nov; cumulative infections 30 %
        # 20,992-25,196, 90 % 16,144-34,406 against 11,376 confirmed, i.e.
        # 1.4-3.0x).  0.58 -> 0.57.
        ("epiforecasts p_drc", 0.57, 0.50),
        # epiforecasts onset-triangle "median modelled onset ascertainment"
        # 30 % 0.364-0.439 (same build; the onset fit now converges, R-hat
        # 1.046, so the sd is tightened 0.55 -> 0.50); 0.40 kept
        ("epiforecasts onset-triangle ascertainment", 0.40, 0.50),
        # MoH officials, 13 Oct (AP): confirmed cases "only about a third of
        # all cases"; no newer statement
        ("MoH 'confirmed = one third of all cases'", 0.35, 0.60),
        # Chain visibility: Africa CDC DG (15 Nov): "over 80 % of new cases
        # emerge outside contact lists" (benchmark >= 95 %); MSF (12 Nov): in
        # Ituri only 9 % of its patients were previously listed contacts, in
        # Beni ~3/4 of patients infected in a health facility; WHO DG (11
        # Nov): > 1,000 contacts lost and 3 confirmed cases unaccounted for
        # after Cantine-Aloya; national contact follow-up recovered 79.7 % ->
        # 85.1 % (15 Nov) but Nord-Kivu 76.7 %, Tshopo 56-88 %, Bas-Uele 0
        # contacts; 59 % of the week's stated deaths were swab-positive
        # community deaths and ~32 % of stated cases post-mortem
        # confirmations.  0.35 -> 0.34.
        ("chain visibility (known-contact share)", 0.34, 0.60),
        # Alert cascade: INSP SE41 table: 61.2 % of validated alerts tested
        # (3,301 / 5,394, 28 Sep - 18 Oct; MMWR had 72 % for Jul-Aug) x share
        # of true cases that raise an alert at all (~0.75); week 46: the
        # Butembo / Katwa / Musienene strike (from 12 Nov; full stoppage from
        # 16 Nov) stops sampling at the transit centres, Lwemba's facilities
        # suspended consultations and lab from 16 Nov, the Durba / Watsa
        # cluster (14 positives reported locally, 9 in the table; response
        # team stoned out of Nganya 17 Nov), Mandima's 34 living suspects of
        # 15 Nov with only 8 transferred (civil society), 70 Ituri suspects
        # not investigated on 9 Nov, alerts notified only 2,390 on 12 Nov (NK
        # 655), Nord-Kivu's 150-sample day (13 Nov), Tshopo EDS 0 on four
        # days, Bas-Uele 0 EDS, Mabalako's activities still suspended, the
        # Komanda-Yedi control points paralysed; counter-signals: samples
        # ~566/day (3,963 in the week), contacts 85.1 %, 15/15 Ituri labs
        # working, Nord-Ubangi's lab on site.  0.46 -> 0.45.
        ("alert cascade", 0.45, 0.50),
        # CFR coherence: observed confirmed CFR 48.9 %, delay-corrected 47.7 %
        # (44.3-51.3), structural 52.6 % (40.6-64.7) in the model, vs the HCW
        # cohort 28 % (Uganda-run units report CFR 15-18 %) and historical
        # BDBV 30-50 %; given death reporting ~0.8, a true CFR of 35-45 %
        # implies rr_c ~0.6-0.75.  Unchanged at 0.60.
        ("CFR coherence", 0.60, 0.50),
    ],
    UR_SIGNALS_DEATHS=[
        # epiforecasts death_ascertainment 30 % 0.876-0.912, 90 % 0.791-0.953
        # (build of 17 Nov, data cut 14 Nov; fitted on the un-harmonised
        # series, observations.toml still skips 30 Oct); 0.90 -> 0.89
        ("epiforecasts death_ascertainment", 0.89, 0.45),
        # Community-death channel: WHO DG / joint statement (15-17 Nov):
        # "two-thirds of confirmed deaths ... outside of treatment centres";
        # 142 of the week's 239 stated deaths swab-positive community deaths;
        # Ituri EDS 59-81 % done with 18-25 % swab failures (21 of 85 on 15
        # Nov), Bunia 13 of 28 postponed; Nord-Kivu 15-29 EDS postponed daily,
        # two bodies buried unsecured at Musienene; Tshopo 0 EDS on 9, 11, 12,
        # 13 Nov ("le pilier se degrade"); Bas-Uele 0 EDS all week; Mandima's
        # civil-society ledger 445 deaths vs INSP 317 at 15 Nov (CFR 70.9 %
        # vs 49.9 %), the Nord-Kivu provincial ledger 1,691 (7 Nov) vs INSP
        # 1,488 (8 Nov); INSP SE44: line-list deaths "saisie recente
        # incomplete"; UNICEF (13 Nov): 72 % of confirmed under-fives died;
        # an unswabbed or un-alerted community death is never counted (DRC
        # reports zero probable deaths).  0.64 -> 0.62.
        ("community-death capture", 0.62, 0.50),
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
    # ~0.54, matching the published model's 0.518-0.584 (30 % 0.542-0.559;
    # build 17 Nov, data cut 14 Nov — unchanged from last week).  The backlog
    # share rises 0.12 -> 0.13: the Butembo / Katwa / Musienene stoppage is
    # now inside the +1 week as a full "greve seche" (confirmations of
    # week-46 onsets in the Katwa-Butembo-Musienene cluster deferred, not
    # lost), Lwemba's facilities suspended from 16 Nov, the Durba / Watsa
    # cluster's 14 locally reported positives against 9 in the table (the
    # rest enter late if at all), Mandima's 34 living suspects with 8
    # transferred, Pawa's five escapees, the 3 unaccounted confirmed cases of
    # Cantine-Aloya, Mabalako's suspended activities, the Komanda-Yedi
    # stoppage, the Nord-Kivu provincial ledger ~70 cases above the national
    # table.
    LR_CASE_DELAY_MEAN=7.0, LR_CASE_DELAY_MEAN_SD_LOG=0.15, LR_CASE_DELAY_SHAPE=2.2,
    LR_CASE_BACKLOG_P=0.13, LR_CASE_BACKLOG_P_SD_LOG=0.5, LR_CASE_BACKLOG_MEAN=21.0,
    # Death -> confirmed-death report delay: in-care deaths next day, community
    # deaths by post-mortem swab in 1-4 d; the visible queue persists (Nord-
    # Kivu 15-29 EDS postponed daily, Ituri 14-23 postponed and 18-25 % swab
    # failures/day, Tshopo 0 EDS on four days, Bas-Uele 0) and the Ituri
    # harmonisation showed that CTE deaths of confirmed patients can sit for
    # weeks "en cours de ventilation" (493 still unallocated, now footnoted
    # as such) before entering a zone's table; the Lubunga +2 / -2 of 15-16
    # Nov shows deaths being booked and withdrawn; Mandima's ledger runs +128
    # above INSP -> backlog p 0.12 -> 0.13, backlog mean 21 d kept.  (The
    # harmonisation's +314 are deaths of earlier cohorts; for the week-46
    # cohort the same channel is the backlog component.)
    LR_DEATH_DELAY_MEAN=3.3, LR_DEATH_DELAY_MEAN_SD_LOG=0.20, LR_DEATH_DELAY_SHAPE=1.6,
    LR_DEATH_BACKLOG_P=0.13, LR_DEATH_BACKLOG_P_SD_LOG=0.5, LR_DEATH_BACKLOG_MEAN=21.0,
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
        if nb in P["EXPOSURES"]:
            # exposures already realised before the cutoff (P["EXPOSURES"][nb]):
            # independent of the DRC path.  A neighbour-confirmed secondary case
            # counts for imported_case (any origin) too.
            for _name, p_i, cum_i, p_l, cum_l in P["EXPOSURES"][nb]:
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
    for tw2 in (3, 4, 5, 6, 7, 8, 9):
        x2 = np.arange(tw2) - (tw2 - 1) / 2.0
        D["slopes_by_window"][tw2] = round(float((x2 * (np.log(wc[-tw2:]) - np.log(wc[-tw2:]).mean())).sum()
                                                 / (x2 * x2).sum()), 4)
    D["log_step_sd"] = float(np.std(np.diff(np.log(wc[1:]))))   # weeks 31.. (wk30 -> wk31 excluded: wk30 is the
                                                                 # corrected WHO-batch week)
    # border-belt share of national incidence, wk45 -> wk46 (reasoning file)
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


# +1 weekly-new cases: realised vs forecast median, runs 07-28 .. 11-11 (wk31..wk46)
TRACK_RECORD = [(540, 770), (579, 535), (640, 530), (563, 729), (516, 610), (586, 498), (572, 594),
                (475, 597), (383, 455), (487, 354), (463, 452), (486, 470), (508, 480), (472, 504), (458, 483),
                (442, 443)]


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
    print("border-belt share of national incidence wk45 -> wk46:",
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
