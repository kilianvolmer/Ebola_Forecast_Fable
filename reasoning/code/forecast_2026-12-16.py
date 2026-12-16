#!/usr/bin/env python3
"""
BDBV (Bundibugyo virus disease) 2026 DRC outbreak — forecast run 2026-12-16.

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
                     week-50 onset / death cohort

Every judgment call is a named parameter in the PARAMS block below, with the
evidence it rests on in the adjacent comment and in
reasoning/2026-12-16_all-forecast-full.md.  No forecast value is typed in:
everything is produced by the code from DATA + PARAMS.

Run:  python3 reasoning/code/forecast_2026-12-16.py        (writes the five CSVs)
      python3 reasoning/code/forecast_2026-12-16.py --check (also runs self-checks)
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
FORECAST_DATE = dt.date(2026, 12, 16)         # Wednesday, ISO week 51
ANCHOR_DATE = dt.date(2026, 12, 13)           # Sunday, end of epi week 50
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
SEED = 20261216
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
    # ---- run 2026-12-16: SitReps N-0200..N-0213 (30 Nov - 13 Dec), all downloaded from insp.cd and
    # text-extracted; headline box = Tableau 1 total = Tableau 2 total = sum of zone rows on every day;
    # every daily step equals the stated 24-h count nationally and per province on 30 Nov - 12 Dec
    # (the only seam is 13 Dec, see N-0213).  Upload timestamps are the WordPress media API date_gmt.
    ("2026-11-30", 12426, 6122, "N-0200"),  # uploaded 2026-12-02T08:12Z; 60 (It 28, NK 30, HU 2) / 40 (26 community + 14 CTE);
                                            # 514 samples (12.4 %); contacts 81.3 % (NK 72.5); Beni BCZ paralysed by a
                                            # demonstration over unpaid responders
    ("2026-12-01", 12484, 6162, "N-0201"),  # uploaded 2026-12-03T06:47Z; 58 (It 27, NK 30, HU 1) / 40 (25 + 15); 543 samples
                                            # (10.7 %); contacts 81.2 %; attempted armed sabotage at CS Ngongolio contained
    ("2026-12-02", 12550, 6209, "N-0202"),  # uploaded 2026-12-04T10:51Z; 66 (NK 42, It 21, HU 3) / 47 (27 + 20); 567 samples
                                            # (11.6 %); contacts 80.3 % (NK 76.4); = WHO DON 632 (data 2 Dec) exactly
    ("2026-12-03", 12617, 6258, "N-0203"),  # uploaded 2026-12-05T10:32Z; 67 (NK 45, It 21, HU 1) / 49 (30 + 19); 491 samples
                                            # (13.6 %); contacts 82.6 %; NK lab backlog 86-102 "en cours"
    ("2026-12-04", 12668, 6289, "N-0204"),  # uploaded 2026-12-05T19:34Z; 51 (NK 33, It 15, HU 3) / 31 (20 + 11); 631 samples
                                            # (8.1 %); contacts 82.4 %; Tshopo 0 of 12 death alerts swabbed
    ("2026-12-05", 12758, 6332, "N-0205"),  # uploaded 2026-12-07T08:56Z; 90 (It 43, NK 42, HU 4, Tsh 1) / 43 (30 + 13); 443
                                            # samples (20.3 %); contacts 81.0 %; the highest day since 17 Nov (109);
                                            # strike at CT Masereka begins; 1 new PPL infection (Beni)
    ("2026-12-06", 12840, 6384, "N-0206"),  # uploaded 2026-12-08T15:59Z; week-49 Sunday (observed); 82 (NK 49, It 32, HU 1)
                                            # / 52 (36 + 16, the fortnight's death peak); ~518 samples; contacts 75.0 %
                                            # (NK 66.4); headline format changes (no national sample total); FIRST
                                            # appearance of the standing box "harmonisation et conciliation des donnees
                                            # ... en cours ... Ituri et Tshopo ... reunion d'harmonisation ... pour
                                            # validation" and s2.15 "poursuite du processus de ventilation des deces non
                                            # attribues aux zones de sante, particulierement en Ituri" (DATA_NOTE_HARMONISATION_BOX)
    ("2026-12-07", 12888, 6416, "N-0207"),  # uploaded 2026-12-09T08:07Z; 48 (NK 36 [Beni 21, Oicha 7], It 11, HU 1) / 32
                                            # (15 + 17); ~401 samples; contacts 81.2 % (NK 76.8, 4,618 of 5,922 not seen);
                                            # Africa CDC EIU 196 and UKHSA wk49 print this day; PPL printed 225 (typo for 272)
    ("2026-12-08", 12956, 6445, "N-0208"),  # uploaded 2026-12-10T07:07Z; 68 (NK 38, It 28, HU 2) / 29 (15 + 14); ~581 samples;
                                            # contacts 81.6 %; = ECDC 10 Dec ("as of 9 Dec") exactly; PPL 272
    ("2026-12-09", 13037, 6495, "N-0209"),  # uploaded 2026-12-10T20:46Z; 81 (NK 41, It 39, Tsh 1 [Makiso], HU 0) / 50 (35 + 15);
                                            # ~578 samples; contacts 83.8 % (NK 80.5); Nord-Kivu provincial bulletin 209
                                            # prints 3,757 cases = INSP's 3,757 (the provincial ledger gap has closed on cases)
    ("2026-12-10", 13105, 6545, "N-0210"),  # uploaded 2026-12-12T06:13Z; 68 (NK 42, It 24, HU 2) / 50 (27 + 23); ~461 samples;
                                            # contacts 80.0 % (HU 63.9); a Butembo (Matanda CTE) physician died of BDBV
    ("2026-12-11", 13158, 6575, "N-0211"),  # uploaded 2026-12-13T08:59Z; 53 (NK 29, It 22, HU 2) / 30 (15 + 15); ~531 samples;
                                            # contacts 82.8 %
    ("2026-12-12", 13210, 6598, "N-0212"),  # uploaded 2026-12-13T21:12Z; 52 (NK 35, It 14, HU 3) / 23 (14 + 9, the fortnight's
                                            # lowest); ~564 samples, NK new-sample positivity 7 %, Ituri 6.3 %; contacts
                                            # 82.0 %; Beni BCZ paralysed by hostility over payment arrears; epiforecasts
                                            # observation file (as_of 12 Dec) and Africa CDC's 12 Dec post print this day
    ("2026-12-13", 13278, 6635, "N-0213"),  # uploaded 2026-12-15T09:52Z (newest asset on insp.cd at the cutoff; N-0214 of
                                            # 14 Dec not uploaded at 2026-12-16 00:07 UTC); ANCHOR (observed, no
                                            # imputation); stated 67 (NK 51 [Beni 26, Katwa 7], It 15, HU 1) / 36 (29 + 7)
                                            # but the cumulative rises +68 / +37: Nord-Ubangi 10 / 1 -> 11 / 2 (Wapinda
                                            # 6 / 1 -> 7 / 2) with a stated 24-h count of 0 and no narrative mention --
                                            # a silent retrospective entry (DATA_NOTE_WAPINDA); ~500 samples; contacts
                                            # 79.0 % (NK 74.9, HU 71.9, It 90.4); "Aucune nouvelle zone" (69/178 every
                                            # day since 22 Nov); A ventiler 493 unchanged in all fifteen SitReps
                                            # N-0199..N-0213; = US CDC 15 Dec ("as of 13 Dec") and Reuters 15 Dec exactly;
                                            # INRB-UMIE build 2026-12-15 identical through 13 Dec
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
    dt.date(2026, 11, 29): (480, 250),     # cumulative basis = exact sum of the stated 24-h counts (run 12-02's data block)
}
WEEKS_FROM_DAILY = [dt.date(2026, 12, 6), dt.date(2026, 12, 13)]
    # week 49 = cum(6 Dec) - cum(29 Nov) = 474 / 302: the exact sum of the stated 24-h counts N-0200..N-0206
    # (60+58+66+67+51+90+82; 40+40+47+49+31+43+52), every step reconciling nationally and per province;
    # week 50 = cum(13 Dec) - cum(6 Dec) = 438 / 251 on the cumulative basis against 437 / 250 stated
    # (48+68+81+68+53+52+67; 32+29+50+50+30+23+36): the +1 / +1 difference is the silent Nord-Ubangi
    # (Wapinda) entry of 13 Dec (DATA_NOTE_WAPINDA).  The forecasts are scored on the cumulative series.

# Observed days INSIDE the +1 window: NONE this run.  N-0214 (Mon 14 Dec) and
# N-0215 (Tue 15 Dec) were not uploaded at the cutoff (2026-12-16 00:07 UTC:
# the media and posts APIs list N-0213 as the newest item, the pattern URLs
# and post pages 404, ebola-tracker's newest mirrored bulletin is 213, the
# INRB-UMIE build of 15 Dec ends at 13 Dec), so the whole +1 week is
# simulated.  (date, cases, deaths)
OBSERVED_IN_WINDOW = []

# Anchor imputation machinery (kept for runs whose anchor Sunday is unpublished).
# This run's anchor Sunday (13 Dec, N-0213) IS published, so IMPUTE_ANCHOR is
# False and ANCHOR_OVERRIDE is None; OBSERVED_IN_WINDOW is empty, so the
# remaining-share factors are 1.0 (the day-of-week profile is only printed).
IMPUTE_ANCHOR = False
IMPUTE_SHADE = 1.0
ANCHOR_OVERRIDE = None
# Data notes for weeks 49-50 (30 Nov - 13 Dec, SitReps N-0200..N-0213).  (i) No
# publication gap: all fourteen SitReps exist (N-0172 of 2 Nov is still the only
# unpublished SitRep of the series); publication lag 1.5-2.0 days (N-0213 for
# Sunday 13 Dec uploaded Tuesday 15 Dec 09:52 UTC); N-0214 (14 Dec) and N-0215
# (15 Dec) not out at the cutoff.  (ii) Every daily step 30 Nov - 12 Dec equals
# the stated 24-hour count nationally and per province, for cases and deaths,
# and Tableau 1 = headline = Tableau 2 total = sum of zone rows on every day
# (checked programmatically); week 49 = 474 / 302 exactly as stated.  (iii) The
# single seam is 13 Dec: the cumulative rises +68 / +37 against a stated 67 /
# 36 because Nord-Ubangi (Wapinda) moves 6 / 1 -> 7 / 2 silently -- the first
# Nord-Ubangi case since 10 Nov (the 28 Nov "Radi-one" positive of N-0198 was
# never explained; this may be its entry).  (iv) The +314 Ituri death
# harmonisation of N-0169 (30 Oct) was NOT re-applied in any of N-0200..N-0213
# (forty-four reports on the old series): Ituri deaths rose 3,904 -> 4,104 in
# step with the stated daily deaths, national CFR 49.2 -> 50.0 %, the 493 "A
# ventiler" CTE deaths unchanged in every Tableau 2.  BUT from N-0206 (6 Dec)
# every SitRep carries a standing box: "Un travail sur l'harmonisation et la
# conciliation des donnees est en cours ... entre le pilier Gestion des Donnees
# et les provinces de l'Ituri et de Tshopo.  Une reunion d'harmonisation avec
# les parties prenantes sera tenue pour validation", and N-0206 s2.15 names
# "poursuite du processus de ventilation des deces non attribues aux zones de
# sante, particulierement en Ituri"; Africa CDC's EIU briefing 196 (7 Dec)
# restates "Harmonization ongoing in Ituri and Tshopo; discrepancies in
# laboratory, frontline worker and patient census data ... 493 cumulative
# deaths await health zone allocation"; ECDC (10 Dec) keeps "under continuous
# review and harmonisation" and recalls the 314.  No adjustment has been
# applied through N-0213 (DATA_NOTE_HARMONISATION_BOX): the risk of a step in
# the reported series inside the window is explicitly live again (see
# DEATH_REVISION_P_CUM).  (v) The PPL count jumped 158 (carried since 17 Aug)
# -> 225 (N-0207) -> 272 (N-0208 on; typo corrected) -- a line-list
# reconciliation of health-worker infections that did not touch the case
# total.  (vi) Week 49 was the series' highest death week since week 43 (302;
# community swab-positive 194 = 64 %), week 50 fell back to 251 (60 %
# community); the death/case ratio ran 0.52 -> 0.64 -> 0.57.  (vii) Mandima
# (Ituri) is announced locally at 511 deaths / 781 cases on 15 Dec against
# INSP's 394 / 792 at 13 Dec: a zone-level allocation of the 493 would be
# national-neutral; a provincial-base reconciliation would not be.
DATA_NOTE_N0172 = ("N-0172 (2 Nov) never published; implied 74 / 38 by subtraction from N-0173", 74, 38)
DATA_NOTE_ITURI_HARMONISATION = ("N-0169: Ituri deaths 3,436 -> 3,769 (+333 incl. 19 stated), reverted in N-0170, "
                                 "not re-applied through N-0213 (13 Dec); 'A ventiler' 493 unchanged", +314, 5372)
DATA_NOTE_HARMONISATION_BOX = ("N-0206..N-0213: standing box 'harmonisation et conciliation des donnees ... en cours "
                               "... Ituri et Tshopo ... reunion d'harmonisation ... pour validation'; no adjustment applied",
                               None, None)
DATA_NOTE_LUBUNGA = ("N-0185: Lubunga 1 case / 2 deaths '**En cours d'harmonisation'; N-0186 reverts to 1 / 0: "
                     "Tshopo deaths 35 -> 33, stated 39 vs cumulative +37 on 16 Nov; wk47 deaths 239 vs 241 stated", -2, 5593)
DATA_NOTE_KIBIRIZI = ("N-0192: new health zone Kibirizi (Rutshuru territory, Nord-Kivu), a swab-positive community "
                      "death at the CEPROMI centre, Kanyabayonga, 22 Nov -> 69 zones; no further case through 13 Dec", 1, 1)
DATA_NOTE_WAPINDA = ("N-0213 (13 Dec): Nord-Ubangi 10 / 1 -> 11 / 2 (Wapinda 6 / 1 -> 7 / 2) with stated 24-h 0; "
                     "cumulative +68 / +37 vs stated 67 / 36; wk50 438 / 251 cumulative vs 437 / 250 stated", 1, 1)
DOW_PROFILE_WEEKS = [dt.date(2026, 11, 8), dt.date(2026, 11, 15), dt.date(2026, 11, 22),
                     dt.date(2026, 11, 29), dt.date(2026, 12, 6), dt.date(2026, 12, 13)]

# Provincial cumulative confirmed cases / deaths at 13 Dec (INSP N-0213 Tableau 1)
# and provincial weekly-new cases for the Sunday-ending weeks 47..50 (INSP daily
# provincial tables, Tableau 1/2 of N-0186..N-0213; weeks 49 and 50 = 30 Nov -
# 13 Dec, fourteen published days, cumulative basis).  Used for the
# border-relevance shares in Spillover.
PROVINCE_CUM_13DEC = {              # INSP N-0213 Tableau 1 (cases, deaths), un-harmonised death series
    "Ituri": (8605, 4104), "Nord-Kivu": (3914, 2233), "Haut-Uele": (609, 252),
    "Tshopo": (121, 38), "Bas-Uele": (13, 4), "Sud-Kivu": (3, 1), "Sud-Ubangi": (2, 1),
    "Nord-Ubangi": (11, 2),         # Wapinda 7 + Yakoma 4 (the silent +1 / +1 of 13 Dec)
}
PROVINCE_WEEKLY_CASES = {           # wk47, wk48, wk49, wk50 (Sunday-ending); wk50 daily 7..13 Dec:
    "Ituri": [199, 185, 187, 153],      # 11, 28, 39, 24, 22, 14, 15  (Bunia 28, Mandima 27, Rwampara 26, Nizi 20, Mambasa 13, Lolwa 10)
    "Nord-Kivu": [227, 255, 271, 272],  # 36, 38, 41, 42, 29, 35, 51  (Beni 128, Katwa 35, Oicha 21, Mutwanga 20, Musienene 14, Mabalako 12, Kyondo 12)
    "Haut-Uele": [27, 30, 15, 11],      # 1, 2, 0, 2, 2, 3, 1  (Wamba 5, Watsa 4, Pawa 1, Isiro 1)
    "Tshopo": [1, 10, 1, 1],            # 0, 0, 1, 0, 0, 0, 0  (Makiso-Kisangani 1)
    "Bas-Uele": [0, 0, 0, 0],
    "Sud-Kivu": [0, 0, 0, 0], "Sud-Ubangi": [0, 0, 0, 0],
    "Nord-Ubangi": [0, 0, 0, 1],        # the silent Wapinda entry of 13 Dec; nothing since 10 Nov before it
}
# Health zones adjoining a neighbour's border ("border belt"): weekly-new
# confirmed cases in wk49 and wk50 (INSP Tableau 2 deltas, cumulative basis).
# Used for SPILL_PROXIMITY (Spillover): the belt's share of national incidence
# is what changed, not the provincial mix.
BORDER_BELT_WEEKLY = {
    "Uganda": {"Mutwanga": (36, 20), "Aru": (0, 0), "Mahagi": (1, 0), "Ariwara": (0, 0),
               "Tchomia": (0, 0)},                         # Kasindi/Mpondwe; West Nile; Lake Albert
                                                           # (Mutwanga 36 in wk49 was its highest week; 20 in wk50)
    "South Sudan": {"Aru": (0, 0), "Dungu": (0, 0), "Watsa": (8, 4)},   # Watsa 20 -> 28 -> 32 (Durba / Doko, Kibali belt)
    "Central African Republic": {"Wapinda": (0, 1), "Dakwa": (0, 0), "Yakoma": (0, 0),
                                 "Bosobolo": (0, 0)},      # the silent Wapinda +1 of 13 Dec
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
    # weeks (most recent first).  Week 50 (438 on the cumulative basis, the
    # difference of two observed Sundays; the seven stated 24-hour case counts
    # sum to 437, the +1 being the silent Wapinda entry) and week 49 (474, the
    # exact sum of the stated counts).  Week 50's days were 48, 68, 81, 68, 53,
    # 52, 67: no stoppage day and no unpublished day, a mid-week peak (81 on the
    # Wednesday) and a strong Sunday (67, Nord-Kivu 51 with Beni 26).  The
    # blend 0.7/0.3 -> 448.8 cases, 266.3 deaths; the last three weeks' mean is
    # 464, the thirteen-week mean 463, the seven-day run-rate 62.6/day =
    # 438/week.  The same weights apply to deaths (251 / 302).  Judgment: "now"
    # is a blend rather than the latest week because the series' one-step
    # noise (sd 0.107) is larger than its drift and week 50's -7.6 % step is
    # inside one noise sd (the previous four were -3.6, +2.7, +5.7, -1.3 %).
    LEVEL_WEIGHTS=(0.7, 0.3),
    # Prior on the current weekly log-growth rate g0: centred on a shrunk
    # estimate of the recent trend with sd G0_SD.  The trend is the ordinary
    # least-squares slope of log(weekly cases) over the last TREND_WEEKS weeks.
    # TREND_WEEKS is 13 this run, i.e. the whole plateau since the series left
    # the 570-590 level in week 38 (475, 383, 487, 463, 486, 508, 472, 458, 442,
    # 454, 480, 474, 438).  The rule (unchanged): the window is the current
    # regime, never shorter than the regime's lowest point plus its rebound.
    # The thirteen-week slope is +0.001/week (printed by the script with the
    # 3..12-week windows: 3-week -0.046, 4-week -0.012, 5-6-week +0.001 to
    # +0.003, 7-11-week -0.003 to -0.010, 12-week +0.002): the last step
    # (-7.6 %) drives the short windows, the week-39 trough keeps the long one
    # at zero.  SHRINK_TREND 0.5: the
    # no-change null has beaten eight of nineteen directional calls in this
    # series.  G0_SD 0.13: the sd of the weekly log step over weeks 31-50 is
    # 0.107.
    TREND_WEEKS=13,
    SHRINK_TREND=0.5,
    G0_SD=0.13,
    # Weekly innovation sd of the growth rate (random walk) and mean reversion
    # of g toward G_LONGRUN with coefficient PHI per week.  G_LONGRUN stays at
    # 0.0 by the series' own rule (an attractor of -0.01 after three
    # consecutive declines, run 11-18; back to 0 when the run ended, 11-25;
    # applied symmetrically to two rises in run 12-02): the last two steps are
    # -1.3 % and -7.6 %, two declines, both inside one noise sd.  What argues
    # for a lean up: Nord-Kivu 255 -> 271 -> 272 (Beni 133 / 128 at a 65 % CFR,
    # Katwa 15 -> 35 with 11 of 26 week-49 cases imported from Bunia / Mandima
    # / Mabalako, Kyondo 4 -> 12, Oicha 30 / 21, Mutwanga 36 / 20), Nord-Kivu
    # now 62 % of the last two weeks; the published model (build 15 Dec, data
    # to 12 Dec) forecasts 565 (90 % 407-771) for the week to 19 Dec with Katwa
    # P(R > 1) 71 %, Musienene 52 %, Mutwanga 46 %, and a Nord-Kivu R of
    # 0.71-1.54; WHO AFRO (15 Dec): Mabalako's cases "doubled since the latest
    # attacks" with ~1,000 contacts untraced and a national RRT deployed; WHO
    # (8 Dec) on Nizi: 80 % displaced, 2 of 20 facilities open, > 1,000 contacts
    # lost, "nous nous attendons a une recrudescence"; 74,000 (NK) + 40,000
    # (Ituri) newly displaced incl. five confirmed patients; Reuters (10 Dec):
    # infections "continue to rise rapidly in North Kivu".  What argues for a
    # lean down: the published model keeps Rt 30 % 0.92-1.07 (90 % 0.70-1.38)
    # and growth -0.006 to +0.005/day, and its frozen 5 Dec forecast
    # (30 % 481-561) saw 452 -- its case stream over-predicts (pooled bias
    # +0.3, relative skill 2.4 vs persistence); Ituri 199 -> 185 -> 187 -> 153
    # (Bunia 37 -> 28, Mandima 37 -> 27, Rwampara 34 -> 26, Mangala 20 -> 7)
    # with SE47's EpiEstim Bunia 0.80 / Beni 0.88 and the model's Ituri R
    # 0.59-1.23 centred under 1; new-sample positivity fell to 7 % in Nord-Kivu
    # and 6.3 % in Ituri by 12-13 Dec on ~500 samples/day; Haut-Uele 30 -> 15
    # -> 11 and Tshopo 1 / 1; four provinces inactive > 42 days (Council of
    # Ministers 7 Dec); 19 zones > 42 days silent; the Beni payment crisis
    # (BCZ paralysed 30 Nov and 12 Dec, > 100 providers protesting on 14 Dec,
    # SDB strike suspended on a promise, "ville morte" called for 16 Dec) and
    # the US hazard-pay suspension from 6 Dec suppress *reported* counts in
    # +1/+2.  The two sides balance; the attractor is 0 and the lean of the
    # central path comes only from the shrunk prior (+0.000).  PHI 0.7 and the
    # innovation sd 0.10 unchanged.
    G_INNOV_SD=0.10,
    PHI=0.70,
    G_LONGRUN=0.0,
    # Negative-binomial overdispersion of weekly counts around the path mean
    # (size parameter).  Daily counts ranged 48-81 in week 50 and 51-90 in
    # week 49; the weekly log steps of the last four weeks are +0.03, +0.06,
    # -0.01, -0.08 (CV ~0.11 at 450/week with size 80).  Deaths: the weekly
    # log steps are +0.05, +0.05, +0.19, -0.18 and the death/case ratio ran
    # 0.53 -> 0.53 -> 0.63 -> 0.56: a noisier series -> size 50 kept.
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
    # +2 / -2 of 15-16 Nov, the 109 / 43 / 39 sequence of 17-20 Nov, the 87 /
    # 48 pair of 26 / 29 Nov, the 90 / 82 / 48 sequence of 5-7 Dec, the +1 / +1
    # silent Wapinda entry of 13 Dec).  RAISED 0.20 -> 0.25: the +1/+2 windows
    # carry named one-off events larger than last run's -- on the suppressing
    # side the Beni payment crisis (BCZ paralysed 30 Nov and 12 Dec; > 100
    # CREC / psychosocial / EDS / logistics providers protesting seven months'
    # arrears on 14 Dec with warning shots and property damage; the EDS strike
    # suspended on a provincial promise still unpaid on 15 Dec; youth groups'
    # "ville morte" for 16 Dec) in the zone that reports 29 % of national cases
    # and ~45 % of community deaths; the US suspension of hazard pay for
    # ~2,000 state-payroll responders for work after 6 Dec (Reuters 8 Dec);
    # Nizi > 300 agents up to four months unpaid, Mangala and Bunia SDB teams
    # two months; the Masereka CT strike (5-13 Dec); seven Ituri zones cut off
    # with 31 WHO staff evacuated (Tedros 7 Dec); the Plaine Savo attack with
    # MSF's Drodro suspension (12 Dec); PoC Lolwa / Bavamazuwa not reporting;
    # Haut-Uele 3 of 13 labs; Tshopo swab rate 2 of 14; on the raising side the
    # national RRT in Mabalako (WHO AFRO 15 Dec), Red Cross vehicles for Beni /
    # Oicha SDB teams (15 Dec), 1,831 sanitation hires in Beni, positivity down
    # to 6-7 % (testing deeper), free care in 14 Ituri zones, the Nord-Kivu
    # funeral ban, and the provincial ledgers (Nord-Kivu +125 cases / +197
    # deaths on 11 Dec, Katwa +88, Butembo +43, Mandima +117 deaths) that any
    # reconciliation would step the national series toward.  Symmetric by
    # design.  The DEATH-SPECIFIC revision risk (the Ituri / Tshopo
    # harmonisation now announced in every SitRep) is carried separately by
    # DEATH_REVISION_* below.
    P_SHOCK=0.25,
    SHOCK_SD=0.22,
    # ---- Deaths: reported deaths = lagged cases x death-to-case ratio --------
    # Ratio of reported new deaths to reported new cases (same week + previous
    # week mix); centred on the recent mean with logit-normal uncertainty.
    DCR_LAG_WEIGHT=0.35,         # weight on previous week's cases
    DCR_MEAN=None,               # filled from data (recent 4-week mean: 0.564)
    DCR_SD_LOGIT=0.15,           # between-week sd of the ratio (logit scale); weekly
                                 # ratios ran 0.53-0.63 over the last four weeks
                                 # (0.531, 0.531, 0.634, 0.557)
    DCR_DRIFT_PER_WEEK=0.0,      # no drift: the four-week mean (0.564) already sits
                                 # three points above the eight-week mean because the
                                 # mix moved to Nord-Kivu (CFR 57.1 %, Beni 65.0 %; 62 %
                                 # of the last two weeks' cases) and because week 49
                                 # (302 deaths, 64 % community) was the highest death
                                 # week since week 43; week 50 fell back to 251 (0.557).
                                 # Reuters (15 Dec): cumulative CFR reached 50.0 %; the
                                 # published model's delay-corrected confirmed CFR is
                                 # 48.3 % (45.4-51.2 %), structural 51.2 % (40.2-62.7 %)
    # ---- Deaths: Ituri harmonisation / provincial reconciliation risk ---------
    # INSP N-0169 (30 Oct) applied a +314 net Ituri death "harmonisation"
    # (3,436 -> 3,769 incl. 19 stated; national 5,372) and N-0170 (31 Oct)
    # silently reverted it; forty-four further SitReps (N-0171, N-0173..N-0213,
    # 1 Nov - 13 Dec) stayed on the old series (Ituri deaths 3,492 -> 4,104 in
    # step with the stated daily deaths; the 493 "A ventiler" CTE deaths
    # unallocated in every Tableau 2).  WHAT CHANGED THIS RUN: from N-0206 (6
    # Dec) every SitRep carries a standing box announcing that "un travail sur
    # l'harmonisation et la conciliation des donnees est en cours ... entre le
    # pilier Gestion des Donnees et les provinces de l'Ituri et de Tshopo" and
    # that "une reunion d'harmonisation avec les parties prenantes sera tenue
    # pour validation"; N-0206 s2.15 names the "ventilation des deces non
    # attribues aux zones de sante, particulierement en Ituri"; Africa CDC's
    # EIU briefing 196 (7 Dec) restates "Harmonization ongoing in Ituri and
    # Tshopo; discrepancies in laboratory, frontline worker and patient census
    # data ... 493 cumulative deaths await health zone allocation" and omits
    # the frontline-worker total "pending reconciliation"; the PPL count did
    # step 158 -> 272 inside the window (a line-list reconciliation, neutral
    # for the case total).  The reconciliation channels of the same kind have
    # widened: the Nord-Kivu provincial coordination's ledger prints 3,953
    # cases / 2,390 deaths on 11 Dec against INSP's 3,828 / 2,193 (+125 /
    # +197; the gap was +97 / +182 on 26 Nov), Katwa 846 vs 758 and Butembo 424
    # vs 381 (10 Dec), Mandima's MCZ announces 781 cases / 511 deaths (14 Dec)
    # against INSP's 792 / 394 (+117 deaths).  The forecasts are scored on the
    # INSP cumulative series, so any such step is a jump in reported deaths in
    # the week it lands.  Cumulative probability that a step lands by the end
    # of +1..+4: RAISED from (0.03, 0.06, 0.08, 0.10) to (0.06, 0.12, 0.16,
    # 0.20) -- hazard 0.06, 0.06, 0.04, 0.04 -- because the exercise is now
    # announced in print with a validation meeting pending rather than merely
    # footnoted; held below one-in-four because the box has stood for eight
    # reports without an adjustment, the 493 are already inside the national
    # total (a zone allocation is national-neutral), and a Tshopo-type
    # reconciliation can also subtract (the Lubunga -2).  Size: centred at 250
    # with a wider spread (sd 0.40 in log space, 90 % range ~130-480) so that
    # a Mandima-type (+117), Nord-Kivu-type (+197) or Ituri-type (+314) landing
    # are all inside the distribution:
    DEATH_REVISION_P_CUM=(0.06, 0.12, 0.16, 0.20),
    DEATH_REVISION_SIZE=250.0,   # between the Mandima / Nord-Kivu gaps and the 314
    DEATH_REVISION_SIZE_SD_LOG=0.40,
    # ---- Turning points -------------------------------------------------------
    # Regime classification thresholds on log(new_+k / current level).
    TP_PLATEAU_BAND=0.15,        # |log ratio| <= band  -> "near-zero net change".
                                 # Tied to the reported series' own one-step noise:
                                 # the sd of the weekly log step over weeks 31-50
                                 # is 0.107, so a net change inside +-15 % is not
                                 # distinguishable from noise
    TP_EXCURSION_BAND=0.30,      # plateau regime only: an intermediate week counts as
                                 # an up-then-down / down-then-up excursion (-> the
                                 # 'plateau' event rather than continued_trend) only
                                 # if it left +-30 % of the current level, i.e. two
                                 # noise sds (week 40's own step was +0.24)
    TP_CURRENT_REGIME="plateau", # 475 -> 383 -> 487 -> 463 -> 486 -> 508 -> 472 -> 458
                                 # -> 442 -> 454 -> 480 -> 474 -> 438: thirteen weeks
                                 # inside 383-508, the last four steps +2.7 %, +5.7 %,
                                 # -1.3 %, -7.6 %; the thirteen-week slope is
                                 # +0.001/week, the three-week slope -0.046/week.
                                 # Two declines inside one noise sd do not make a
                                 # decline regime (the halving time on the
                                 # three-week slope is ~15 weeks; the thirteen-
                                 # week slope is flat); the published Rt 0.92-1.07
                                 # (30 %) straddles 1.  The series is a plateau with
                                 # no established drift, which is why the attractor
                                 # in Numbers stays at 0.
    TP_TREND_TOL=0.35,           # (used only in the 'decline'/'growth' branches)
    # ---- Spillover ------------------------------------------------------------
    # Weekly importation hazard for neighbour i on a path:
    #   h_i(k) = BASE_HAZARD_PER_CASE * DEST_SHARE_i * PROXIMITY_i
    #            * (national weekly cases on the path)
    # BASE_HAZARD_PER_CASE: posterior mean of export events per DRC case, Gamma
    # prior from Kivu 2018-20 (2 export events / 3,470 cases) updated with the
    # export events observed in this outbreak since Uganda's last import
    # (16 Jul): 1.9 weighted events over ~10,980 cases.  No new export event
    # 30 Nov - 15 Dec: US CDC (15 Dec, data to 13 Dec), ECDC (10 Dec), UKHSA
    # (wk49), Africa CDC (12-13 Dec) and IOM SitRep 30 list the same countries
    # (DRC, Uganda 20 + 1 probable, Kenya 9 / 2, Nigeria 1, France 1); Nigeria
    # declared Ebola-free on 7 Dec and Kenya's countdown ends 22-23 Dec with
    # "no patients, no contacts in isolation"; South Sudan's Yei alerts of
    # 29-30 Nov and 3 Dec tested NEGATIVE (WHO South Sudan wk49: 113 alerts, 0
    # pending); Australia ruled out BDBV in a returning traveller (7 Dec); no
    # neighbour published a suspect --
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
    SPILL_OBS_CASES=10980.0,     # DRC confirmed cases 17 Jul - 13 Dec (~2,300 -> 13,278)
    # Destination share of an export event: P(the exported case is confirmed
    # in country i | an export event occurs).  Shares sum to 1 over the nine
    # neighbours plus "other" (Kenya, Nigeria, overseas medevacs...), so that
    # the base rate is the rate of export events to ANY destination, as it is
    # measured.  Uganda 0.55 (unchanged): still the only neighbour with
    # realised precedent and the staging country of both October air exports;
    # Mutwanga 36 in week 49 (its highest week) and 20 in week 50 (Kasindi
    # commune 96 confirmed / 52 deaths; 17 of 22 Mutwanga health areas), Beni
    # 133 / 128, Oicha 30 / 21, Katwa 35; IOM (10 Dec): "Screening data from
    # Uganda also remain outstanding" (the Ugandan PoE line is blind in the
    # regional table); shaded by the DRC land border still closed at the last
    # report (13 Nov; "considering reopening" 27 Nov, nothing since), 21-day
    # quarantine for returnees, and the fact that both October exports were
    # confirmed outside the neighbour set.  South Sudan 0.09 -> 0.08: Watsa
    # 8 -> 4, Haut-Uele 15 -> 11 (Wamba 5, Pawa 1, Isiro 1), Aru / Ariwara 0,
    # the Yei alerts negative with 0 pending, the four Haut-Uele escapees'
    # incubation window (to ~13 Dec) elapsed without a report; against it
    # Kaya's record 12,756 crossings on 5 Dec with IOM screening there "on
    # hold", eight non-functional isolation units, readiness 72.5 %.  CAR
    # 0.08 (unchanged): Nord-Ubangi's silent +1 (Wapinda 7 / 2 on 13 Dec, the
    # first entry since 10 Nov; the 28 Nov Radi-one positive re-sampled
    # negative), MSF's announced withdrawal from Yakoma / Wapinda (support to
    # 31 Dec), OCHA CAR (8 Dec): ~4,000 people from Bodouna (DRC) crossed into
    # Kemo on 11 Nov, "the risk of Ebola virus disease spreading requires
    # particular attention".  Rwanda 0.07 (unchanged): Kibirizi / Kanyabayonga
    # still at one case; Goma, Kayna, Alimbongo silent; Rwanda's 30-day entry
    # bar unchanged.  Burundi 0.03 (unchanged): ~10,000 through Gatumba and
    # ~3,000 via Ndava since 30 Nov from the Uvira fighting with screening
    # "disrupted ... due to overcrowding" (IOM) -- a dense corridor without a
    # source (Sud-Kivu 0 confirmed since 29 May; Uvira 0), so the share is
    # held.  "other" 0.11 (+0.01 from South Sudan).
    SPILL_DEST_SHARE={
        "Uganda": 0.55, "South Sudan": 0.08, "Central African Republic": 0.08,
        "Rwanda": 0.07, "Republic of the Congo": 0.04, "Burundi": 0.03,
        "Tanzania": 0.02, "Zambia": 0.01, "Angola": 0.01,
        "other": 0.11,
    },
    # Border-belt proximity multiplier on the hazard (1.0 = the base rate's
    # implicit border exposure).  The hazard is proportional to NATIONAL
    # weekly cases; this factor carries what changed inside the national
    # count: the share of incidence in zones that touch the neighbour's border
    # (BORDER_BELT_WEEKLY).  Uganda 1.3 (unchanged): the belt was 7.8 % of
    # national incidence in week 49 (Mutwanga 36, Mahagi 1) and 4.6 % in week
    # 50 (Mutwanga 20; Aru, Mahagi, Ariwara, Tchomia 0) -- the two-week mean
    # (6.2 %) sits where 1.3 was set last run (5.4 %); the Kasindi escapees of
    # 30 Oct are seven weeks old and retired (EXPOSURES), Kasindi commune is at
    # 96 confirmed, Uganda's screening data are missing from IOM's table, the
    # border stays closed.  South Sudan 1.2 -> 1.1: the belt fell 1.7 % -> 0.9 %
    # (Watsa 8 -> 4, Aru 0), the Yei alerts are negative, the escapees'
    # window has elapsed; Kaya's record crossings keep it above 1.  CAR 1.2
    # (unchanged): the belt printed its first case since 10 Nov (Wapinda +1,
    # silent), MSF is leaving Nord-Ubangi, ~4,000 Congolese crossed into Kemo.
    # All others 1.0.
    SPILL_PROXIMITY={
        "Uganda": 1.3, "Central African Republic": 1.2, "South Sudan": 1.1,
    },
    # P(local transmission observed by +k | importation observed by +j), with a
    # one-week detection/generation lag: an importation in week j can yield a
    # reported locally acquired case from week j+1.  ONWARD_P is the per-import
    # probability of >=1 onward confirmed case within the window.  Uganda
    # 0.35 unchanged (five local cases from ~three import clusters in 2026;
    # the 21-day quarantine rules act on returnees, not on undetected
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
    # RETIRED this run: the Kasindi escapees of 30 Oct (seven weeks; no report
    # of recapture, crossing or an onward chain in Radio Moto's 1 Dec Mutwanga
    # update, INSP N-0199..N-0213, Ugandan press or IOM) and the four
    # Haut-Uele escapees of 22 Nov (incubation window to ~13 Dec elapsed; INSP
    # N-0207 / N-0208 Haut-Uele lines print "0 evades signales"; WHO South
    # Sudan wk49 reports 0 pending alerts).
    # ADDED: Bas-Uele (an "inactive" province fronting CAR and South Sudan):
    # INSP N-0208 (8 Dec) "analyse d'un cas positif evade de Viadana dont le
    # statut reste a clarifier", no follow-up in N-0209..N-0213; Viadana (Buta
    # territory) is ~250 km from the Mbomou (CAR) border and farther from
    # South Sudan: a small CAR-side exposure, timing over +1..+3.
    EXPOSURES={
        "Central African Republic": [
            ("Viadana (Bas-Uele) evaded positive of 8 Dec, status unclarified", 0.002, (0.50, 0.85, 1.00, 1.00), 0.0, (1.0, 1.0, 1.0, 1.0)),
        ],
    },
    # ---- Underreporting -------------------------------------------------------
    # Signals are (median reporting rate, logit sd) pairs, combined by
    # precision weighting on the logit scale, then widened by UR_EXTRA_SD to
    # reflect shared blind spots.
    UR_SIGNALS_CASES=[
        # epiforecasts joint model, confirmed-pipeline ascertainment
        # p_drc_national: the 15 Dec build (data cut 12 Dec, 13,210 confirmed)
        # prints 30 % 0.510-0.617, 60 % 0.456-0.687, 90 % 0.372-0.808 (1 Dec
        # build: 0.503-0.606); cumulative infections 30 % 25,429-30,796
        # against 13,210 confirmed ("1.5-3.1 times" at 90 %).  0.55 -> 0.56.
        ("epiforecasts confirmed / modelled infections", 0.56, 0.50),
        # epiforecasts onset-triangle "median modelled ascertainment" 30 %
        # 0.359-0.434, 60 % 0.319-0.481, 90 % 0.263-0.548 (15 Dec build);
        # 0.40 kept, sd 0.50
        ("epiforecasts onset-triangle ascertainment", 0.40, 0.50),
        # MoH officials, 13 Oct (AP): confirmed cases "only about a third of
        # all cases"; no newer official ratio; ECDC (3 and 10 Dec): "likely
        # that the outbreak ... is larger than currently reported"; US CDC
        # (Federal Register, 14 Dec): "the true magnitude of the outbreak may
        # be much greater than reported surveillance data suggest"; WHO DG
        # (UNSC, 9 Dec): "many infections are being detected too late or not
        # at all"
        ("MoH 'confirmed = one third of all cases'", 0.35, 0.60),
        # Chain visibility: Africa CDC (3 Dec webinar): only 11 % of confirmed
        # cases (1,388 of 12,426) were known contacts; national follow-up
        # 75.0-83.8 % over the fortnight, 79.0 % at the anchor, Nord-Kivu
        # 66.4-80.5 % (74.9 %) with 4,618 of 5,922 contacts not seen on 7 Dec,
        # Haut-Uele down to 63.9 %; INSP's own week-48 communique: investigation
        # rate 20 %; Nizi > 1,000 contacts lost with 80 % of the population
        # displaced (WHO, 8 Dec), Mabalako ~1,000 known contacts untraced (WHO
        # AFRO, 15 Dec), five confirmed patients and > 1,000 high-risk contacts
        # among the Cantine displaced (Tedros, 7 Dec); Katwa: 11 of 26 week-49
        # cases imported undetected from Bunia / Mandima / Mabalako; WHO AFRO
        # ESR 29: "one confirmed case in three is still identified only after
        # death, a share that has not improved since October".  0.32 -> 0.30.
        ("chain visibility (known-contact share)", 0.30, 0.60),
        # Alert cascade: INSP SE41 table: 61.2 % of validated alerts tested
        # (3,301 / 5,394, 28 Sep - 18 Oct; MMWR had 72 % for Jul-Aug) x share
        # of true cases that raise an alert at all (~0.75); weeks 49-50: seven
        # Ituri zones (Nizi, Lita, Fataki, Damas, Mongbwalu, Mangala, Drodro
        # belt) cut off with 31 WHO staff evacuated, Nizi "no samples could
        # reach the laboratory", Bafwasende silent since late October ("we
        # don't believe there to be none", WHO 8 Dec), Haut-Uele 3 of 13 labs
        # all fortnight, Tshopo swabbing 2 of 14 death alerts (refusals, no
        # morgue staff), two ADF-attack bodies at Belabela un-sampled, 1-2
        # bodies a day un-swabbed in Nord-Kivu, a positive patient escaped in
        # Viadana, PoC Lolwa / Bavamazuwa not reporting, IOM: "most
        # deceased-person alerts ... are not followed by swabbing", the Beni
        # BCZ paralysed twice and its EDS teams on strike; counter-signals:
        # samples ~400-630/day (the format change hides the national total),
        # alerts 4,300-5,900/day with 78-86 % of validated suspects
        # investigated, positivity falling to 6-7 % by 12-13 Dec (testing
        # reaching further down the alert list), free care in 14 Ituri zones,
        # the Mabalako RRT.  0.43 -> 0.42.
        ("alert cascade", 0.42, 0.50),
        # CFR coherence: observed confirmed CFR 50.0 % (Reuters 15 Dec: 20 %
        # in early June -> 46 % mid-August -> 50 %), delay-corrected 48.3 %
        # (45.4-51.2 %), structural 51.2 % (40.2-62.7 %) in the model, vs the
        # HCW cohort 28 % (Uganda-run units 15-18 %), the therapeutic-trial
        # cohort 24 % (Africa CDC 4 Dec) and historical BDBV 30-50 %; given
        # death reporting ~0.72, a true CFR of 35-45 % implies rr_c ~0.6-0.7.
        # Unchanged at 0.60.
        ("CFR coherence", 0.60, 0.50),
    ],
    UR_SIGNALS_DEATHS=[
        # epiforecasts death_ascertainment 30 % 0.878-0.914, 60 % 0.85-0.93,
        # 90 % 0.79-0.951 (15 Dec build, data cut 12 Dec; fitted on the
        # un-harmonised series); 0.89 kept
        ("epiforecasts death_ascertainment", 0.89, 0.45),
        # Community-death channel: 194 of week 49's 302 stated deaths (64 %)
        # and 150 of week 50's 250 (60 %) were swab-positive community deaths;
        # Tedros (9 Dec): "six in ten deaths have occurred outside of
        # treatment centres"; Mandima's MCZ (14 Dec): > 300 of 511 deaths in
        # the community, "seuls quelques deces ... dans nos structures", 511
        # against INSP's 394; the Nord-Kivu ledger +197 deaths (11 Dec);
        # Africa CDC (7 Dec): "North Kivu reported 99 pending burials"; INSP
        # N-0213: 78 SDB "reportes au jour suivant", 1-2 bodies a day un-swabbed
        # (Kyondo, Mabalako, Musienene, Vuhovi); Tshopo 2 of 14 death alerts
        # swabbed, 0 of 12 on 4 Dec; IOM: deceased-person alerts mostly not
        # swabbed; the Beni EDS teams' strike (suspended 14 Dec, unpaid) in the
        # zone with ~45 % of national community deaths; counter: the funeral
        # ban, Red Cross SDB vehicles for Beni / Oicha, Nord-Kivu EDS 83-85 a
        # day; an unswabbed or un-alerted community death is never counted
        # (DRC reports zero probable deaths).  0.59 -> 0.57.
        ("community-death capture", 0.57, 0.50),
        # Reuters satellite grave-count analysis (23 Nov; re-circulated 1 and
        # 10-11 Dec): Bunia > 580 excess deaths by late June (7x the official
        # toll then), ~950 by September (2x) and 1,077 by early November
        # against 707 official (> 50 % above); Mongbwalu's main cemetery 25 %
        # above the official toll by August; WHO: "evidence that a proportion
        # of cases and deaths were never detected".  Excess all-cause deaths
        # include indirect and non-Ebola deaths and Bunia is the worst-hit
        # town, so the implied confirmed-death capture (~0.5-0.7 in Bunia) is
        # read as 0.55 nationally with a wide sd.  No new analysis.
        ("excess-grave satellite analysis (Bunia / Mongbwalu)", 0.55, 0.60),
        # CFR coherence: rr_d = rr_c x observed CFR / true CFR with rr_c ~0.44
        # and true CFR 35-45 %
        ("CFR coherence", 0.68, 0.60),
    ],
    UR_EXTRA_SD=0.35,            # shared blind spots of all surveillance-derived signals
    # ---- Late reporting -------------------------------------------------------
    # Onset -> confirmed-report delay for eventually-reported cases: gamma with
    # uncertain mean (lognormal) and shape; plus a slow "backlog" component.
    # Mean 7.0 d (shape 2.2), mixed with the backlog component below, gives an
    # overall share of eventual reports arriving within 7 days of onset of
    # ~0.53, matching the published model's 0.517-0.584 (30 % 0.542-0.559;
    # build 15 Dec, data cut 12 Dec -- unchanged for the sixth week; its
    # fitted onset-to-report gamma has shape 0.89-1.06 and scale 2.5-3.1 d);
    # WHO AFRO ESR 29 (data 29 Nov): onset-to-report delay median 5 days,
    # 90th percentile 14 days, weeks 46-48 "still incomplete"; SE47's EpiEstim
    # 7-day delay correction multiplies the latest week's zone counts by
    # ~4-14 (Beni 4 linelist-dated cases vs 133 notified).  The backlog share
    # rises 0.14 -> 0.15: seven Ituri zones were cut off for ~two weeks with
    # Nizi's samples not reaching the lab (confirmations deferred, not lost),
    # the Mabalako RRT will investigate retrospectively, Haut-Uele's 3 of 13
    # labs persist, the Masereka data gap (Oicha / Kyondo / Masereka missing,
    # completeness 79 %), PoC Lolwa / Bavamazuwa not reporting, Bas-Uele's
    # Viadana case "a clarifier"; against it Ituri's labs are back and
    # positivity is falling (faster turnaround).
    LR_CASE_DELAY_MEAN=7.0, LR_CASE_DELAY_MEAN_SD_LOG=0.15, LR_CASE_DELAY_SHAPE=2.2,
    LR_CASE_BACKLOG_P=0.15, LR_CASE_BACKLOG_P_SD_LOG=0.5, LR_CASE_BACKLOG_MEAN=21.0,
    # Death -> confirmed-death report delay: in-care deaths next day, community
    # deaths by post-mortem swab in 1-4 d; the visible queue is longer than
    # last run's (Nord-Kivu 99 pending burials on 7 Dec, 78 SDB deferred to the
    # next day on 13 Dec, body-bag refusals, Tshopo's 2 of 14 swabs, Beni's
    # EDS strike) and the Ituri / Tshopo harmonisation now announced in every
    # SitRep is exactly this channel for earlier cohorts (CTE deaths of
    # confirmed patients sitting "en cours de ventilation", provincial ledgers
    # +197 / +117 above the national table); the Reuters grave analysis says
    # part of the gap is never recovered (that part belongs to
    # underreporting) -> backlog p 0.14 -> 0.16, backlog mean 21 d kept.
    LR_DEATH_DELAY_MEAN=3.3, LR_DEATH_DELAY_MEAN_SD_LOG=0.20, LR_DEATH_DELAY_SHAPE=1.6,
    LR_DEATH_BACKLOG_P=0.16, LR_DEATH_BACKLOG_P_SD_LOG=0.5, LR_DEATH_BACKLOG_MEAN=21.0,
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
    for tw2 in (3, 4, 5, 6, 7, 8, 9, 10, 11, 12):
        x2 = np.arange(tw2) - (tw2 - 1) / 2.0
        D["slopes_by_window"][tw2] = round(float((x2 * (np.log(wc[-tw2:]) - np.log(wc[-tw2:]).mean())).sum()
                                                 / (x2 * x2).sum()), 4)
    D["log_step_sd"] = float(np.std(np.diff(np.log(wc[1:]))))   # weeks 31.. (wk30 -> wk31 excluded: wk30 is the
                                                                 # corrected WHO-batch week)
    # border-belt share of national incidence, wk49 -> wk50 (reasoning file)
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


# +1 weekly-new cases: realised vs forecast median, runs 07-28 .. 12-02 (wk31..wk49).
# Week 50 has no +1 entry: no run was made on 2026-12-09, so wk50 (438) is scored
# against the 12-02 run's +2 median (471) in the reasoning file, not here.
TRACK_RECORD = [(540, 770), (579, 535), (640, 530), (563, 729), (516, 610), (586, 498), (572, 594),
                (475, 597), (383, 455), (487, 354), (463, 452), (486, 470), (508, 480), (472, 504), (458, 483),
                (442, 443), (454, 448), (480, 447), (474, 470)]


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
    print("border-belt share of national incidence wk49 -> wk50:",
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
