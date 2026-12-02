#!/usr/bin/env python3
"""
BDBV (Bundibugyo virus disease) 2026 DRC outbreak — forecast run 2026-12-02.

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
                     week-48 onset / death cohort

Every judgment call is a named parameter in the PARAMS block below, with the
evidence it rests on in the adjacent comment and in
reasoning/2026-12-02_all-forecast-full.md.  No forecast value is typed in:
everything is produced by the code from DATA + PARAMS.

Run:  python3 reasoning/code/forecast_2026-12-02.py        (writes the five CSVs)
      python3 reasoning/code/forecast_2026-12-02.py --check (also runs self-checks)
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
FORECAST_DATE = dt.date(2026, 12, 2)          # Wednesday, ISO week 49
ANCHOR_DATE = dt.date(2026, 11, 29)           # Sunday, end of epi week 48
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
SEED = 20261202
N_PATHS = 40000

# =============================================================================
# 1. DATA  (all reported confirmed counts; sources in the reasoning file)
# =============================================================================
# Daily cumulative confirmed cases / deaths, INSP SitReps (report-date basis),
# keyed on the PDF's own "Date de rapportage".  Sources: INSP SitReps
# N-0108..N-0199 (URLs in the reasoning file).  Cross-checks for 21-29 Nov are
# listed in the reasoning file (epiforecasts observations.toml as of 29 Nov,
# sourced from INRB-UMIE BDBV2026-Data, identical on every day 21-29 Nov;
# ECDC 26 Nov = N-0194; US CDC 1 Dec = N-0199; WHO 27 Nov = N-0194).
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
    ("2026-11-16", 11504, 5630, "N-0186"),  # uploaded 2026-11-17T19:12Z; 72 (NK 36 [Beni 11, Oicha 10, Mutwanga 10], It 30
                                            # [Mangala 10 re-sample positives], HU 6) / 39 STATED but the cumulative rises
                                            # only +37: Tshopo deaths revised 35 -> 33 (Lubunga 2 -> 0, footnote dropped)
    ("2026-11-17", 11613, 5678, "N-0187"),  # uploaded 2026-11-19T12:29Z; 109 (NK 71 [Beni 30], It 35, HU 2, Tsh 1) / 48
                                            # (34 community + 14 CTE); NK lab 79 positives of 283 (26 of 71 post-mortem
                                            # swabs positive: Beni 14/30, Mutwanga 5/10, Oicha 3/7); 668 samples, 16.3 %;
                                            # the highest day since 25 Oct; no backlog note in the SitRep
    ("2026-11-18", 11680, 5715, "N-0188"),  # uploaded 2026-11-19T15:18Z (VF-2 of 20 Nov byte-identical); 67 (It 33, NK 28,
                                            # HU 6) / 37 (24 + 13); 643 samples, 10.4 %; contacts 79.2 %
    ("2026-11-19", 11723, 5752, "N-0189"),  # uploaded 2026-11-21T09:11Z; 43 (It 26, NK 16, HU 1) / 37 (22 + 15); 753
                                            # samples, 5.7 % positivity (the lowest of the outbreak's plateau); Ituri
                                            # zone-level 24-h columns printed blank, zone cumulatives step +26 / +13
    ("2026-11-20", 11762, 5775, "N-0190"),  # uploaded 2026-11-22T09:31Z; 39 (It 23, NK 15, HU 1) / 23 (17 + 6); 625
                                            # samples, 6.2 %; the lowest day since 7 Nov (41); contacts 81.2 %
    ("2026-11-21", 11821, 5810, "N-0191"),  # uploaded 2026-11-24T23:01Z (batch with N-0192/193); 59 (NK 32, It 24, HU 3)
                                            # / 35 (23 + 12); 752 samples, 7.8 %; Bafwasende (Tshopo) response suspended
    ("2026-11-22", 11886, 5832, "N-0192"),  # uploaded 2026-11-24T23:06Z; ANCHOR (observed, no imputation); 65 (NK 29,
                                            # It 28, HU 8 [Pawa 8]) / 22 (18 + 4); 310 samples (17.1 %); contacts 75.7 %
                                            # (NK 71.6, HU 72.3, It 80.5); NEW ZONE Kibirizi (Rutshuru, Nord-Kivu): a
                                            # swab-positive community death at Kanyabayonga -> 69 zones / 249 areas;
                                            # Haut-Uele: 4 patients escaped (Pawa, Wamba, a Watsa suspect); 2 clandestine
                                            # corpses intercepted in Ituri (Nizi / Iga-Barriere, Dele / Rwampara)
    ("2026-11-23", 11955, 5867, "N-0193"),  # uploaded 2026-11-24T23:11Z; 69 (It 34, NK 34, HU 1) / 35 (22 + 13);
                                            # 505 samples (13.6 %); NK lab: 89 results "non ventiles"; "patients en
                                            # isolement" 2,124 -> 1,161 unexplained; Ariwara +1 (first since October)
    ("2026-11-24", 12021, 5904, "N-0194"),  # uploaded 2026-11-26T00:25Z; 66 (NK 31, It 26, HU 7, Tsh 2) / 37 (18 + 19);
                                            # 514 samples (12.4 %); contacts 85.1 %; Nizi lab disrupted (insecurity);
                                            # Tchomia EDS strike; PoC Avakubi non-functional; Ariwara +2
    ("2026-11-25", 12089, 5943, "N-0195"),  # uploaded 2026-11-27T06:04Z; 68 (NK 36, It 20, HU 9, Tsh 3) / 39 (25 + 14);
                                            # 369 samples (13.5 %); contacts 82.1 %; Nizi and Lita labs suspended
                                            # (security); PoC Butuhe non-functional; Watsa +4 (12 -> 16)
    ("2026-11-26", 12176, 5978, "N-0196"),  # uploaded 2026-11-27T19:25Z; 87 (NK 54 [Beni 28, Mutwanga 13], It 27, HU 3,
                                            # Tsh 3) / 35 (25 + 10); 750 samples (10.9 %); contacts 79.2 %; Ituri: 73
                                            # death samples' results "ventilation ... reste a preciser"; the highest
                                            # day since 17 Nov (109)
    ("2026-11-27", 12254, 6025, "N-0197"),  # uploaded 2026-11-29T11:32Z; 78 (NK 43 [Beni 21], It 32, HU 3) / 47 (32 + 15,
                                            # the week's death peak; NK 30); 566 samples (12.1 %); contacts 77.6 %;
                                            # Ituri 65 results pending; PoC Avakubi and Iga-Barriere halted (insecurity);
                                            # body-bag refusals Musienene / Mutwanga / Kalunguta; Aru +1
    ("2026-11-28", 12318, 6056, "N-0198"),  # uploaded 2026-11-30T18:45Z (~1 day late, batch with N-0199); 64 (It 30, NK 26,
                                            # HU 7, Tsh 1) / 31 (21 + 10); 546 samples (11.7 %); contacts 74.4 %; alert
                                            # table covers only 6 provinces (Nord-Kivu missing); Mutwanga +5 CTE deaths;
                                            # Nord-Ubangi: 1 blood sample positive on "Radi-one", NOT entered in the
                                            # cumulative (Nord-Ubangi stays 10 / 1) -- a pending confirmation
    ("2026-11-29", 12366, 6082, "N-0199"),  # uploaded 2026-11-30T18:53Z (newest asset on insp.cd at the cutoff; N-0200 of
                                            # 30 Nov not uploaded at 2026-12-02 00:12 UTC); ANCHOR (observed, no
                                            # imputation); 48 (NK 31, It 16, Tsh 1, HU 0) / 26 (14 + 12); 419 samples
                                            # (11.4 %), the week's lowest day; contacts 77.8 % (NK 71.5, It 83.5, HU
                                            # 84.1); "Aucune nouvelle zone" (69/178 all week); A ventiler 493 unchanged;
                                            # Ngongolyo health centre (Beni) arson attempt; PoC Avakubi, Iga-Barriere,
                                            # Butuhe paralysed by insecurity; field-worker bonus arrears
]
DAILY = {dt.date.fromisoformat(d): (c, m, s) for d, c, m, s in DAILY_ROWS}

# Weekly-new confirmed (Sunday-ending weeks).  Weeks to 13 Sep are the
# de-contaminated series carried by the previous runs' corrections register
# (raw values differ where WHO reconciliation batches or silent retrospective
# additions were stripped: wk30 raw 839/470, wk32 deaths raw 304, wk33 deaths
# raw 367).  Weeks 38-46 are computed from the daily tables of earlier runs;
# week 47 is computed from DAILY below.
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
    dt.date(2026, 11, 15): (442, 239),     # cumulative basis; the seven stated 24-h counts sum to exactly 442 / 239
    dt.date(2026, 11, 22): (454, 239),     # cumulative basis; the seven stated 24-h case counts sum to exactly 454;
                                           # stated deaths 241 = 239 + the 2 Lubunga deaths withdrawn on 16 Nov
}
WEEKS_FROM_DAILY = [dt.date(2026, 11, 29)]  # week 48 = cum(29 Nov) - 11,886 / cum(29 Nov) - 5,832  (FILLED FROM DAILY)
                                            # (the seven stated 24-h case counts N-0186..N-0192 sum to exactly 454;
                                            # the stated deaths sum to 241 = 239 + the 2 Lubunga deaths withdrawn on
                                            # 16 Nov; every daily step reconciles nationally, per province and per zone)

# Observed days INSIDE the +1 window: NONE this run.  N-0200 (Mon 30 Nov) was
# not uploaded at the cutoff (2026-12-02 00:12 UTC: the media and posts APIs
# list N-0199 as the newest item; the guessed file names 404), so the whole
# +1 week is simulated.  (date, cases, deaths)
OBSERVED_IN_WINDOW = []

# Anchor imputation machinery (kept for runs whose anchor Sunday is unpublished).
# This run's anchor Sunday (29 Nov, N-0199) IS published, so IMPUTE_ANCHOR is
# False and ANCHOR_OVERRIDE is None; OBSERVED_IN_WINDOW is empty, so the
# remaining-share factors are 1.0 (the day-of-week profile is only printed).
IMPUTE_ANCHOR = False
IMPUTE_SHADE = 1.0
ANCHOR_OVERRIDE = None
# Data notes for week 48 (23-29 Nov, SitReps N-0193..N-0199).  (i) No
# publication gap: every SitRep of the week exists (N-0172 of 2 Nov is still the
# only unpublished SitRep); N-0198 and N-0199 were uploaded eight minutes
# apart on the evening of 30 Nov (N-0198 ~1 day late); publication lag 1.0-1.9
# days.  (ii) Every daily step reconciles with the stated 24-hour count
# nationally, per province AND per health zone, for cases and deaths, on all
# seven days: week 48 = 12,366 - 11,886 = 480 cases = 69+66+68+87+78+64+48 and
# 6,082 - 5,832 = 250 deaths = 35+37+39+35+47+31+26 (community swab-positive
# 157 = 63 %, CTE 93).  No silent revision, no seam, no harmonisation, no new
# zone ("Aucune nouvelle zone de sante" on every day; 69/178 zones, 249/3,104
# areas).  (iii) The Ituri death harmonisation of N-0169 (+314 net, reverted
# in N-0170) was NOT re-applied in any of N-0194..N-0199 (thirty reports on
# the old series now): Ituri deaths rose 3,832 -> 3,904 in step with the
# stated daily deaths, national CFR 49.1-49.2 %, the 493 "A ventiler" CTE
# deaths unchanged in every Tableau 2 (footnoted "en cours de ventilation",
# CFR cell "NA").  (iv) N-0198's Nord-Ubangi lab line reports one blood
# sample positive on "Radi-one" that is NOT in the cumulative (Nord-Ubangi
# stays 10 / 1 through N-0199): a pending confirmation / possible +1 entry
# inside the +1 window (DATA_NOTE_NORD_UBANGI).  (v) Ituri's lab lines carry
# 73 death-sample results "ventilation ... reste a preciser" (26 Nov) and 65
# results pending (27 Nov); Nord-Kivu's 89 "non ventiles" of 23 Nov were
# never explained; N-0198's alert table omits Nord-Kivu.  (vi) The week's
# shape is mid-week-heavy (87 on Thursday, 48 on Sunday); the Sunday is the
# lowest day of the week but the week sums to 480, the highest since week 43.
DATA_NOTE_N0172 = ("N-0172 (2 Nov) never published; implied 74 / 38 by subtraction from N-0173", 74, 38)
DATA_NOTE_ITURI_HARMONISATION = ("N-0169: Ituri deaths 3,436 -> 3,769 (+333 incl. 19 stated), reverted in N-0170, "
                                 "not re-applied through N-0199 (29 Nov); 'A ventiler' 493 unchanged", +314, 5372)
DATA_NOTE_LUBUNGA = ("N-0185: Lubunga 1 case / 2 deaths '**En cours d'harmonisation'; N-0186 reverts to 1 / 0: "
                     "Tshopo deaths 35 -> 33, stated 39 vs cumulative +37 on 16 Nov; wk47 deaths 239 vs 241 stated", -2, 5593)
DATA_NOTE_KIBIRIZI = ("N-0192: new health zone Kibirizi (Rutshuru territory, Nord-Kivu), a swab-positive community "
                      "death at the CEPROMI centre, Kanyabayonga, 22 Nov -> 69 zones; no further case through 29 Nov", 1, 1)
DATA_NOTE_NORD_UBANGI = ("N-0198 (28 Nov): Nord-Ubangi lab line 'resultat positif sur Radi-one' for one blood sample, "
                         "not entered in the cumulative (10 / 1 unchanged through N-0199)", 1, 0)
DOW_PROFILE_WEEKS = [dt.date(2026, 10, 25), dt.date(2026, 11, 1), dt.date(2026, 11, 8),
                     dt.date(2026, 11, 15), dt.date(2026, 11, 22), dt.date(2026, 11, 29)]

# Provincial cumulative confirmed cases / deaths at 29 Nov (INSP N-0199 Tableau 1)
# and provincial weekly-new cases for the Sunday-ending weeks 45..48 (INSP daily
# provincial tables, Tableau 1/2 of N-0171..N-0199; week 48 = 23-29 Nov, seven
# published days, cumulative basis).  Used for the border-relevance shares in
# Spillover.
PROVINCE_CUM_29NOV = {              # INSP N-0199 Tableau 1 (cases, deaths), un-harmonised death series
    "Ituri": (8265, 3904), "Nord-Kivu": (3371, 1891), "Haut-Uele": (583, 245),
    "Tshopo": (119, 35), "Bas-Uele": (13, 4), "Sud-Kivu": (3, 1), "Sud-Ubangi": (2, 1),
    "Nord-Ubangi": (10, 1),         # Wapinda 6 + Yakoma 4 (one Radi-one positive of 28 Nov not entered)
}
PROVINCE_WEEKLY_CASES = {           # wk45, wk46, wk47, wk48 (Sunday-ending); wk48 daily 23..29 Nov:
    "Ituri": [223, 227, 199, 185],      # 34, 26, 20, 27, 32, 30, 16  (Bunia 53, Mandima 43, Rwampara 24, Lita 17)
    "Nord-Kivu": [202, 169, 227, 255],  # 34, 31, 36, 54, 43, 26, 31  (Beni 113, Mabalako 27, Oicha 26, Mutwanga 22)
    "Haut-Uele": [24, 35, 27, 30],      # 1, 7, 9, 3, 3, 7, 0  (Pawa 10, Watsa 8, Wamba 7, Boma Mangbetu 4)
    "Tshopo": [6, 10, 1, 10],           # 0, 2, 3, 3, 0, 1, 1  (Makiso-Kisangani 8, Kabondo 2)
    "Bas-Uele": [0, 0, 0, 0],
    "Sud-Kivu": [0, 0, 0, 0], "Sud-Ubangi": [0, 0, 0, 0],
    "Nord-Ubangi": [3, 1, 0, 0],        # 57 days without a confirmed case at 29 Nov (one pending positive, 28 Nov)
}
# Health zones adjoining a neighbour's border ("border belt"): weekly-new
# confirmed cases in wk47 and wk48 (INSP Tableau 2 deltas, cumulative basis).
# Used for SPILL_PROXIMITY (Spillover): the belt's share of national incidence
# is what changed, not the provincial mix.
BORDER_BELT_WEEKLY = {
    "Uganda": {"Mutwanga": (28, 22), "Aru": (1, 1), "Mahagi": (0, 0), "Ariwara": (0, 3),
               "Tchomia": (0, 0)},                         # Kasindi/Mpondwe; West Nile; Lake Albert
                                                           # (Ariwara +3 on 23-24 Nov after 97 silent days)
    "South Sudan": {"Aru": (1, 1), "Dungu": (0, 0), "Watsa": (3, 8)},   # Watsa 12 -> 20 (Durba / Doko, Kibali belt)
    "Central African Republic": {"Wapinda": (0, 0), "Dakwa": (0, 0), "Yakoma": (0, 0),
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
    # weeks (most recent first).  Week 48 (480 on the cumulative basis, the
    # difference of two observed Sundays; the seven stated 24-hour case counts
    # sum to exactly 480) and week 47 (454).  Week 48's days were 69, 66, 68,
    # 87, 78, 64, 48: no stoppage day and no unpublished day, a mid-week peak
    # (Nord-Kivu 54 on the Thursday with Beni 28 and Mutwanga 13) and the
    # week's lowest day on the Sunday.  The blend 0.7/0.3 -> 472.2 cases,
    # 246.7 deaths; the last three weeks' mean is 459, the eleven-week mean
    # 464, the seven-day run-rate 68.6/day = 480/week.  The same weights
    # apply to deaths (250 / 239).
    LEVEL_WEIGHTS=(0.7, 0.3),
    # Prior on the current weekly log-growth rate g0: centred on a shrunk
    # estimate of the recent trend with sd G0_SD.  The trend is the ordinary
    # least-squares slope of log(weekly cases) over the last TREND_WEEKS weeks.
    # TREND_WEEKS is 11 this run, i.e. the whole plateau since the series left
    # the 570-590 level (475, 383, 487, 463, 486, 508, 472, 458, 442, 454, 480).
    # The rule (unchanged): the window is the current regime, never shorter
    # than the regime's lowest point plus its rebound.  The eleven-week slope
    # is +0.004/week (ten-week +0.006, 5-week +0.003, 6-8-week -0.006 to
    # -0.012, 3-week +0.041, 4-week +0.017): the last two steps (+2.7 %,
    # +5.7 %) lift the short windows, the week-39 trough keeps the long one
    # near zero.  SHRINK_TREND 0.5: the no-change null has beaten eight of
    # eighteen directional calls in this series.  G0_SD 0.13: the sd of the
    # weekly log step over weeks 31-48 is 0.112.
    TREND_WEEKS=11,
    SHRINK_TREND=0.5,
    G0_SD=0.13,
    # Weekly innovation sd of the growth rate (random walk) and mean reversion
    # of g toward G_LONGRUN with coefficient PHI per week.  G_LONGRUN stays at
    # 0.0.  The rule that set it to -0.01 after three consecutive declines
    # (run 11-18) and back to 0 when the run ended (11-25) is applied
    # symmetrically: two consecutive rises (+2.7 %, +5.7 %, both inside one
    # noise sd of 0.112) do not earn a positive attractor.  What argues for a
    # lean up: Nord-Kivu 169 -> 227 -> 255 (Beni 105 -> 113 at 64 % CFR,
    # Mabalako 7 -> 27, Musienene 7 -> 14, Kalunguta 7 -> 10, Kyondo 5 -> 8;
    # WHO via UN News 30 Nov: Nord-Kivu "les cas et les deces progressent
    # rapidement depuis plusieurs semaines"), the first week in which
    # Nord-Kivu out-reports Ituri (52 % / 41 % of the last two weeks), SE46's
    # EpiEstim Katwa 1.32 (3/3 weeks > 1), Nizi 1.24, Mangala 1.18 (data to 21
    # Nov), the published model's zone P(R > 1) Katwa 56 %, Oicha 44 %,
    # Rwampara 40 %, Bunia 38 %, Beni 36 % (build 1 Dec, data to 24 Nov),
    # ~50,000 displaced in Djugu and thousands in southern Lubero into host
    # families, Tshopo 1 -> 10, Watsa 3 -> 8, > 85 % of new cases outside
    # contact lists (AP 30 Nov), Nord-Kivu contacts 68-77 %, the Ngongolyo
    # arson attempt and the Kitobindo shots, MSF: "l'ampleur reelle ...
    # probablement sous-estimee", a quarter of patients under five.  What
    # argues for a lean down: the published model keeps Rt 30 % 0.90-1.05,
    # 60 % 0.83-1.15, 90 % 0.68-1.37 and growth -0.007 to +0.003/day (30 %) on
    # data to 24 Nov, with its one-week forecast at 493 (357-673) for the
    # week to 1 Dec -- a flat call; Ituri 227 -> 199 -> 185 (Mangala 18 -> 3,
    # Nizi 18 -> 11, Mambasa 17 -> 10, Bunia 59 -> 53, Mandima 50 -> 43), SE46
    # Beni 0.92 / Mandima 0.92 / Rwampara 0.74 / Bunia 0.71 declining, the
    # model's Ituri R 0.59-1.32 centred below 1; positivity drifting 13.6 ->
    # 11.4 % through the week on 369-750 samples/day; Nord-Ubangi 0 for a
    # second week, Sud-Ubangi 57 days clean, Haut-Uele's Pawa / Wamba easing;
    # the Nord-Kivu governor's funeral / wake ban (26 Nov) and Ervebo rings
    # at 6,800; Butembo / Katwa staff back at work.  The two sides balance:
    # the attractor is 0 and the lean of the central path comes only from the
    # shrunk prior (+0.002).  PHI 0.7 and the innovation sd 0.10 unchanged.
    G_INNOV_SD=0.10,
    PHI=0.70,
    G_LONGRUN=0.0,
    # Negative-binomial overdispersion of weekly counts around the path mean
    # (size parameter).  Daily counts ranged 48-87 in week 48 and 39-109 in
    # week 47; the weekly log steps of the last four weeks are -0.04, -0.04,
    # +0.03, +0.06 (CV ~0.11 at 470/week with size 80; the within-week
    # lumpiness is absorbed by the weekly aggregate).  Deaths: the weekly log
    # steps are -0.05, +0.05, 0.00, +0.04 and the death/case ratio ran 0.49 ->
    # 0.53 -> 0.53 -> 0.53 -> size 50 kept.
    NB_SIZE_CASES=80.0,
    NB_SIZE_DEATHS=50.0,
    # Reporting-shock mixture: each week, with prob P_SHOCK the reported count
    # is multiplied by a lognormal factor with sd SHOCK_SD (backlog dumps or
    # data-validation suppressions: 22 Jul WHO batch, 22 Aug incomplete day,
    # 26 Sep Mandima dump, 3 Oct unpublished day (102), the 40 / 97 pair of
    # 17-18 Oct, the -1 seam of 12 Oct, the -10 Beni revision of 21 Oct, the
    # 88 / 96 pair of 24-25 Oct, the +3 silent Yakoma entry of 28 Oct, the
    # 30-31 Oct death harmonisation/reversion, the never-published 2 Nov, the
    # 41 of 7 Nov, the Nord-Kivu 7 of 13 Nov (150 samples), the Lubunga
    # +2 / -2 of 15-16 Nov, the 109 / 43 / 39 sequence of 17-20 Nov with its
    # three-SitRep batch release, and this week's 87 / 48 pair).  Kept at
    # 0.20: the +1/+2 windows carry named one-off events of last week's size
    # -- on the suppressing side the Djugu displacement (~50,000 since 19 Nov,
    # ~4,000 from Nizi into Bunia; PoC Iga-Barriere and Avakubi down all
    # week, Nizi and Lita labs out 25-27 Nov, the WHO team still out of
    # Mongbwalu, the Mongbwalu CTE handed from MSF to the Ministry on 30 Nov),
    # Haut-Uele's 3 of 13 labs and 65-73 pending Ituri results, Bafwasende
    # and Lwemba suspended, the Isiro stoppage of unknown status, Bas-Uele's
    # 52 % non-conformant samples and zero EDS, the Ngongolyo vandalism and
    # the Kitobindo shots (teams withdraw after such incidents), the N-0198
    # alert table missing Nord-Kivu, bonus arrears "dans plusieurs
    # provinces"; on the raising side the Nord-Kivu governor's 26 Nov ban on
    # wakes with EDS-only burials (more swabbed bodies; post-mortem
    # positivity 32-34 %), the pending Nord-Ubangi "Radi-one" positive, the
    # Nord-Kivu provincial ledger at +97 cases / +182 deaths above the national
    # table (26 Nov) and the Beni-zone ledger at +21 / +53 (any reconciliation
    # is a step up), Ituri's free-care policy in 14 zones from 28 Nov, the 80
    # EIR workers for Aru / Mahagi, Kibirizi's untraced contacts.  Symmetric
    # by design.  The DEATH-SPECIFIC revision risk (the Ituri harmonisation or
    # an equivalent provincial reconciliation) is carried separately by
    # DEATH_REVISION_* below.
    P_SHOCK=0.20,
    SHOCK_SD=0.22,
    # ---- Deaths: reported deaths = lagged cases x death-to-case ratio --------
    # Ratio of reported new deaths to reported new cases (same week + previous
    # week mix); centred on the recent mean with logit-normal uncertainty.
    DCR_LAG_WEIGHT=0.35,         # weight on previous week's cases
    DCR_MEAN=None,               # filled from data (recent 4-week mean: 0.522)
    DCR_SD_LOGIT=0.15,           # between-week sd of the ratio (logit scale); weekly
                                 # ratios ran 0.49-0.53 over the last four weeks
                                 # (0.493, 0.534, 0.531, 0.531)
    DCR_DRIFT_PER_WEEK=0.0,      # no drift: week 48's ratio (0.53) equals weeks
                                 # 46-47's; Nord-Kivu (CFR 56.1 %) at 53 % of new
                                 # cases with 151 deaths on 255 cases pulls the
                                 # ratio up, Ituri's 89 on 185 and the community
                                 # share at 63 % (64 %) pull it down; the published
                                 # model's delay-corrected confirmed CFR is 44.5-51.0 %
                                 # (90 %) on the un-harmonised series (naive 49.2 %)
    # ---- Deaths: Ituri harmonisation / provincial reconciliation risk ---------
    # INSP N-0169 (30 Oct) applied a +314 net Ituri death "harmonisation"
    # (3,436 -> 3,769 incl. 19 stated; national 5,372) and N-0170 (31 Oct)
    # silently reverted it.  Since then THIRTY further SitReps (N-0171,
    # N-0173..N-0199, 1-29 Nov) have stayed on the old series (Ituri deaths
    # 3,492 -> 3,904 in step with the stated daily deaths; national CFR
    # 48.7-49.2 % every day; the 493 "A ventiler" CTE deaths unallocated in
    # every Tableau 2, footnoted "en cours de ventilation" with the CFR cell
    # "NA"), INSP's weekly SE43-SE46 products are on the reverted series and
    # SE46 states that the 493 are excluded from its provincial table, WHO's
    # 27 Nov statement ("over 12,000 cases and 5,900 deaths ... as of 24
    # November"), ECDC (26 Nov) and US CDC (1 Dec) print the reverted series,
    # ECDC keeps only "data ... under continuous review and harmonisation",
    # and no DRC official has explained, re-applied or withdrawn it.  The
    # reconciliation channels of the same kind stay open and have widened:
    # the Nord-Kivu provincial coordination's ledger (ACP, 27 Nov) prints
    # 3,368 cases / 2,012 deaths at 26 Nov against INSP's 3,271 / 1,830 (+97
    # / +182; the gap was ~+70 / +200 at 7-8 Nov), the Beni-zone ledger read
    # by the governor (1,057 confirmed + probable / 725 deaths at 25 Nov vs
    # INSP 1,036 / 672), Mandima's civil-society ledger (445 deaths vs INSP
    # 350 at 29 Nov; not updated since 15 Nov), the Tshopo DPS (Bafwasende
    # 20 / 10 vs INSP 19 / 3), and Reuters' satellite grave counts (Bunia
    # 1,077 excess deaths vs 707 official).  The forecasts are scored on the
    # INSP cumulative series, so any such step is a jump in reported deaths
    # in the week it lands.  Cumulative probability that a step lands by the
    # end of +1..+4, lowered again from (0.04, 0.07, 0.10, 0.12) after a third
    # week in which the +1 hazard did not realise (hazard 0.03, 0.03, 0.02,
    # 0.02); the size distribution is unchanged (a provincial step of 130-450
    # or the 314):
    DEATH_REVISION_P_CUM=(0.03, 0.06, 0.08, 0.10),
    DEATH_REVISION_SIZE=314.0,   # ECDC's figure; N-0169 Tableau 1 implies 3,769 - 3,436 - 19 = 314
    DEATH_REVISION_SIZE_SD_LOG=0.30,  # a Mandima-type (+95) or Nord-Kivu-type (+182)
                                      # reconciliation is as plausible a landing as
                                      # the 314 itself
    # ---- Turning points -------------------------------------------------------
    # Regime classification thresholds on log(new_+k / current level).
    TP_PLATEAU_BAND=0.15,        # |log ratio| <= band  -> "near-zero net change".
                                 # Tied to the reported series' own one-step noise:
                                 # the sd of the weekly log step over weeks 31-48
                                 # is 0.112, so a net change inside +-15 % is not
                                 # distinguishable from noise
    TP_EXCURSION_BAND=0.30,      # plateau regime only: an intermediate week counts as
                                 # an up-then-down / down-then-up excursion (-> the
                                 # 'plateau' event rather than continued_trend) only
                                 # if it left +-30 % of the current level, i.e. two
                                 # noise sds (week 40's own step was +0.24)
    TP_CURRENT_REGIME="plateau", # 475 -> 383 -> 487 -> 463 -> 486 -> 508 -> 472 -> 458
                                 # -> 442 -> 454 -> 480: eleven weeks inside 383-508,
                                 # the last four steps -3.5 %, -3.6 %, +2.7 %, +5.7 %;
                                 # the eleven-week slope is +0.004/week, the
                                 # three-week slope +0.041/week, the six-week
                                 # -0.012/week.  Two rises inside one noise sd do
                                 # not make a growth regime (the doubling time on
                                 # the eleven-week slope is ~190 weeks; on the
                                 # three-week slope ~17 weeks and on the six-week
                                 # slope a halving in ~56 weeks); the published Rt
                                 # 0.90-1.05 (30 %) is centred under 1.  The series
                                 # is a plateau with no established drift, which is
                                 # why the attractor in Numbers stays at 0.
    TP_TREND_TOL=0.35,           # (used only in the 'decline'/'growth' branches)
    # ---- Spillover ------------------------------------------------------------
    # Weekly importation hazard for neighbour i on a path:
    #   h_i(k) = BASE_HAZARD_PER_CASE * DEST_SHARE_i * PROXIMITY_i
    #            * (national weekly cases on the path)
    # BASE_HAZARD_PER_CASE: posterior mean of export events per DRC case, Gamma
    # prior from Kivu 2018-20 (2 export events / 3,470 cases) updated with the
    # export events observed in this outbreak since Uganda's last import
    # (16 Jul): 1.9 weighted events over ~10,070 cases.  No new export event
    # 23 Nov - 2 Dec: ECDC (26 Nov), UKHSA (26 Nov), US CDC (1 Dec, data to 29
    # Nov) and ebola-tracker list the same countries (DRC, Uganda 20 + 1
    # probable "no active cases", Kenya 9 / 2, Nigeria 1, France 1 medevac, UK
    # 1 medevac discharged); the WHO DG kept the PHEIC (statement 27 Nov) and
    # named no new country; WHO RRA v5 (25 Nov, data to 8 Nov): "very high"
    # DRC, "high" Kenya / Nigeria; the only suspected imported case of the
    # window -- a Kinshasa -> Bujumbura traveller flagged at Nairobi JKIA on 29
    # Nov -- tested NEGATIVE (Kenya MoH, 30 Nov; Kenya's countdown runs to 23
    # Dec, Nigeria's to ~7 Dec); South Sudan's Yei alert still has no
    # published result; Uganda, Rwanda, CAR, RoC, Burundi, Tanzania, Zambia
    # and Angola reported no suspect in the window --
    #   (1) the Kenyan resident of DRC, Beni -> Kampala (2 Oct) -> Nairobi
    #       (3 Oct), confirmed in Kenya 6 Oct, index of a nine-case Kenyan
    #       cluster whose last case was reported 19-20 Oct (weight 1.0);
    #   (2) the Nigerian case confirmed in Abuja on 20 Oct (in Kampala 16 Sep -
    #       3 Oct; one mutation from the Kenyan index; Switzerland says
    #       infected in Uganda; Uganda says eastern DRC): weight 0.5;
    #   (3) the confirmed Mutwanga (Kasindi) patient who crossed into Uganda
    #       and died there (Mutwanga MCZ, 12 Oct; Kasese "no confirmed cases or
    #       deaths", Uganda's Health Minister 26 Oct): weight 0.4.
    SPILL_PRIOR_EVENTS=2.0,
    SPILL_PRIOR_CASES=3470.0,
    SPILL_OBS_EVENTS=1.9,        # Kenya 1.0 + Nigeria 0.5 + Kasindi -> Uganda 0.4
    SPILL_OBS_CASES=10070.0,     # DRC confirmed cases 17 Jul - 29 Nov (~2,300 -> 12,366)
    # Destination share of an export event: P(the exported case is confirmed
    # in country i | an export event occurs).  Shares sum to 1 over the nine
    # neighbours plus "other" (Kenya, Nigeria, overseas medevacs...), so that
    # the base rate is the rate of export events to ANY destination, as it is
    # measured.  Uganda 0.55 (unchanged): still the only neighbour with
    # realised precedent and the staging country of both October air exports;
    # Mutwanga 22 in the week (13 on 26 Nov; Kasindi commune 95-96 confirmed
    # / 52 deaths since 14 Sep, two private centres closed on 27 Nov for
    # admitting suspects; 17 of 22 Mutwanga health areas affected), Beni 113,
    # Bulongo's Uganda-built CTE discharging its first cured (27 Nov),
    # Ariwara +3 (the Uganda / South Sudan tri-border, after 97 silent days),
    # Kibirizi (Rutshuru territory, fronting Bunagana) still at its single
    # case; shaded by the closed Bunagana / Kisoro crossings (gardens and
    # markets banned, Daily Monitor 27 Nov), the 19 Nov package (21-day
    # quarantine for returnees), Uganda's PoE screening, and the fact that
    # both October exports were confirmed outside the neighbour set.  South
    # Sudan 0.09 (unchanged): Watsa 12 -> 20 (Doko health area new since 16
    # Nov, the Kibali / Durba mining belt), Ariwara +3 and Aru +1 on the
    # Aba / Faradje axis, Pawa 10 and Wamba 7, four Haut-Uele escapees
    # unaccounted for, two corpses intercepted un-swabbed at Haut-Uele PoCs
    # (29 Nov); the Morobo (Yei) screening centre attacked and three people
    # abducted (22-23 Nov); WHO AFRO (1 Dec): Haut-Uele 6,376 alerts, 2,397
    # contacts under follow-up, "five zones preparing for potential cases".
    # CAR 0.08 (unchanged): Nord-Ubangi printed 0 for a second week (Wapinda
    # 6 / Yakoma 4), but one blood sample was positive "sur Radi-one" on 28
    # Nov without entering the cumulative, 32 suspects are hospitalised
    # (Wapinda's suspect beds at 108 %), 21 samples were pending in the zones
    # on 26 Nov, and CAR's ministry (23 Nov) complains of travellers refusing
    # controls at "port Sao" (Bangui) in the transhumance / fishing season.
    # Rwanda 0.07 (unchanged): Kibirizi / Kanyabayonga stayed at one case with
    # restricted CEPROMI access and no published contact count; the FRN -
    # Wazalendo fighting of 23-26 Nov displaced thousands toward Kirumba /
    # Kayna (the Goma corridor's northern end); Rwanda's 3,266 suspects all
    # negative, 94 % readiness.  "other" 0.10 unchanged (the JKIA negative
    # shows the air channel is watched).
    SPILL_DEST_SHARE={
        "Uganda": 0.55, "South Sudan": 0.09, "Central African Republic": 0.08,
        "Rwanda": 0.07, "Republic of the Congo": 0.04, "Burundi": 0.03,
        "Tanzania": 0.02, "Zambia": 0.01, "Angola": 0.01,
        "other": 0.10,
    },
    # Border-belt proximity multiplier on the hazard (1.0 = the base rate's
    # implicit border exposure).  The hazard is proportional to NATIONAL
    # weekly cases; this factor carries what changed inside the national
    # count: the share of incidence in zones that touch the neighbour's border
    # (BORDER_BELT_WEEKLY).  Uganda 1.4 -> 1.3: the belt fell from 6.4 % of
    # national incidence in week 47 to 5.4 % in week 48 (Mutwanga 28 -> 22,
    # Ariwara 0 -> 3, Aru 1 -> 1; Mahagi and Tchomia 0), midway between the
    # 3.4 % of week 46 (multiplier 1.3) and the 7.9 % of week 45 (1.4); the
    # Kasindi escapees of 30 Oct remain unaccounted for, Kasindi commune is
    # at 95-96 confirmed and Beni at 113 a week, against closed crossings and
    # the 19 Nov quarantine rules.  South Sudan 1.1 -> 1.2: the belt rose 0.9 %
    # -> 1.9 % (Watsa 3 -> 8, Aru 1), with Ariwara's +3, four escapees and the
    # Morobo screening-centre attack.  CAR 1.2 (unchanged): the belt is 0 for
    # a second week, held above 1 by the pending Radi-one positive, 32
    # hospitalised suspects, Wapinda's unserved cluster (local claim 7
    # confirmed / > 400 suspects, no CTE, an INRB lab requested) and the
    # ministry's port Sao complaint.  All others 1.0.
    SPILL_PROXIMITY={
        "Uganda": 1.3, "Central African Republic": 1.2, "South Sudan": 1.2,
    },
    # P(local transmission observed by +k | importation observed by +j), with a
    # one-week detection/generation lag: an importation in week j can yield a
    # reported locally acquired case from week j+1.  ONWARD_P is the per-import
    # probability of >=1 onward confirmed case within the window.  Uganda
    # 0.35 unchanged (five local cases from ~three import clusters in 2026;
    # the 19 Nov quarantine rules act on returnees, not on undetected
    # importations); the rest unchanged.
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
    # local_transmission.
    # Uganda: (d) KASINDI escapees of 30 Oct: a fifth week with no report of
    #     recapture or crossing in any Congolese or Ugandan outlet (Radio
    #     Moto's 1 Dec Mutwanga update and the 28 Nov Kasindi item are
    #     silent); only an onward chain could still surface: import 0.005 ->
    #     0.0025, local 0.005 -> 0.0025, front-loaded.
    # South Sudan: the four Haut-Uele escapees of 22 Nov (Pawa, Wamba, a
    #     Watsa community-CTE suspect), 150-250 km from the Aba / Faradje
    #     crossings, no follow-up in N-0193..N-0199 or WHO AFRO's 1 Dec
    #     Haut-Uele feature; the incubation window for the escape date runs
    #     to ~13 Dec: 0.004 -> 0.003, timing advanced (0.50, 0.85, 1.00, 1.00).
    EXPOSURES={
        "Uganda": [
            # chain-type exposures carry their probability in the LOCAL slot only:
            # a Uganda-confirmed secondary case enters imported_case through the
            # local term below, so an import-slot entry would double count it
            ("Kasindi 30-Oct two escapees import", 0.0025, (0.60, 0.90, 1.00, 1.00), 0.0, (1.0, 1.0, 1.0, 1.0)),
            ("Kasindi 30-Oct two escapees local", 0.0025, (0.60, 0.90, 1.00, 1.00), 0.0025, (0.45, 0.80, 1.00, 1.00)),
        ],
        "South Sudan": [
            ("Haut-Uele four escapees of 22 Nov (Pawa, Wamba, Watsa suspect)", 0.003, (0.50, 0.85, 1.00, 1.00), 0.0, (1.0, 1.0, 1.0, 1.0)),
        ],
    },
    # ---- Underreporting -------------------------------------------------------
    # Signals are (median reporting rate, logit sd) pairs, combined by
    # precision weighting on the logit scale, then widened by UR_EXTRA_SD to
    # reflect shared blind spots.
    UR_SIGNALS_CASES=[
        # epiforecasts joint model, confirmed-pipeline ascertainment
        # p_drc_national: the 1 Dec build (data cut 24 Nov, 12,021 confirmed)
        # prints 30 % 0.503-0.606, 60 % 0.453-0.674, 90 % 0.372-0.806 (the
        # line was retrievable again this week; last week it was read from
        # the cumulative-infection ratio as 0.54); cumulative infections 30 %
        # 22,903-27,065 against 12,021 confirmed (ratio 0.44-0.52, which
        # includes the ~5 % still pending at the cut).  0.54 -> 0.55.
        ("epiforecasts confirmed / modelled infections", 0.55, 0.50),
        # epiforecasts onset-triangle "median modelled ascertainment" 30 %
        # 0.363-0.430, 60 % 0.326-0.471, 90 % 0.272-0.548 (1 Dec build);
        # 0.40 kept, sd 0.50
        ("epiforecasts onset-triangle ascertainment", 0.40, 0.50),
        # MoH officials, 13 Oct (AP): confirmed cases "only about a third of
        # all cases"; no newer statement; MSF (25-28 Nov): the true scale is
        # "probablement sous-estimee"; ECDC (26 Nov): "likely that the
        # outbreak ... is larger than currently reported"
        ("MoH 'confirmed = one third of all cases'", 0.35, 0.60),
        # Chain visibility: AP (30 Nov) / Africa CDC: new cases "among people
        # who were not being monitored as contacts", > 85 % off-list (the
        # six-month report: 11 % of confirmed cases ever came from contact
        # lists); national follow-up 74.4-85.1 % in the week, 77.8 % at the
        # anchor, Nord-Kivu 67.8-77.0 % (71.5 % at the anchor) on an Ituri
        # denominator that oscillates 16.4k-28.0k; the Djugu displacement
        # (~50,000) scattered the Nizi / Iga-Barriere / Mongbwalu contacts;
        # Kibirizi's contacts unlisted behind restricted access; 63 % of the
        # week's stated deaths were swab-positive community deaths with
        # post-mortem positivity 32-34 % in Nord-Kivu.  0.33 -> 0.32.
        ("chain visibility (known-contact share)", 0.32, 0.60),
        # Alert cascade: INSP SE41 table: 61.2 % of validated alerts tested
        # (3,301 / 5,394, 28 Sep - 18 Oct; MMWR had 72 % for Jul-Aug) x share
        # of true cases that raise an alert at all (~0.75); week 48: Nizi and
        # Lita labs suspended 25-27 Nov, Haut-Uele 3 of 13 labs all week
        # ("23 %"), 65-73 Ituri results pending, PoC Iga-Barriere / Avakubi /
        # Butuhe down, Bafwasende and Lwemba suspended, Bas-Uele 52 % of
        # samples non-conformant and 0 EDS on death alerts, Nord-Ubangi
        # samples pending / in transit with Wapinda's beds at 108 % and no
        # lab, Watsa's community resistance to rings, two un-swabbed corpses
        # in Haut-Uele, private facilities admitting suspects in Kasindi and
        # Beni, the Ngongolyo attack; counter-signals: samples 369-750/day
        # (3,669 in the week), alerts 3,500-5,000/day, positivity drifting
        # down 13.6 -> 11.4 % (testing reaching further down the alert list),
        # Ituri labs back to 15/15 on 28 Nov, free care in 14 Ituri zones
        # from 28 Nov, the Nord-Kivu funeral ban.  0.44 -> 0.43.
        ("alert cascade", 0.43, 0.50),
        # CFR coherence: observed confirmed CFR 49.2 %, delay-corrected 44.5-
        # 51.0 % (90 %), structural 30 % 0.49-0.54 (90 % 0.41-0.63) in the
        # model, vs the HCW cohort 28 % (Uganda-run units report CFR 15-18 %)
        # and historical BDBV 30-50 %; given death reporting ~0.73, a true CFR
        # of 35-45 % implies rr_c ~0.6-0.7.  Unchanged at 0.60.
        ("CFR coherence", 0.60, 0.50),
    ],
    UR_SIGNALS_DEATHS=[
        # epiforecasts death_ascertainment 30 % 0.878-0.916, 60 % 0.853-0.931,
        # 90 % 0.795-0.953 (1 Dec build, data cut 24 Nov; fitted on the
        # un-harmonised series); 0.89 kept
        ("epiforecasts death_ascertainment", 0.89, 0.45),
        # Community-death channel: 157 of the week's 250 stated deaths (63 %)
        # swab-positive community deaths; Ituri EDS failures 17 of 74 (23 %,
        # 25 Nov) and 18 of 81 (22 %, 27 Nov) with 14 deferred on two days;
        # Nord-Kivu body-bag refusals at Musienene / Mutwanga / Kalunguta,
        # one body un-swabbed and unsecured (29 Nov), two un-swabbed at
        # Mutwanga / Vuhovi (23 Nov), EDS teams needing escorts at Beni's
        # Bundji cemetery; Haut-Uele two corpses "non swabes ni securises"
        # (29 Nov) and swab refusals; Bas-Uele 0 EDS on 5 death alerts over
        # two days ("faible remontee des alertes de deces communautaires");
        # Mandima's civil-society ledger 445 deaths vs INSP 350; the
        # Nord-Kivu ledger +182 deaths; counter: the Nord-Kivu governor's ban
        # on wakes with EDS-only burials (26 Nov), Nord-Kivu 89-92 EDS a day
        # on 94-122 alerts; an unswabbed or un-alerted community death is
        # never counted (DRC reports zero probable deaths).  0.60 -> 0.59.
        ("community-death capture", 0.59, 0.50),
        # Reuters satellite grave-count analysis (23 Nov; restated 29 Nov):
        # Bunia > 580 excess deaths by late June (7x the official toll then),
        # ~950 by September (2x) and 1,077 by early November against 707
        # official (> 50 % above); Mongbwalu's main cemetery 25 % above the
        # official toll by August; WHO (Le Polain): "evidence that a
        # proportion of cases and deaths were never detected"; Muyembe
        # (Reuters, ~24 Nov): the early gap was "logical" given late
        # detection.  Excess all-cause deaths include indirect and non-Ebola
        # deaths and Bunia is the worst-hit town, so the implied
        # confirmed-death capture (~0.5-0.7 in Bunia) is read as 0.55
        # nationally with a wide sd.  No new analysis this week.
        ("excess-grave satellite analysis (Bunia / Mongbwalu)", 0.55, 0.60),
        # CFR coherence: rr_d = rr_c x observed CFR / true CFR with rr_c ~0.45
        # and true CFR 35-45 %
        ("CFR coherence", 0.68, 0.60),
    ],
    UR_EXTRA_SD=0.35,            # shared blind spots of all surveillance-derived signals
    # ---- Late reporting -------------------------------------------------------
    # Onset -> confirmed-report delay for eventually-reported cases: gamma with
    # uncertain mean (lognormal) and shape; plus a slow "backlog" component.
    # Mean 7.0 d (shape 2.2), mixed with the backlog component below, gives an
    # overall share of eventual reports arriving within 7 days of onset of
    # ~0.53-0.54, matching the published model's 0.518-0.584 (30 % 0.543-0.560;
    # build 1 Dec, data cut 24 Nov -- unchanged for the fourth week); WHO AFRO
    # SitRep 27 (DHIS2 extract 17 Nov): onset-to-report delay median 5 days,
    # 90th percentile 14 days; SE46: EpiEstim's 7-day delay correction
    # multiplies the latest week's zone counts by ~3-5.  The backlog share
    # stays 0.14: the Djugu belt's deferred confirmations (Nizi / Iga-Barriere
    # / Mongbwalu; PoC and labs down, tracing halted, ~50,000 displaced) are
    # a week older and partly inside the week-48 cohort, Haut-Uele's 3 of 13
    # labs and the 65-73 pending Ituri results replace last week's 89
    # pending Nord-Kivu results, Bafwasende and Lwemba remain suspended,
    # Bas-Uele's samples are 52 % non-conformant (re-sampling delays),
    # Nord-Ubangi's samples sit in transit, the Isiro stoppage is unresolved;
    # against it Ituri's labs are back to 15/15 and the Butembo / Katwa
    # staff are back at work.
    LR_CASE_DELAY_MEAN=7.0, LR_CASE_DELAY_MEAN_SD_LOG=0.15, LR_CASE_DELAY_SHAPE=2.2,
    LR_CASE_BACKLOG_P=0.14, LR_CASE_BACKLOG_P_SD_LOG=0.5, LR_CASE_BACKLOG_MEAN=21.0,
    # Death -> confirmed-death report delay: in-care deaths next day, community
    # deaths by post-mortem swab in 1-4 d; the visible queue persists (Ituri
    # 14 EDS deferred on 26 and 27 Nov with 22-23 % failures, Nord-Kivu 28
    # alerts carried over on 27 Nov, body-bag refusals, Haut-Uele's two
    # un-swabbed corpses, Ituri's 73 death-sample results "a preciser") and
    # the Ituri harmonisation showed that CTE deaths of confirmed patients
    # can sit for weeks "en cours de ventilation" (493 still unallocated)
    # before entering a zone's table; the Nord-Kivu ledger runs +182 above
    # INSP; the Reuters grave analysis says part of the gap is never
    # recovered (that part belongs to underreporting) -> backlog p 0.14 and
    # backlog mean 21 d kept.  (The harmonisation's +314 are deaths of
    # earlier cohorts; for the week-48 cohort the same channel is the
    # backlog component.)
    LR_DEATH_DELAY_MEAN=3.3, LR_DEATH_DELAY_MEAN_SD_LOG=0.20, LR_DEATH_DELAY_SHAPE=1.6,
    LR_DEATH_BACKLOG_P=0.14, LR_DEATH_BACKLOG_P_SD_LOG=0.5, LR_DEATH_BACKLOG_MEAN=21.0,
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
    for tw2 in (3, 4, 5, 6, 7, 8, 9, 10):
        x2 = np.arange(tw2) - (tw2 - 1) / 2.0
        D["slopes_by_window"][tw2] = round(float((x2 * (np.log(wc[-tw2:]) - np.log(wc[-tw2:]).mean())).sum()
                                                 / (x2 * x2).sum()), 4)
    D["log_step_sd"] = float(np.std(np.diff(np.log(wc[1:]))))   # weeks 31.. (wk30 -> wk31 excluded: wk30 is the
                                                                 # corrected WHO-batch week)
    # border-belt share of national incidence, wk46 -> wk47 (reasoning file)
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


# +1 weekly-new cases: realised vs forecast median, runs 07-28 .. 11-25 (wk31..wk48)
TRACK_RECORD = [(540, 770), (579, 535), (640, 530), (563, 729), (516, 610), (586, 498), (572, 594),
                (475, 597), (383, 455), (487, 354), (463, 452), (486, 470), (508, 480), (472, 504), (458, 483),
                (442, 443), (454, 448), (480, 447)]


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
    print("border-belt share of national incidence wk47 -> wk48:",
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
