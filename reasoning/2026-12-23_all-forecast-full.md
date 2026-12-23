# BDBV 2026 DRC outbreak — full forecast, run 2026-12-23

**`forecast_date` 2026-12-23 (Wednesday, ISO week 52) · `anchor_date` 2026-12-20 (Sunday, end of epi week 51) ·
`current_week_ending` 2026-12-20 · horizons +1…+4 = 2026-12-27, 2027-01-03, 01-10, 01-17 (`days_from_anchor` 7, 14, 21,
28) · `country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central African
Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Twenty-first run of this series (previous runs are indexed in `forecasts/all/METHODS.md`). All five CSVs are produced by
**`reasoning/code/forecast_2026-12-23.py`** (numpy only, fixed seed 20261223, 40,000 Monte-Carlo paths);
`python3 reasoning/code/forecast_2026-12-23.py --check` rebuilds them byte for byte and runs the structural self-checks (all
passed). Every number in the CSVs is traceable to a `DATA` row or a named parameter in the `P = dict(...)` block of that
script; this document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-23_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-23_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-23_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-23_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-23_full.csv` | 18 |

---

## 0. Headline

**Fourteenth week of the plateau, the lowest case week since September, a third consecutive decline, and a seam-free data
week.** Weekly-new confirmed cases: 475 (wk38) → 383 → 487 → 463 → 486 → 508 → 472 → 458 → 442 → 454 → 480 → 474 → 438 →
**431** (wk51, −1.6 %); confirmed deaths 222 → 192 → 224 → 233 → 221 → 285 → 239 → 228 → 239 → 239 → 250 → 302 → 251 →
**244**. The anchor Sunday is an observed SitRep: **13,709 confirmed cases / 6,879 confirmed deaths at 20 Dec** (INSP
N-0220, uploaded 22 Dec 19:58 UTC). Every SitRep N-0214…N-0221 was published; every daily step 13 → 21 Dec equals the
stated 24-hour count nationally, for each of the eight provinces and for each of the 69 health zones, for cases and for
deaths — the first window of the series with no seam at any level. **One day of the +1 week is observed**: N-0221 (Mon 21
Dec, uploaded 22 Dec 20:06 UTC) printed 50 cases / 38 deaths (13,759 / 6,917); N-0222 (22 Dec) was not out at the cutoff.
The 493 "à ventiler" Ituri deaths are unchanged in every table; the +314 harmonisation was not re-applied in fifty-two
reports; **the standing harmonisation box that stood in N-0206…N-0217 was dropped from N-0218 without a closure
statement**, while N-0220 / N-0221 still name "écarts de réconciliation des données (tableaux figés au 10/12 ou 19/12)".

**The map is Nord-Kivu's, more so.** Nord-Kivu 271 → 272 → **284** (66 % of the week; Beni 128 → 108 with 21 on the Sunday
and 17 on the Monday, **Mutwanga 20 → 49, its highest week ever** — 14 on 18 Dec, 11 on 19 Dec, nine community deaths on
19 Dec —, Oicha 21 → 32, Kalunguta 9 → 25, Katwa 35 → 21, Butembo 12, Musienene 14 → 12, Mabalako 12 → 12), Ituri 153 →
**141** (Bunia 28 → 35, Mandima 27 → 25, Rwampara 26 → 20, Mambasa 13 → 16, Mangala 7 → 15, Nizi 20 → 13), Haut-Uélé 11
→ **6** (Watsa 4), Tshopo 1 → 0, the four inactive provinces 0; Ariwara (Aru, the Uganda / South Sudan tri-border) printed
its first case in weeks (a community death, 19 Dec). No new zone (69/178; Kibirizi of 22 Nov is still the newest). Contact
follow-up ran 73.5–78.9 % (78.6 % on 21 Dec; Nord-Kivu 65.6–75.7 %, Mutwanga 57.2 %). Inside the week: the PoC (points of
control) of Beni, Oicha and Mabalako struck from 14 Dec over > 3 months' unpaid primes and were still on strike on 21 Dec;
the riposte-provider strike at Beni was lifted on 17 Dec (contacts seen rose four points the next day); youth groups'
"ville morte" paralysed Beni on 16 Dec; arson attempts hit the Kanzulinzuli and MSF Byahutu CTEs on 17 Dec; > 300 Nizi
agents stopped work over two to four months' arrears (reported 22 Dec); CODECO attacked the Djugu displacement sites on 18
and 21–22 Dec with gunfire around Drodro hospital; the WHO DG toured Bunia, Rwampara, Beni and Mabalako (18–20 Dec), launched
the Tumaini vaccine trial at Beni (20 Dec) and said the response is "almost impossible" where fighting continues; Mabalako's
cases have "doubled and deaths tripled" since the Cantine attacks with ~1,000–1,100 contacts lost; INSP opened an anthrax
response in Mutwanga on 21 Dec. The published joint model (build 22 Dec, data to 18 Dec) now prints **Rt 0.85–1.01 (30 %
CrI)**, "0 of 8 provinces are more likely than not to be growing", and forecasts 468 (344–634) for the week to 25 Dec — after
over-predicting at six consecutive frozen cut-offs (its 11 Dec fit, 90 % 475–855, saw 408). No neighbour reported a
confirmed, probable or pending suspected case; South Sudan's 119 alerts are all negative; Kenya's declaration is due 23 Dec.

**The previous run (2026-12-16) called week 51 within 4 %**: +1 median 447 new cases against **431** realised (ratio 0.964;
50 % band 390–511, inside), +1 deaths 252 against **244** (0.968; 50 % band 217–296, inside); +1 cumulative 13,725 / 6,887
against 13,709 / 6,879 (both inside the 50 % bands). Both turning-point calls realised (`continued_trend`, given 0.54 for
cases and 0.46 for deaths); the revision did not land (given 0.06); no neighbour reported a case (ANY_NEIGHBOUR imported
0.125). §3 scores it and §4.1 states what changes: the trend window grows with the plateau (`TREND_WEEKS` 13 → 14, slope
−0.001/week), **the long-run attractor moves 0 → −0.01 by the series' own three-decline rule** (−1.3 %, −7.6 %, −1.6 %),
**one observed day enters +1** (Mon 21 Dec, 50 / 38), a named **holiday reporting factor** (−3 % at +1, −2 % at +2) is
introduced for Christmas and New Year, `P_SHOCK` is held at 0.25, the death ratio moves to its four-week mean **0.572**, the
**death-revision mixture is lowered** (0.06 → 0.04 at +1; 0.20 → 0.18 at +4) because the box has gone quiet; Spillover raises
**Uganda's proximity multiplier 1.3 → 1.5** on a border-belt share that jumped 4.6 % → 11.6 % (Mutwanga's record week),
lowers CAR (share 0.08 → 0.07, multiplier 1.2 → 1.1) on a silent belt, adds a small South Sudan exposure for two Haut-Uélé
escapees; Underreporting reads the model's updated `p_drc_national` (0.58) and nudges chain visibility and the alert cascade
down a notch (cases 0.45, deaths 0.73, both effectively unchanged); Late reporting raises the case backlog share to 0.16.

**Central path**: +1 median **408** new cases (50 observed + 358 simulated for the six remaining days; 90 % 299–560), then
417, 422, 419; deaths **242** at +1 (organic 240; 90 % 178–365), four-week cumulative median **15,393** cases (14,768–16,525)
and **7,891** deaths (7,534–8,514). Turning points (plateau regime, ±15 % band): continued plateau 0.56 at +1 falling to 0.16
at +4, `peak_decline` 0.31 → 0.40, `reacceleration` 0.13 → 0.35; for deaths 0.57 / 0.23 / 0.20 at +1. Spillover:
`ANY_NEIGHBOUR` imported case 0.12 → 0.41 across +1…+4, Uganda 0.09 → 0.31, South Sudan 0.04 and CAR 0.04 at +4, every
other neighbour ≤ 0.03. Case reporting is nowcast at **0.45** (90 % 0.29–0.62), death reporting at **0.73** (0.56–0.84); 78 %
of week 51's eventually-reported cases (53 % of deaths) were still unreported at the anchor, almost all arriving within two
weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (retrieved 2026-12-23 00:05–00:45 UTC, i.e. at or before the information cutoff; the
newest INSP asset was N-0221, uploaded 2026-12-22 20:06 UTC).

### 1.1 Primary: INSP daily situation reports (national MoH / Institut National de Santé Publique)

| SitRep | reporting date | uploaded (UTC, WordPress media API `date_gmt`) | md5 (first 8) | URL |
|---|---|---|---|---|
| N-0213 (previous anchor) | 2026-12-13 | 2026-12-15 09:52 | 82f62f1e | https://insp.cd/wp-content/uploads/2026/12/SitRep_N213_13-12-2026_VF.pdf |
| N-0214 | 2026-12-14 | 2026-12-16 06:09 | cca3b1ec | https://insp.cd/wp-content/uploads/2026/12/SitRep_N214_14-12-2026_VF.pdf |
| N-0215 | 2026-12-15 | 2026-12-17 08:06 | ece6ee25 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N215_15-12-2026_VF.pdf |
| N-0216 | 2026-12-16 | 2026-12-18 15:31 | 0b115837 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N216_16-12-2026_VF.pdf |
| N-0217 | 2026-12-17 | 2026-12-18 15:35 (uploaded twice, byte-identical) | 28e01e0f | https://insp.cd/wp-content/uploads/2026/12/SitRep_N217_17-12-2026.pdf |
| N-0218 | 2026-12-18 | 2026-12-20 04:59 | cae3f90b | https://insp.cd/wp-content/uploads/2026/12/SitRep_N218_18-12-2026_VF.pdf |
| N-0219 | 2026-12-19 | 2026-12-21 13:07 | 06a05c1b | https://insp.cd/wp-content/uploads/2026/12/SitRep_N219_19-12-2026_VF.pdf |
| **N-0220** | **2026-12-20** | **2026-12-22 19:58** | 558351e1 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N220_20-12-2026_VF.pdf |
| **N-0221** (observed day inside +1) | **2026-12-21** | **2026-12-22 20:06** (newest asset on insp.cd at the cutoff) | 78c95e11 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N221_21-12-2026_VF.pdf |
| N-0222 | 2026-12-22 | **not uploaded** at the cutoff (media API empty for "N222" / "222"; five pattern URLs 404; the INRB-UMIE build of 22 Dec 23:21 UTC ends at 21 Dec) | — | — |
| INSP weekly tables SE48 / SE49 / SE50 / SE51 | — | **not published** (404; absent from the media API; SE47 of 7 Dec is still the newest) | — | — |

All nine PDFs were downloaded from insp.cd via the WordPress media API, text-extracted with `pdftotext -layout`, and parsed
programmatically (headline box, Tableau 1 provincial table, Tableau 2 health-zone table, Tableau 3 alerts, contact and
laboratory tables); the zone tables of every day were dumped to CSV and the day-to-day seams checked at national,
provincial and zone level (see §2.1 and §3).

### 1.2 Cross-validation, modelling inputs and context

| source | published | data cut | URL |
|---|---|---|---|
| **INRB-UMIE BDBV2026-Data** (release build 2026-12-22 23:21 UTC, "Add sitRep 219_220_221"; national daily files 13 → 21 Dec = 13,278, 13,346, 13,392, 13,445, 13,493, 13,566, 13,637, **13,709**, 13,759 / 6,635 … **6,879**, 6,917, identical to the SitReps on every day; zone file ends 21 Dec with every zone equal to N-0221's Tableau 2; zone deaths sum 6,424 = 6,917 − 493) | 2026-12-22 | 2026-12-21 | https://github.com/INRB-UMIE/BDBV2026-Data |
| **WHO DON 636** (DRC **13,392 / 6,710 at 15 Dec**, 3,782 recoveries, 1,135 in isolation, 69 zones / 249 areas / 8 provinces; +842 cases / +501 deaths since DON 632; last 21 days Nord-Kivu 801 cases = 58.4 % of cases and 61.3 % of deaths, Ituri 507, Haut-Uélé 52, Tshopo 10; "41 of 69 health zones reported at least one new case; 28 reported none"; Beni + Bunia + Mandima = 43 % of the period's cases; contacts 74.4 % on 15 Dec, Nord-Kivu 66.0 % "down from 70.2 % the previous day, amid a strike by response workers"; 125 verified attacks on health care; Tumaini > 600 enrolled, PARTNERS > 1,100; Kenya "will be declared free of Ebola on 23 December 2026"; risk text: "ongoing undetected transmission"; DON 633/634/635/637/638 are other diseases, 639–640 not published) | 2026-12-18 | 12-15 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON636 |
| **WHO AFRO External Situation Report 30** (data to 6 Dec: week 49 = 474 / 302 vs week 48 480 / 250; "weekly death count is the highest since week 33"; weeks 47–49 vs 44–46 cases +2.8 %, deaths +12.3 % "attributed entirely to Nord-Kivu"; Nord-Kivu > Ituri for a third week; Beni, Mutwanga, Oicha, Musienene intensifying, Rwampara and Mangala rising again, Mandima, Mambasa, Haut-Uélé, Tshopo easing; **community deaths 64 % (194/302) in week 49**; ESR 31 / 32 not found) | ~2026-12-10 | 12-06 | https://afro.who.int/countries/nigeria/publication/democratic-republic-congo-kenya-nigeria-weekly-external-situation-report-30-data-6-december-2026 (PDF https://iris.who.int/bitstreams/6ce445c7-f259-4196-b0d8-503bd9677e04/download) |
| **WHO DG** — Member-State briefing of 11 Dec (published 14 Dec: "six in ten deaths occurred outside treatment centres, suggesting many infections are detected late or not at all"; Mabalako "doubling of new cases and three times as many deaths a month after attacks"; four calm provinces have "stopped transmission", the four violent ones have not) · ACANU briefing 16 Dec (119 attacks; chains "going unseen") · **"WHO chief concludes DR Congo visit", 20 Dec** (13,566 / 6,800 at 18 Dec; **138 attacks since May, 7 killed, 42 injured**; "working with the government to streamline payments"; fifth Tumaini site at Rwampara; Tumaini expanded to Beni; truce call for Nord-Kivu, Ituri, Haut-Uélé) · statement after meeting Uganda's VP, 21 Dec (Uganda Ebola-free since 27 Aug; urges lifting travel restrictions on Uganda; "border surveillance … remain[s] essential") · AP 21 Dec (vaccine efficacy results "early 2027"; "we are not assuming the outbreak will burn out before these tools are ready") · AFP 17 Dec (response "presque impossible"; **Oicha: of 27 health areas only 18 are operating**) · actualite.cd 20 Dec (Tedros in Mabalako: "les cas d'Ebola ont doublé et les décès ont triplé"; 5 confirmed patients and ~1,000 high-risk contacts fled) | 12-14 · 12-16 · 12-20 · 12-21 · 12-21 · 12-17 · 12-20 | — · — · 12-18 · — · — · — · — | https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-member-state-briefing-on-ebola-outbreak-in-the-democratic-republic-of-the-congo-11-december-2026 · https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-acanu-media-briefing---16-december-2026 · https://www.who.int/news/item/20-12-2026-who-chief-concludes-dr-congo-visit-with-urgent-appeal-for-peace-to-stop-ebola · https://www.who.int/news/item/21-12-2026-statement-by-who-director-general--dr-tedros-adhanom-ghebreyesus--after-meeting-ugandan-vice-president-jessica-alupo · https://pbs.org/newshour/world/violence-means-congos-ebola-outbreak-could-last-at-least-until-vaccine-is-ready-who-chief-says · https://www.boursorama.com/actualite-economique/actualites/en-rdc-une-riposte-contre-ebola-presque-impossible-face-aux-groupes-armes-da3fcbd96d7b03d8ceb6e07d1fafeacd · https://actualite.cd/2026/12/20/ebola-en-rdc-tedros-ghebreyesus-denonce-les-consequences-des-violences-sur-la-riposte |
| **UN News** (FR, 17 Dec: 13,392 / 6,710; "at least 396 health workers infected"; 42 of 69 zones active; Nord-Kivu has overtaken Ituri in daily new cases (Dr Boris Pavlin); 19 zones ≥ 42 days silent, 5 more at 22–42 days; MSF Beni CTE attacked "for the third time in 40 days" · EN, 20 Dec) | 12-17 · 12-20 | 12-15 · 12-18 | https://news.un.org/fr/story/2026/12/1160034 · https://news.un.org/en/story/2026/12/1169037 |
| **ECDC epidemiological update** (17 Dec: **13,392 / 6,710 at 15 Dec**, +435 / +264 since 10 Dec; 1,135 isolated; 3,782 recovered; 74.4 % contacts; 69/178 zones; "it is likely that the outbreak in DRC is larger than currently reported" because of "gaps in epidemiological information and limited follow-up of contacts"; DRC data "under continuous review and harmonisation"; 22 Dec page 404; weekly CDTR discontinued) | 2026-12-17 | 12-15 | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-17 |
| **US CDC situation summary** (updated 21 Dec, data 19 Dec: DRC **13,637 / 6,843** = INSP N-0219; total 13,668 / 6,847 with Uganda 20 + 1 probable, Kenya 9 / 2, Nigeria 1, France 1; "South Kivu has reported no confirmed cases since May 29") · entry order renewed 10 Dec for 30 days (DRC, Uganda, South Sudan) | 12-21 · 12-10 | 12-19 · — | https://www.cdc.gov/ebola/situation-summary/index.html · https://www.cdc.gov/port-health/legal-authorities/evdorder.html |
| **UKHSA Outbreaks under monitoring, week 50** (13,210 / 6,598 at 12 Dec; +322 / +182 on the week; week 51 not published) | 2026-12-17 | 12-12 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-50-week-ending-13-december-2026 |
| **Africa CDC** daily situation updates (14 Dec: DRC 13,278 / 6,635 · 15 Dec: 13,346 / 6,678 · 18 Dec: 13,493 / 6,767 · 20 Dec: 13,566 / 6,800 · 21 Dec: **13,637 / 6,843**, continental 13,668 / 6,847, CFR 50.1 %; Kenya "control phase", Uganda / Nigeria / France "contained") · briefing of 18 Dec (Mankoula: 41 zones active, 28 silent > 21 days; CFR highest in under-5s) | 12-14 … 12-21 · 12-19 | 12-13 … 12-19 · ~12-16 | https://africacdc.org/download/bundibugyo-virus-disease-outbreak-situation-report-december-21-2026/ (and -14-, -15-, -18-, -20-) · https://english.news.cn/africa/20261219/78e50d3df44540888be0b68ccf35038b/c.html |
| **IOM multi-country SitRep 31** (7–13 Dec; 3,751,908 screenings in the week, > 94.7 m cumulative, 292 PoE/PoC; cumulative 1,512 alerts, 374 deceased persons intercepted, 75 confirmed cases ever detected at PoE/PoC (one this week); **Uganda screening and alert data "Not available"**; South Sudan 228,833 screened 7–15 Dec, 80 alerts, 0 verified; Burundi 42,096 screened, 0 alerts; Kenya 97,904, 0; "With population movements increasing across the region during the festive season … Insufficient disease surveillance at informal crossing points and possible under-reporting of alerts continued to affect the response"; SitRep 32 not out) | 2026-12-18 | 12-13 | https://reliefweb.int/report/democratic-republic-congo/multi-country-bundibugyo-ebola-virus-disease-outbreak-situation-report-no-31-7-december-13-december-2026 |
| **epiforecasts *BVDOutbreakSize* real-time joint model, results build of 22 Dec** ("last updated 22 December 2026, data as of 18 December 2026", SitRep 218, 13,566 confirmed; **latest Rt 30 % 0.85–1.01, 60 % 0.77–1.12, 90 % 0.64–1.33; growth −0.011 to +0.001/day (30 %)**; cumulative infections 30 % 25,469–30,280, 90 % 19,996–39,907 ("1.5–2.9 times"); **`p_drc_national` 30 % 0.525–0.636, 60 % 0.472–0.706, 90 % 0.387–0.812**; onset ascertainment 30 % 0.364–0.431, 90 % 0.270–0.542; death ascertainment 30 % 0.879–0.915, 90 % 0.795–0.950; 7-day reporting share 30 % 0.544–0.560, 90 % 0.518–0.583; onset-to-report gamma shape 0.88–1.04, scale 2.45–3.01 d; structural CFR 0.49–0.54 (30 %), delay-corrected confirmed CFR 48.3 % (45.3–51.2); **one-week forecast for the week to 25 Dec: 468 cases (30 % 438–505; 60 % 402–552; 90 % 344–634) and 241 deaths (60 % 212–272; 90 % 190–306)**; R on 25 Dec ~0.93 (0.61–1.40); provincial R (90 % / P(R > 1)): Ituri 0.52–1.13 / 14 %, Nord-Kivu 0.65–1.48 / 49 %, Haut-Uélé 0.37–1.11 / 9 %, Tshopo 0.33–0.96 / 3 %; **"0 of 8 provinces are more likely than not to be growing"**; province forecasts Nord-Kivu 310 (209–453), Ituri 137 (68–241); **zone P(R > 1): Butembo 56 %, Katwa 54 %, Kalunguta 53 %, Vuhovi 52 %, Kyondo 48 %, Mutwanga 42 %, Oicha 42 %, Mabalako 42 %, Beni 30 %, Mandima 18 %, Rwampara 15 %, Bunia 13 %**; zone forecasts Beni 119 (63–203), Mutwanga 38, Katwa 32, Oicha 28, Rwampara 24, Bunia 23; **evaluation: the frozen 11 Dec fit's forecast for the week to 18 Dec (90 % 475–855, 30 % 594–679) saw 408 — below the 90 % interval; deaths 225 vs 90 % 215–339 (inside, below 60 %)**; pooled frozen scores: cases relative skill 2.4 vs persistence (worse), bias +0.29, 90 % coverage 0.81; deaths skill 0.94, bias +0.02, coverage 0.90; joint fit "passes with warnings" (R-hat 1.03, bulk ESS 66)) | 2026-12-22 | 2026-12-18 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary.html (also `estimates/national.html`, `forecasts/national.html`, `forecasts/province.html`, `forecasts/zone.html`, `estimates/zone.html`, `evaluation/forecast/national.html`); https://raw.githubusercontent.com/epiforecasts/BVDOutbreakSize/main/data/observations.toml (`as_of_date = "2026-12-18"`; confirmed history 11 → 18 Dec identical to the SitReps; isolation 1,143 → 1,036 on 18 Dec) |
| **Provincial / zone ledgers vs the national table**: Nord-Kivu provincial synthèse of 17 Dec (Kivu Morning Post 18 Dec): **4,225 confirmed / 2,539 deaths (CFR 61 %)**, 921 active, 693 recovered, **72 patients "sortis sans avis médical"**, Beni 1,453 / 1,059, Katwa 882 / 562, Butembo 428 / 229, Mutwanga 245 (101 active), 18,739 contacts / 12,672 followed (68 %) — against INSP N-0219's 4,150 / 2,373 (**+75 / +166**) and N-0221's Beni 1,498 / 976 (−45 / +83), Katwa 801 / 529 (+81 / +33) · Mandima's MCZ 781 / 511 (actualite.cd 15 Dec) vs INSP N-0221 819 / 407 (+104 deaths) · Radio Moto 16 Dec: Katwa 39 confirmed in a week, 10 since 14 Dec; Butembo 28 / 2 in 21 days; Ervebo frontline Butembo 941, Katwa 1,298, Beni 6,238 · ebola-tracker Nord-Kivu page 21 Dec (national basis): 4,233 / 2,423, 555 cases in 14 days, Beni 232 (CFR 65.2 %), Mutwanga 70, Katwa 57, Oicha 55, Kalunguta 36 · afreeque tracker 21 Dec: 13,759 / 6,917, +413 / +239 in 7 days, 39 zones active in 21 days (Ituri deaths printed 3,700, i.e. without the 493) · Council of Ministers (18 Dec, Kamba): four provinces inactive, two in sustained and two in sporadic transmission, "recentrage stratégique et géographique"; Tshisekedi orders the Defence Minister to secure response teams (21 Dec); MoH communiqué 21 Dec: updated provider lists and biometric registration for payments | 12-18 · 12-15 · 12-16 · 12-21 · 12-21 · 12-21 | 12-17 · 12-14 · 12-15 · 12-21 · 12-21 · — | https://kivumorningpost.com/2026/12/18/nord-kivu-33-nouveaux-cas-debola-confirmes-en-24-heures-au-grand-nord/ · https://afreeque.com/en/news/ebola-death-toll-in-mandima-reaches-511-among-781-confirmed-cases · https://www.radiomoto.net/2026/12/16/nord-kivu-belle-evolution-de-la-vaccination-contre-ebola-dans-les-zones-de-sante-de-butembo-et-katwa/ · https://ebola-tracker.org/donnees/nord-kivu/ · https://afreeque.com/en/outbreaks/ebola/dr-congo · https://actualite.cd/2026/12/21/ebola-en-rdc-felix-tshisekedi-donne-des-instructions-fermes-au-ministre-de-la-defense |
| **Strikes / payment**: Beni, 14 Dec (> 100 CREC / psychosocial / EDS / logistics providers, "seven months of unpaid bonuses", police warning shots, BCZ vandalised; **EDS teams resumed after assurances, no payment confirmed**) · Beni "ville morte" 16 Dec (youth groups demanding an audit, the provincial response lead's replacement and payment of arrears; socio-economic activities paralysed, barricades, warning shots) · arson attempts on the Kanzulinzuli and MSF Byahutu CTEs, night of 17 Dec (no major damage; four arrested; MSF: third attack on its Beni CTE in 40 days, 36 patients; AP: "some responders went on strike over payment delays") · **Nizi: > 300 agents incl. doctors, nurses and community relays on strike over two (up to four) months' arrears (reported 22 Dec, no settlement)** · US hazard-pay funding stopped for work after 6 Dec (~2,000 eligible; "pending talks with Kinshasa") · INSP N-0214…N-0221: 7 PoC in Beni / Oicha / Mabalako on strike from 14 Dec, still on at 21 Dec; riposte-provider strike "levée" on 17 Dec | 12-15 · 12-16 · 12-18/19 · 12-22 · 12-09 · — | — | https://www.radiookapi.net/2026/12/15/actualite/sante/les-agents-de-la-riposte-contre-ebola-beni-reclament-sept-mois-darrieres · https://kivumorningpost.com/2026/12/16/beni-les-activites-paralysees-pour-denoncer-la-gestion-de-la-riposte-contre-ebola/ · https://fr.allafrica.com/stories/202612180351.html · https://www.post-gazette.com/nation-world/who-tedros-congo-ebola-BXODG6CJTU6MYZUWQUJBONTQ34/ · https://afreeque.com/fr/news/ebola-en-rdc-300-agents-de-la-riposte-en-greve-a-nizi · https://www.japantimes.co.jp/news/2026/12/09/world/politics/us-ebola-hazard-bonuses-drc/ |
| **Insecurity / displacement**: CODECO attacks on Djangi / Largu / Mont Okapi (18 Dec, ≥ 9 dead, ~5,000 sheltered by MONUSCO) and renewed incursions on the Rhôe and Djangi sites with gunfire around Drodro general referral hospital (21–22 Dec) · AP 21 Dec: six burial-team members attacked in Ituri the previous week · Mabalako: ~1,100 contacts without assured follow-up (civil society, 22 Dec) · Ruzizi plain / Uvira: > 156,000 displaced since 20 Nov (OCHA via Radio Okapi 13 Dec); fighting at Sange 20 Dec pushing new flows toward Uvira and Burundi (Radio Okapi 22 Dec) | 12-19 · 12-22 · 12-21 · 12-22 · 12-13 · 12-22 | — | https://www.radiookapi.net/2026/12/19/actualite/securite/ituri-environ-5-000-civils-proteges-par-la-monusco-apres-des-attaques · https://afreeque.com/en/news/codeco-militia-attacks-displacement-sites-in-ituri-dr-congo · https://afrik.com/ebola-a-beni-quand-fuir-les-balles-expose-aussi-au-virus · https://www.radiookapi.net/2026/12/22/actualite/securite/des-milliers-de-deplaces-sans-abri-apres-les-combats-sange |
| **Vaccines / therapeutics / funding**: Tumaini > 600 enrolled by 16 Dec, fifth Ituri site at Rwampara (19 Dec), official launch at Beni (20 Dec; INSP N-0220); PARTNERS > 1,100 enrolled, **no interim result**; ten recoveries at the Beni IMC CTE on 14 and 21 Dec attributed to "a new molecule"; WHO donor alert 18 Dec: US$ 180 m required (Nov 2026 – May 2027); Ervebo (INSP N-0221): Nord-Kivu 11,378, Haut-Uélé 10,077 (stock exhausted), Ituri 6,283 / 8,000, Tshopo 16,933 | 12-20 · 12-21 · 12-18 | — | https://kivumorningpost.com/2026/12/21/beni-dix-patients-gueris-debola-quittent-le-centre-de-traitement/ · https://www.who.int/publications/m/item/who-s-contribution-to-the-updated-bundibugyo-virus-continental-preparedness-and-response-plan |
| **Uganda**: WHO DG statement (21 Dec) and WHO AFRO (21 Dec: VP Alupo "there are no Ebola cases in Uganda"; Uganda–DRC MoU renewal discussed) · Uganda Radio Network (21 Dec: MoH "intensified cross-border surveillance", "the risk of further importation remained high"; two mobile labs and an 80-bed ETU supported at Aru and Kasenyi in DRC; Mulago ETU on standby) · UNICEF Uganda (18 Dec: Busunga / Aporus screening; Fort Portal EOC "about 250 alerts … monitored weekly across nine districts") · border: closed to general traffic since 27 May (Ayume 13 Nov; MoH measures 19–20 Nov: locator forms, 21-day quarantine for returnees, learner-movement ban, carrier sanctions; US Embassy: "remains closed, with humanitarian and cargo exceptions"); **no December reopening found**; US CDC order renewed 10 Dec · DRC side: Mutwanga 221 → 271 (13 → 21 Dec), a body intercepted on its way from Mutwanga to Kasindi-Lubiriha (N-0213), last PoC-confirmed case 14 Dec in AS Bulongo (N-0216), "évasions du CTE et menaces contre les équipes à Mutwanga" (N-0219), Mutwanga follow-up 57.2 % (N-0221) | 12-21 · 12-21 · 12-21 · 12-18 · 11-13 · 11-20 | — | https://afro.who.int/countries/uganda/news/who-director-general-visits-uganda-strengthen-cooperation-health-security-and-resilient-health · https://ugandaradionetwork.com/s/uganda-intensifies-ebola-surveillance-as-who-chief-meets-health-officials/ · https://www.unicef.org/uganda/stories/outbreak · https://allafrica.com/stories/202611130521.html · https://www.kenyans.co.ke/news/129533-uganda-introduces-new-ebola-travel-and-border-rules |
| **South Sudan**: MoH weekly briefing 19 Dec (**119 cumulative BVD alerts, no confirmed case; "all four recent alerts from Yei were negative"**; yellow fever 11 confirmed in Yei River / Morobo) · Radio Tamazuj 21 Dec (US ambassador 17 Dec: "The risks are grave"; Juba airport thermal scanners; 228,833 screened 7–15 Dec) · UN News 17 Dec: ~30,000 South Sudanese refugees arriving in Adi / Laybo (Aru, Ituri) · DRC side: Watsa 32 → 36, Ariwara 11 → 12 (community death, 19 Dec), "2 évadés" in the Haut-Uélé CTE lines (N-0219, N-0221) | 12-21 · 12-21 · 12-17 | 12-19 · — · — | https://africa.dailynewsegypt.com/south-sudan-yellow-fever/ · https://www.radiotamazuj.org/en/news/article/us-warns-south-sudan-faces-grave-ebola-risks · https://news.un.org/fr/story/2026/12/1160034 |
| **Central African Republic**: OCHA RCA SitRep 98 (16 Dec, data 15 Dec: "aucun cas de la MVE n'a été enregistré en RCA"; seven WHO epidemiologists; CTE at Béma and isolation tents at Ouango (facing Yakoma) "en cours de préparation"; Zémio facilities looted 7–10 Dec) · Afreeque 17 Dec (health-worker vaccination ongoing) · DRC side: Nord-Ubangi 11 / 2 unchanged, "aucun contact" under follow-up (N-0221), a PPL admitted to the Yakoma CTE 19 Dec and discharged 20 Dec, MSF's Yakoma / Wapinda support ends 31 Dec; Bas-Uélé labs 0 positives all week (22 of 32 samples invalid on 18 Dec; 13 of 14 "non conformes" on 21 Dec); no follow-up on the Viadana evaded positive or the Bodouna → Kémo movement | 12-16 · 12-17 | 12-15 · — | https://www.unocha.org/publications/report/central-african-republic/republique-centrafricaine-rapport-de-situation-ndeg-98-au-15-decembre-2026 · https://afreeque.com/en/news/seven-who-epidemiologists-deployed-in-central-african-republic-over-ebola-risk |
| **Rwanda** (no case; the 30-day DRC entry bar of 22 May still the live RBC notice; UNICEF 14 Dec: Rubavu quarantine site equipped, screening of DRC travellers) · **Burundi** (no alert; UNICEF flash update 9 Dec: ≥ 1,725 asylum-seekers via Gatumba / Buganda since 30 Nov, ~3,284 arrivals by 1 Dec, Gatumba reopened 3 Dec; new wave after the Sange fighting of 20 Dec, no count; IOM 42,096 screened / 0 alerts; a widely indexed "94,808 arrivals as of Dec 21" item is from December 2025 and is **not** used) · **Tanzania** (15 Dec: "has not recorded any confirmed Ebola cases"; Mabamba and Kyaka screening units 10–11 Dec; Tanga VHF centre) · **Republic of the Congo, Zambia, Angola** (no December item at all) · **Kenya** (9 / 2; declaration scheduled 23 Dec, after the cutoff; KNPHI: "We remain at risk … because of active cases in DRC"; 809 samples / 9 positive, 624 alerts to 30 Nov) · no new country anywhere 14–22 Dec | 12-14 · 12-11 · 12-22 · 12-15 · 12-22 · 12-18 | — | https://rbc.gov.rw/info-note-for-travelers · https://www.unicef.org/rwanda/stories/ready-it-begins-ebola-preparedness-rwanda · https://reliefweb.int/report/burundi/unicef-burundi-humanitarian-flash-update-no-1-dr-congo-new-refugee-influx-burundi-9-december-2026 · https://allafrica.com/stories/202612150533.html · https://www.standardmedia.co.ke/health-and-environment/article/2001564716/kenya-to-announce-ebola-free-status-tomorrow · https://www.afro.who.int/sites/default/files/2026-12/Week%2048%20Situation%20Report.pdf |
| Previous run's sources carried forward (WHO RRA v5 of 25 Nov; WHO DON 632; WHO AFRO ESR 29 — onset-to-report median 5 d / 90th percentile 14 d, "one confirmed case in three is still identified only after death"; Africa CDC 3 Dec webinar — 11 % of confirmed cases were known contacts; MoH "confirmed = a third of all cases", AP 13 Oct; INSP SE41 61.2 % of validated alerts tested; INSP SE47 weekly table; Reuters' 23 Nov satellite grave analysis; Reuters 15 Dec "fatality rate … reaches 50 %"; the Kivu 2018–20 export precedent; Uganda outbreak-end statement 27 Aug; medRxiv v3 of 2 Dec) | — | — | listed in `reasoning/2026-12-16_all-forecast-full.md` §1 and `reasoning/2026-12-02_all-forecast-full.md` §1 |

Searched and **not found** at the cutoff: INSP SitRep N-0222 and the SE48–SE51 weekly tables / CNC communiqués (no
investigation rate or EpiEstim table after SE47); any INSP, Ministry or Council-of-Ministers quantification of the Ituri /
Tshopo harmonisation, a closure statement for it, or a re-application / withdrawal of the +314 (only the box's silent
disappearance and the "écarts de réconciliation" line); any WHO DON after 636 (639–640 not published); WHO AFRO External
SitRep 31 or 32; WHO RRA v6; a fourth IHR EC meeting; an OCHA DRC December sitrep; ECDC's 22 Dec update; UKHSA week 51;
Africa CDC files for 16, 17, 19, 22 Dec; IOM SitRep 32; any MMWR in December; the PARTNERS / EBO-PEP results; a December
follow-up to Reuters' grave analysis or an MSF statement; a serosurvey; any peer-reviewed estimate of Rt, CFR, ascertainment
or delays dated 14–22 Dec; confirmation that the Beni arrears were paid or the PoC / Nizi strikes settled; the reason for the
isolation count's drop (1,143 → 890); the fate of the Kasindi escapees, the Haut-Uélé escapees, the Viadana evaded positive
or the Bujumbura body's result; a December Ugandan border decision or alert bulletin; WHO South Sudan's week-50/51 update as
a document; Kenya's declaration (due 23 Dec); any confirmed, probable or published suspected BDBV case in any of the nine
neighbours; any new country with a case; any announced change to INSP's reporting cadence over the holidays.

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| day | SitRep | cum cases | cum deaths | stated 24-h cases (province; top zones) | stated 24-h deaths (community + CTE) | samples / positivity | contacts seen | seam check and notes |
|---|---|---|---|---|---|---|---|---|
| Sun 13 Dec (prev. anchor) | N-0213 | 13,278 | 6,635 | 67 (NK 51 [Beni 26, Katwa 7], It 15, HU 1) | 36 = 29 + 7 | ~500 / NK 7 % | 79.0 % | cumulative +68 / +37 (silent Wapinda +1 / +1, run 12-16); body intercepted Mutwanga → Kasindi-Lubiriha; MSF to leave Yakoma / Wapinda 31 Dec |
| Mon 14 Dec | N-0214 | 13,346 | 6,678 | 68 (NK 38 [Beni 19, Mutwanga 7, Katwa 5], It 27 [Mandima 8, Bunia 6, Kilo 3], HU 3) | 43 = 26 + 17 | NK 260 / 19 % new; It 245 / 17 % | 74.4 % (NK 70.2) | ✓ national, provincial, zonal; **PoC strike at Beni / Oicha / Mabalako begins**; CTE Lolwa overloaded; suspect escaped at Kabondo |
| Tue 15 Dec | N-0215 | 13,392 | 6,710 | 46 (NK 30 [Beni 12, Katwa 6, Mutwanga 5, Oicha 5], It 15 [Mangala 7], HU 1) | 32 = 19 + 13 | NK 274 / 11 %; It 203 | 74.4 % (NK 66.0) | ✓; "1 205 contacts vus de moins que la veille … grève des prestataires"; = WHO DON 636, ECDC 17 Dec |
| Wed 16 Dec | N-0216 | 13,445 | 6,741 | 53 (NK 36 [Beni 7, Butembo 7, Kalunguta 4, Katwa 4, Mutwanga 4, Oicha 4], It 17, HU 0) | 31 = 20 + 11 | NK 384 / 8 %; It 228 / 11 % | 74.4 % (NK 65.6) | ✓; PPL 272 → 297 (Haut-Uélé restated 32 → 57); "ville morte" protests in Beni; CTE escapes / refusals; NK suspect beds 93 % |
| Thu 17 Dec | N-0217 | 13,493 | 6,767 | 48 (NK 33 [Beni 15, Oicha 8], It 15, HU 0) | 26 = 14 + 12 | NK 275 / 19 %; It 244 / 10 % | 73.5 % (NK 67.6) | ✓; "aucune province n'atteint ce seuil"; riposte-provider strike "levée en fin de journée"; last harmonisation box; arson attempts that night |
| Fri 18 Dec | N-0218 | 13,566 | 6,800 | 73 (NK 53 [Beni 17, Mutwanga 14, Kalunguta 8], It 19 [Bunia 9], HU 1 [Watsa]) | 33 = 22 + 11 | NK 462 / 18 % | 77.8 % (NK 72.9) | ✓; harmonisation box dropped; delegation arrives; isolation 1,143 → 1,036; = epiforecasts cut-off, WHO 20 Dec |
| Sat 19 Dec | N-0219 | 13,637 | 6,843 | 71 (NK 46 [Beni 17, Mutwanga 11, Musienene 5, Oicha 5], It 25 [Bunia 8, Mambasa 7, Rwampara 5, Ariwara 1], HU 0) | 43 = 28 + 15 | NK 311 / 14 %; It 231 / 17 % | 78.9 % (NK 75.7) | ✓; Mutwanga 9 of 28 community deaths; PoC strike persists; 3 suspects escaped at Mangobo; = US CDC 21 Dec, Africa CDC 21 Dec |
| **Sun 20 Dec** | **N-0220** | **13,709** | **6,879** | 72 (NK 48 [Beni 21, Mutwanga 8, Kalunguta 7, Oicha 6], It 23 [Bunia 8], HU 1 [Watsa]) | 36 = 26 + 10 | NK 236 / **28 %**; It 245 / 17 % | 77.4 % (NK 70.4) | ✓; **anchor**; Tumaini launch at Beni; "écarts de réconciliation des données"; "Aucune nouvelle zone" (69/178) |
| Mon 21 Dec (observed, +1) | N-0221 | 13,759 | 6,917 | 50 (NK 35 [Beni 17, Oicha 9, Kalunguta 3], It 15 [Bunia 5], HU 0) | 38 = 24 + 14 | NK 249 / 18 %; It 241 / 9 % | 78.6 % | ✓; Ituri contacts 11,549 flagged as a probable double count; PoC strike "reste fragilisé"; anthrax response in Mutwanga; isolation 890 |
| Tue 22 Dec | N-0222 | not published at the cutoff | | | | | | |

Week 51 (14–20 Dec) = **431 / 244** on the cumulative basis = the exact sum of the stated 24-hour counts
(68 + 46 + 53 + 48 + 73 + 71 + 72; 43 + 32 + 31 + 26 + 33 + 43 + 36). The seam check (national, each of the eight provinces,
each of the 69 zones, cases and deaths, on all eight transitions 13 → 21 Dec) found nothing: no silent entry, no revision, no
re-allocation; the "à ventiler" row is 493 deaths / 0 cases on every day; Ituri's deaths rose by exactly 19, 14, 7, 7, 8, 11,
12, 11. The only restatement in the window is the PPL headline (272 → 297 on 16 Dec, Haut-Uélé 32 → 57, a catch-up to its
own PCI narrative), which does not touch the case or death totals. Publication lag 1.5–2.1 days; N-0220 and N-0221 came as
a pair on Tuesday 22 Dec. Cross-checks: the INRB-UMIE build of 22 Dec reproduces every day 13–21 Dec; WHO DON 636 and ECDC
17 Dec print the 15 Dec day; Africa CDC prints 13, 14, 17, 18 and 19 Dec; US CDC prints 19 Dec; the epiforecasts observation
file prints 11–18 Dec; all identical.

### 2.2 Weekly series (Sunday-ending), de-contaminated

| week ending | new cases | new deaths | log step (cases) | note |
|---|---|---|---|---|
| 20 Sep (wk38) | 475 | 222 | | plateau begins |
| 27 Sep | 383 | 192 | −0.22 | trough |
| 4 Oct | 487 | 224 | +0.24 | incl. the derived 3 Oct day |
| 11 Oct | 463 | 233 | −0.05 | |
| 18 Oct | 486 | 221 | +0.05 | |
| 25 Oct | 508 | 285 | +0.04 | −10 / −1 Beni revision stripped |
| 1 Nov | 472 | 239 | −0.07 | +3 silent Yakoma |
| 8 Nov | 458 | 228 | −0.03 | N-0172 never published (implied 74 / 38) |
| 15 Nov | 442 | 239 | −0.04 | |
| 22 Nov | 454 | 239 | +0.03 | Lubunga −2 |
| 29 Nov | 480 | 250 | +0.06 | |
| 6 Dec | 474 | 302 | −0.01 | deadliest week since wk43 |
| 13 Dec | 438 | 251 | −0.08 | silent Wapinda +1 / +1 |
| **20 Dec (wk51)** | **431** | **244** | **−0.02** | seam-free; 155 community deaths (64 %) |

Daily counts of week 51: 68, 46, 53, 48, 73, 71, 72 (mean 61.6/day; the strike dip of 15–17 Dec and the rebound after it was
lifted); deaths 43, 32, 31, 26, 33, 43, 36. Rolling 15–21 Dec = 413 / 239. The Monday of the +1 week printed 50 / 38 against
Mondays of 68 (14 Dec), 48 (7 Dec), 60 (30 Nov). Day-of-week profile over weeks 46–51 (`DOW_PROFILE_WEEKS`; printed by the
script): Mon 0.136, Tue 0.154, Wed 0.154, Thu 0.136, Fri 0.131, Sat 0.146, Sun 0.144 of the week's cases (deaths: Mon 0.144,
Tue 0.152, Wed 0.159, Thu 0.151, Fri 0.125, Sat 0.138, Sun 0.130); so the six unobserved days of +1 carry **0.864** of a
week's cases and **0.856** of its deaths (`remaining_share_*`).

### 2.3 Provincial structure

Cumulative at 20 Dec (INSP N-0220 Tableau 1, un-harmonised death series; `PROVINCE_CUM_20DEC`): Ituri 8,746 / 4,182
(CFR 47.8 %; 28/36 zones), Nord-Kivu 4,198 / 2,397 (57.1 %; 18/34), Haut-Uélé 615 / 254, Tshopo 121 / 38, Bas-Uélé 13 / 4,
Sud-Kivu 3 / 1, Sud-Ubangi 2 / 1, Nord-Ubangi 11 / 2; total 13,709 / 6,879 (50.2 %; 69/178 zones, 249 areas). Weekly-new
cases by province (`PROVINCE_WEEKLY_CASES`, weeks 48–51): Ituri 185, 187, 153, **141**; Nord-Kivu 255, 271, 272, **284**;
Haut-Uélé 30, 15, 11, **6**; Tshopo 10, 1, 1, **0**; Nord-Ubangi 0, 0, 1, 0; the rest 0. Two-week provincial shares used by
Spillover (`province_share`): Nord-Kivu 0.640, Ituri 0.338, Haut-Uélé 0.020, Tshopo 0.001, Nord-Ubangi 0.001.

Zone-level week 51 (Tableau 2 deltas 13 → 20 Dec, cases / deaths): Beni +108 / +71, Mutwanga +49 / +29, Bunia +35 / +14,
Oicha +32 / +20, Kalunguta +25 / +3, Mandima +25 / +10, Katwa +21 / +18, Rwampara +20 / +12, Mambasa +16 / +12, Mangala +15 /
+12, Nizi +13 / +10, Butembo +12 / +7, Musienene +12 / +8, Mabalako +12 / +5, Vuhovi +5 / +1, Kyondo +4 / +1, Lita +4 / +2,
Masereka +4 / 0, Mongbwalu +4 / +3, Watsa +4 / +1, Kilo +3 / +2, Lolwa +2 / 0, Ariwara +1 / +1, Wamba +1 / +1, Pawa +1 / 0,
Fataki +1 / 0, Komanda +1 / 0, Nia-Nia +1 / 0, Lubero 0 / +1; Aru, Mahagi, Tchomia, Dungu, Wapinda, Dakwa, Yakoma, Kibirizi,
Isiro, Makiso, Nyankunde, Bambu, Boma Mangbetu, Goma, Lubunga unchanged. Border belt (`BORDER_BELT_WEEKLY`, wk50 → wk51):
Uganda's belt (Mutwanga, Aru, Mahagi, Ariwara, Tchomia) 20 → **50** cases = 4.6 % → **11.6 %** of national incidence; South
Sudan's (Aru, Dungu, Watsa) 4 → 4 = 0.9 % → 0.9 %; CAR's (Wapinda, Dakwa, Yakoma, Bosobolo) 1 → 0.

### 2.4 Operational indicators, week 51 (INSP N-0214…N-0221)

Alerts 4,531–5,793/day, 6.4–10.9 % validated, 72.6–97.2 % of validated suspects investigated, 135–299 transferred/day;
samples: Nord-Kivu 236–462 received/day with new-sample positivity 8 → 28 % (the 28 % on 20 Dec on the window's fewest NK
samples, 112 new), Ituri 199–266/day at 6–17 %, Haut-Uélé 17–27/day, Bas-Uélé 14–59/day with 0 positives and most samples
invalid; contacts seen 73.5–79.0 % (Nord-Kivu 65.6–75.7 %, Ituri 83.6–93.4 %, Haut-Uélé 74.6–87.0 %, Tshopo 88–96 %;
Mutwanga 57.2 % on 21 Dec; Ituri's 11,549 under follow-up on 21 Dec flagged as a probable double count, "une fois corrigé
… 81,7 %"); patients in isolation 1,102 → 1,143 (17 Dec) → 1,036 → 909 → 946 → 890; recoveries 3,729 → 3,885; PPL 297
(Ituri 180, NK 47, HU 57, Tshopo 12, Bas-Uélé 1); vaccination Nord-Kivu 10,257 → 11,378 (stock 3,670 doses on 20 Dec after
a resupply of 14,500), Haut-Uélé 10,077 with the stock exhausted, Ituri 6,283 / 8,000, Tshopo 16,933; 19 zones ≥ 42 days
silent and 5 at 22–42 days (sentence dropped from the Résumé after 16 Dec); "Aucune nouvelle zone de santé touchée" every
day; the security pillar absent from N-0218…N-0221 ("absence de renseignement du pilier Sécurité & Mitigation").

### 2.5 Response context, 14–22 Dec (what could move *reported* counts in the window)

Suppressing: the PoC strike (7 PoC in Beni / Oicha / Mabalako from 14 Dec, "reste fragilisé" on 21 Dec; NK PoC completeness
61 %); the Beni arrears (seven months; EDS back on an unpaid promise); the Nizi strike (> 300 agents, reported 22 Dec); the
US hazard-pay stop; the CODECO attacks on the Djugu sites (18, 21–22 Dec) with gunfire around Drodro hospital; the MSF CTE
arson attempts (17 Dec); Oicha 18 of 27 health areas operating; Ituri ambulances 15 of 38; Haut-Uélé's vaccine stock
exhausted and its labs 3 of 13; the Mutwanga anthrax response competing for the same teams; CTE escapes (Butembo, Mutwanga,
Mangobo ×3, Kabondo, Umodja) and refusals; **Christmas (Fri 25 Dec) inside +1 and New Year (Fri 1 Jan) inside +2** with a
pre-Christmas posting lag already visible (N-0220 / N-0221 both on 22 Dec, N-0222 not out). Raising: the riposte-provider
strike lifted on 17 Dec (contacts seen +4 points the next day); the Tedros delegation (18–21 Dec) and its "streamlined
payments"; the Tumaini launches at Rwampara and Beni; the Ituri "approche village"; the MoH biometric-registration
communiqué; isolation down to 890 (beds free); the provincial ledgers (Nord-Kivu +75 / +166 on 17 Dec, Katwa +81, Mandima
+104 deaths) and the still-open harmonisation that any reconciliation would step the national series toward.

---

## 3. Corrections register and evaluation of the previous run (2026-12-16)

**No publication gap, no seam.** Every SitRep N-0214…N-0221 exists. The previous anchor (13,278 / 6,635) is confirmed
unchanged by the N-0214 arithmetic (13,278 + 68 = 13,346), by Africa CDC's 14 Dec update and by the INRB-UMIE build. Every
published daily delta 213 → 221 reconciles nationally, per province and per zone. The +314 harmonisation was not
re-applied (§2.1); the harmonisation box disappeared from N-0218 without closure (§4.1 step 4b). No correction to any
earlier week is needed; the weekly series of §2.2 is the series of the previous run plus week 51.

**Scoring the 2026-12-16 forecast against week 51 (realised 431 / 244; anchor 13,709 / 6,879):**

| | forecast median | realised | ratio | 50 % band | 80 % band | 90 % band |
|---|---|---|---|---|---|---|
| +1 new cases (wk51) | 447 | 431 | **0.964** | 390–511 (inside) | 343–578 | 316–625 (inside) |
| +1 new deaths (wk51) | 252 | 244 | **0.968** | 217–296 (inside) | 189–356 | 174–432 (inside) |
| +1 cumulative cases | 13,725 | 13,709 | — | 13,668–13,789 (inside) | | 13,594–13,903 (inside) |
| +1 cumulative deaths | 6,887 | 6,879 | — | 6,852–6,931 (inside) | | 6,809–7,067 (inside) |
| turning point, cases +1 | continued 0.54 / peak 0.24 / reacc 0.22 | r = log(431 / 448.8) = **−0.040 → `continued_trend`** (inside ±0.15) | | | | |
| turning point, deaths +1 | continued 0.46 / peak 0.34 / reacc 0.20 | r = log(244 / 266.3) = **−0.087 → `continued_trend`** | | | | |
| death revision | P(landed by +1) 0.06 | did not land | | | | |
| spillover +1 | ANY imported 0.125, Uganda 0.084 | no neighbour reported a confirmed case by the cutoff (§6) | | | | |

The case call — a flat plateau around ~447 on a fully simulated week — was realised 4 % high (the no-change null, 438,
erred by 7 against the forecast's 16; the published model's 565 erred by 134 on the week to 19 Dec and its frozen 11 Dec fit
fell outside its own 90 % interval); the death call was realised 3 % high, the organic ratio (0.563) landing on the assumed
0.564. Both turning-point calls realised. The 90 % bands have now contained 19/20 at +1 and the 50 % bands 16/20 for cases;
for deaths the +1 50 % band has missed twice in twenty runs. The holiday-free, strike-marked week came in 1.6 % below week
50 — the third consecutive decline, which the series' own rule converts into a lean (step 2 below).

**What changes as a result** (§4.1): (i) the plateau regime and the level blend are kept — the fourteen-week range is still
383–508 and 431 sits inside it; (ii) the growth-prior window grows with the plateau (`TREND_WEEKS` 13 → 14: 475 … 431 →
−0.001/week, the shrunk prior −0.001); (iii) the long-run attractor **moves 0 → −0.01** by the three-decline rule (−1.3 %,
−7.6 %, −1.6 %), which the external reads support (model Rt 0.85–1.01, "0 of 8 provinces … growing", Ituri and Haut-Uélé
easing) and Nord-Kivu's fourth rise argues against; (iv) **one observed day enters +1** (Mon 21 Dec, 50 / 38; the remaining
six days carry 0.864 / 0.856 of a week); (v) a named **holiday reporting factor** (0.97 at +1, 0.98 at +2) is introduced;
`P_SHOCK` is **held at 0.25** for the PoC / Nizi strikes, the CODECO attacks and the ledgers; (vi) the death ratio moves to
its four-week mean **0.572** and the **death-revision mixture is lowered** (0.06 → 0.04 at +1; 0.20 → 0.18 at +4; size 250,
sd 0.40 kept) because the box went quiet without closure; (vii) Spillover raises Uganda's multiplier 1.3 → 1.5 on the belt
share's jump to 11.6 %, lowers CAR's share (0.07) and multiplier (1.1) on a silent belt, reduces the Viadana exposure, adds a
small South Sudan exposure for two Haut-Uélé escapees, updates the base rate to 11,410 cases; (viii) Underreporting reads
the model's updated `p_drc_national` (0.58) and nudges chain visibility (0.29) and the alert cascade (0.41) down one notch
each; (ix) Late reporting raises the case backlog share to 0.16 (holidays, Nizi, Djugu).

### Track record at +1, weekly-new cases, now twenty runs

| target week | realised | forecast | ratio |
|---|---|---|---|
| wk31 | 540 | 770 | 0.70 |
| wk32 | 579 | 535 | 1.08 |
| wk33 | 640 | 530 | 1.21 |
| wk34 | 563 | 729 | 0.77 |
| wk35 | 516 | 610 | 0.85 |
| wk36 | 586 | 498 | 1.18 |
| wk37 | 572 | 594 | 0.96 |
| wk38 | 475 | 597 | 0.80 |
| wk39 | 383 | 455 | 0.84 |
| wk40 | 487 | 354 | 1.38 |
| wk41 | 463 | 452 | 1.02 |
| wk42 | 486 | 470 | 1.03 |
| wk43 | 508 | 480 | 1.06 |
| wk44 | 472 | 504 | 0.94 |
| wk45 | 458 | 483 | 0.95 |
| wk46 | 442 | 443 | 1.00 |
| wk47 | 454 | 448 | 1.01 |
| wk48 | 480 | 447 | 1.07 |
| wk49 | 474 | 470 | 1.01 |
| wk50 | 438 | (no +1 run; +2 of 12-02: 471) | (0.93 at +2) |
| **wk51** | **431** | **447** | **0.96** |

Geometric-mean realised/forecast **0.979**, log-sd **0.156** (was 0.980 / 0.160; printed by the script from `TRACK_RECORD`,
which carries +1 entries only). The empirical log-sd implies a 90 % half-width of 1.645 × 0.156 = 0.26 in log space; this
run's model-based +1 band is ×0.73–1.37 of the median (log half-width ≈ 0.31; one day observed, `P_SHOCK` 0.25), a touch
wider than the empirical error, as a holiday week with two live strikes should be. Directionally, the no-change null has
beaten eight of twenty calls; the ten flat forecasts of the series (runs 10-07 to 12-16) are its ten most accurate.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = 0.7 × 431 + 0.3 × 438 = **433.1** (`LEVEL_WEIGHTS = (0.7, 0.3)`); `level_deaths` = 0.7 × 244 +
   0.3 × 251 = 246.1. Judgment call: "now" is a blend rather than the latest week because the series' one-step noise (sd
   0.104 over weeks 31–51) is larger than its drift; week 51 is complete and reconciles everywhere, and its step (−1.6 %) is
   inside one noise sd. The last three weeks' mean (448) and the fourteen-week mean (461) sit above the blend, the seven-day
   run-rate (61.6/day = 431) and the rolling 15–21 Dec week (413) below it. The same weights apply to deaths.
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × OLS slope of log(weekly cases) over the last TREND_WEEKS = 14
   weeks` = 0.5 × (−0.0012) = **−0.001**. The script prints the slope for every window: 3-week −0.048, 4-week −0.040, 5-week
   −0.020, 6-week −0.007, 7-week −0.006, 8-week −0.007, 9-week −0.012, 10-week −0.012, 11-week −0.009, 12-week −0.009,
   13-week −0.000, **14-week −0.001**; the two-week end-point slope is −0.048. The rule written into the script: the trend
   window is the current regime, never shorter than the regime's lowest point plus its rebound — the regime began when the
   series left the 570–590 level in week 38, so the window is fourteen weeks and contains the week-39 trough, which is why
   the long window reads flat while the three-week window reads −4.8 %/week.
   - `SHRINK_TREND = 0.5`: the no-change null has beaten eight of twenty directional calls.
   - `G0_SD = 0.13`: the sd of the weekly log step over weeks 31–51 is 0.104; the OLS slope averages fourteen weeks.
   - `PHI = 0.70`, **`G_LONGRUN = −0.01`** (was 0.0). The rule that moved the attractor to −0.01 after three consecutive
     declines (run 11-18), back to 0 when the run ended (11-25), held it at 0 against two rises (12-02) and against two
     declines (12-16) is applied again: 480 → 474 → 438 → 431 are three consecutive declines (−1.3 %, −7.6 %, −1.6 %), each
     inside one noise sd, which is exactly the configuration the rule was written for. What agrees with a lean down: the
     published model (build 22 Dec, data to 18 Dec) prints Rt 0.85–1.01 (30 %), growth −0.011 to +0.001/day, "0 of 8
     provinces are more likely than not to be growing" (Nord-Kivu P(R > 1) 49 %, Ituri 14 %) and a 468 median for the week to
     25 Dec after over-predicting at six consecutive frozen cut-offs; Ituri 187 → 153 → 141 with the model's Ituri R
     0.52–1.13 (Bunia 0.70, Mandima 0.61, Rwampara 0.70); Haut-Uélé 15 → 11 → 6, Tshopo 0, four provinces inactive, 28 of
     69 zones silent > 21 days; Ituri positivity 6–17 %; the rolling 15–21 Dec week 413; the PoC and Nizi strikes, the US
     pay stop and the holiday fortnight suppressing *reported* counts. What argues against: Nord-Kivu 271 → 272 → 284 (66 %
     of the week; Mutwanga's record 49, Kalunguta 9 → 25, Oicha 21 → 32, Beni 21 on the Sunday), the model's zone P(R > 1)
     Butembo 56 %, Katwa 54 %, Kalunguta 53 %, Vuhovi 52 % and Nord-Kivu forecast 310 (209–453), NK positivity 28 % on 20
     Dec, Mabalako "doubled / tripled" with ~1,000–1,100 contacts lost, the CODECO attacks, the MSF arson attempts, Oicha 18
     of 27 health areas, "one confirmed case in three identified only after death", and the ledgers (+75 / +166) a
     reconciliation would step toward. The rule decides: −0.01/week is a halving time of ~70 weeks, a lean rather than a
     trend.
   - `G_INNOV_SD = 0.10`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic mean path is g = −0.005, −0.007, −0.008, −0.008 → 431.6, 429.3, 426.4, 423.1 expected cases before the
   holiday factor (the script prints the simulated median `lam` as 431.0, 427.7, 423.7, 420.0); the median simulated path
   growth is −0.007/week.
3. **Observation noise, the holiday factor and the partly observed +1 week.** Reported weekly counts are negative-binomial
   around the path mean with `NB_SIZE_CASES = 80` (CV ≈ 0.11 at 430/week; daily counts ranged 46–73 this week) and a
   **reporting-shock mixture**: with probability **`P_SHOCK = 0.25`** (held) a week's reported count is multiplied by
   `exp(N(0, SHOCK_SD = 0.22))` — the precedents listed in the script, plus the named one-off events of §2.5 inside +1/+2
   (the PoC and Nizi strikes, the Beni arrears, the US pay stop, the CODECO attacks, the arson attempts, the anthrax
   diversion and the security pillar's silence on the suppressing side; the delegation, the Tumaini launches, the freed beds
   and the ledgers on the other). Symmetric by design. **New this run: `HOLIDAY_REPORT_FACTOR = (0.97, 0.98, 1.00, 1.00)`**
   multiplies the *mean* of the reported count in +1 (21–27 Dec, Christmas Day) and +2 (28 Dec – 3 Jan, New Year's Day). It
   is a thin-evidence judgment, named so it can be scored: DRC public holidays (25 Dec, 1 Jan, 4 Jan) reduce alert
   investigation, sampling and data entry for a day or two each; a pre-Christmas posting lag is already visible; IOM flags
   festive-season mobility and "possible under-reporting of alerts"; against it, INSP kept its daily cadence through the
   2018–19 Nord-Kivu holidays and no change to the cadence has been announced. Set at −3 % / −2 %, smaller than one noise sd;
   the shortfall is assumed to re-enter the series within the late-reporting window (§8, `LR_CASE_BACKLOG_P` raised) rather
   than be lost. **One day of the +1 week is observed** (`OBSERVED_IN_WINDOW = [("2026-12-21", 50, 38)]`): the observed
   Monday is fixed and the remaining six days are simulated as NB with mean `lam_rep × 0.864` (cases) / `mu_d × 0.856`
   (deaths) and size scaled by the same share. Expected +1 cases on the mean path = 50 + 0.864 × 431.6 × 0.97 ≈ 412; the
   simulated median is 408 (the mixtures are right-skewed around the mean). The Monday's 50 is itself a low day (the profile
   expected 0.136 × 419 ≈ 57), which is why the +1 median sits 6 % under the level.
4. **Deaths.** (a) Organic: reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`,
   negative-binomial with `NB_SIZE_DEATHS = 50`, where `dcr` is logit-normal around `DCR_MEAN = 0.572` (the last four weeks'
   deaths divided by the same lagged mix: 0.531, 0.634, 0.557, **0.563**) with `DCR_SD_LOGIT = 0.15` and no drift.
   `DCR_LAG_WEIGHT = 0.35` because roughly a third of a week's confirmed deaths are deaths in care of cases confirmed earlier
   (community deaths, 64 % of the total, are confirmed and counted as cases on the same day). The mean is one point above
   last run's 0.564: week 51 repeated week 50's ratio and the mix is now 66 % Nord-Kivu (CFR 57.1 %, Beni 65.2 %); the
   cumulative CFR is 50.3 %, the model's delay-corrected confirmed CFR 48.3 % (45.3–51.2 %). The organic +1 death median is
   **240** against a level of 246.1 (the observed Monday's 38 plus 0.856 of a simulated week).
   (b) **Revision mixture** (`DEATH_REVISION_P_CUM = (0.04, 0.09, 0.14, 0.18)`, `DEATH_REVISION_SIZE = 250`,
   `DEATH_REVISION_SIZE_SD_LOG = 0.40`): on each path a reconciliation step enters the INSP cumulative death series in at
   most one horizon week, with cumulative probability 0.04 by the end of +1, 0.09 by +2, 0.14 by +3, 0.18 by +4 (hazard 0.04,
   0.05, 0.05, 0.04), landing in that week's reported new deaths; its size is 250 × exp(N(0, 0.40)), a central 90 % range of
   ~130–480 that covers the Mandima-type (+104), Nord-Kivu-type (+166) and Ituri (+314) gaps. Cases are untouched. What
   changed since last run's 0.06 → 0.20: the standing box that announced the exercise in N-0206…N-0217 was dropped from
   N-0218 without a closure statement, twelve reports have passed without an adjustment, and a validation meeting is less
   likely to sit in the holiday fortnight; what keeps it near one in five at +4: the exercise was never declared closed,
   N-0220 / N-0221 still name "écarts de réconciliation des données", ECDC keeps "under continuous review and
   harmonisation", the 493 and the ledger gaps (+166, +104) are unchanged, and the Tedros delegation put data on its agenda.
   The script prints the realised share: the revision landed on 0.181 of paths (0.040 / 0.090 / 0.140 / 0.181 by +1…+4).
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution, i.e. the bounds of
the central q % interval; `median` is the 0.5 quantile. Counts are rounded to integers after quantile extraction and the
ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 (27 Dec) | 299 | 361 | **408** | 464 | 560 |
| cases | new | +2 (3 Jan) | 254 | 340 | **417** | 509 | 682 |
| cases | new | +3 (10 Jan) | 222 | 325 | **422** | 549 | 802 |
| cases | new | +4 (17 Jan) | 189 | 302 | **419** | 579 | 928 |
| cases | cumulative | +1 | 14,008 | 14,070 | **14,117** | 14,173 | 14,269 |
| cases | cumulative | +2 | 14,298 | 14,429 | **14,539** | 14,669 | 14,900 |
| cases | cumulative | +3 | 14,549 | 14,773 | **14,968** | 15,207 | 15,647 |
| cases | cumulative | +4 | 14,768 | 15,093 | **15,393** | 15,774 | 16,525 |
| deaths | new | +1 | 178 | 213 | **242** | 276 | 365 |
| deaths | new | +2 | 147 | 195 | **239** | 296 | 438 |
| deaths | new | +3 | 129 | 188 | **244** | 323 | 501 |
| deaths | new | +4 | 112 | 177 | **243** | 340 | 554 |
| deaths | cumulative | +1 | 7,057 | 7,092 | **7,121** | 7,155 | 7,244 |
| deaths | cumulative | +2 | 7,233 | 7,305 | **7,369** | 7,450 | 7,644 |
| deaths | cumulative | +3 | 7,392 | 7,516 | **7,630** | 7,775 | 8,046 |
| deaths | cumulative | +4 | 7,534 | 7,718 | **7,891** | 8,105 | 8,514 |

(The CSV carries all nineteen quantile columns; the `+1` cumulative row equals 13,709 + the `+1` new row at every column,
e.g. 13,709 + 408 = 14,117; 6,879 + 242 = 7,121.)

**Interval width across horizons.** The +1 90 % band for new cases is 299–560 (×0.73–1.37 of the median; log half-width
0.31): one day observed, six simulated, with the NB noise (CV 0.11), the growth prior (sd 0.13), the holiday factor and the
25 % shock mixture. It widens to 254–682 at +2 (×0.61–1.64), 222–802 at +3 and 189–928 at +4 (×0.45–2.21) as the AR(1)
growth path compounds (the g quantiles are ±0.22 at every horizon; what compounds is their product) — the upper tail widens
faster than the lower in count space because the paths are lognormal-like. The cumulative bands widen more slowly in
relative terms (14,008–14,269 at +1 = ±0.9 %, 14,768–16,525 at +4 = −4 % / +7 %) because the anchor is fixed and only the
increments are uncertain. The death bands are relatively wider (+1 ×0.74–1.51) for the lower NB size, the ratio's own
uncertainty and the revision mixture's right tail (365 at hi90 at +1 against 325 without the revision).

**Reading.** The central path is a plateau with a faint lean: +1 at 408 (the observed Monday's 50 plus a holiday-shaded
remainder), then 417, 422, 419 as the holiday factor lifts and the attractor pulls at −1 %/week. The probability that +1
prints below week 51's 431 is 0.61. The published model's 468 (344–634) for the overlapping week to 25 Dec sits at this
run's hi30; its last six frozen one-week forecasts over-predicted and the latest fell outside its own 90 % interval, so its
central value is read as information about the upper half of the distribution rather than as the centre. Deaths follow at
~0.57 of cases with a 4 % chance of a +250-type reconciliation step at +1 (18 % by +4). Watch-points that would move the
next run: a Christmas-week count under ~360 (the Monday profile already points there) would confirm the holiday read; a
Nord-Kivu week above ~320 with Mutwanga and Kalunguta still rising would reverse the lean; an N-0222-type seam, a settled or
spreading strike, a Mabalako / Djugu dump, or the harmonisation landing.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases**: 475 → 383 → 487 → 463 → 486 → 508 → 472 → 458 → 442 → 454 → 480 → 474 → 438 → 431; log steps −0.22, +0.24,
  −0.05, +0.05, +0.04, −0.07, −0.03, −0.04, +0.03, +0.06, −0.01, −0.08, −0.02; fourteen-week OLS slope **−0.001/week**
  (thirteen-week −0.000, eight-week −0.007, four-week −0.040, three-week −0.048); the published model's Rt at 18 Dec is
  0.85–1.01 (30 % CrI; 90 % 0.64–1.33), growth −0.011 to +0.001/day (30 %), R on 25 Dec ~0.93 (0.61–1.40); "0 of 8
  provinces are more likely than not to be growing" (Nord-Kivu 49 %, Ituri 14 %); zone P(R > 1) Butembo 56 %, Katwa 54 %,
  Kalunguta 53 %, Vuhovi 52 %, Kyondo 48 %, Mutwanga / Oicha / Mabalako 42 %, Beni 30 %, Mandima 18 %, Rwampara 15 %, Bunia
  13 %; the Council of Ministers: two provinces in sustained transmission, two sporadic, four inactive; the WHO DG: the four
  violent provinces still transmit. The halving time on the three-week slope is ~14 weeks, on the fourteen-week slope the
  series is flat — neither is a trend; three declines totalling −10 % inside one noise sd each move the Numbers attractor but
  do not make a decline regime. Positivity 8–28 % (NK) and 6–17 % (Ituri) on ~450–730 samples/day, alerts 4,500–5,800/day,
  validated suspects ~290–560/day. **Current regime: plateau** — 383–640 for twenty-one weeks and 383–508 for fourteen; the
  last four steps are each within a noise sd and net to −5 % over four weeks. Nord-Kivu's engine is Beni + Mutwanga +
  Oicha + Kalunguta + Katwa (+ Butembo, Musienene, Mabalako, Kyondo, Vuhovi), Ituri's Bunia + Mandima + Rwampara + Mambasa +
  Mangala + Nizi; Haut-Uélé and Tshopo are sporadic to silent.
- **New deaths**: 222 → 192 → 224 → 233 → 221 → 285 → 239 → 228 → 239 → 239 → 250 → 302 → 251 → 244; log steps −0.15, +0.15,
  +0.04, −0.05, +0.25, −0.18, −0.05, +0.05, 0.00, +0.05, +0.19, −0.18, −0.03; fourteen-week OLS slope +0.016/week (the
  week-49 spike reverted in a week and the series has settled at ~0.56–0.57 of cases with Nord-Kivu's share holding the
  ratio up); the death series lags cases by roughly a week and is noisier (daily 26–43 this week). **Current regime:
  plateau** — with a reconciliation step in the *reported* series at 4–18 % (§4.1 step 4b) that, if it lands, is read by the
  classifier as a reacceleration of reported deaths in that week and as an excursion thereafter.

`TP_CURRENT_REGIME = "plateau"` for both metrics.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 simulated paths of the *new* reported series (never the cumulative) and
assigns the path at each horizon to exactly one regime by the **net log change at the end of +k relative to now**,
`r_k = log(new_+k / level_now)` with `level_now` = 433.1 (cases) / 246.1 (deaths):

| regime | rule (plateau regime) | reading |
|---|---|---|
| `reacceleration` | `r_k > +TP_PLATEAU_BAND` (= +0.15, i.e. > 503 cases / > 286 deaths) | net upward: the week ends materially above today's level |
| `peak_decline` | `r_k < −0.15` (< 373 cases / < 212 deaths) | net downward: the plateau breaks into a decline |
| `plateau` | `|r_k| ≤ 0.15` **and** an intermediate week left ±`TP_EXCURSION_BAND` (= ±0.30, i.e. < 321 or > 585 cases; < 182 or > 332 deaths) | up-then-down / down-then-up: a substantial excursion that nets to zero |
| `continued_trend` | `|r_k| ≤ 0.15` with no such excursion | the plateau simply persists |

`any_substantial_change = reacceleration + plateau + peak_decline`; `continued_trend = 1 − any_substantial_change`.
Components are rounded to two decimals first and the aggregates are formed from the rounded components, so the identities
hold exactly in the CSV. `TP_PLATEAU_BAND = 0.15` is tied, as in every previous run, to the reported series' own one-step
noise (sd of the weekly log step 0.104); `TP_EXCURSION_BAND = 0.30` is two noise sds. At +1 there is no intermediate week, so
`plateau` is 0 by construction and every inside-band path is `continued_trend`. Probabilities are point-in-time (the
classification is re-done at each horizon), so they need not be monotone in k.

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.56 | 0.44 | 0.00 | 0.31 | 0.13 |
| cases | +2 | 0.36 | 0.64 | 0.03 | 0.35 | 0.26 |
| cases | +3 | 0.23 | 0.77 | 0.07 | 0.37 | 0.33 |
| cases | +4 | 0.16 | 0.84 | 0.09 | 0.40 | 0.35 |
| deaths | +1 | 0.57 | 0.43 | 0.00 | 0.23 | 0.20 |
| deaths | +2 | 0.32 | 0.68 | 0.05 | 0.34 | 0.29 |
| deaths | +3 | 0.19 | 0.81 | 0.10 | 0.36 | 0.35 |
| deaths | +4 | 0.12 | 0.88 | 0.13 | 0.38 | 0.37 |

**Reading.** At +1 the median case path (408) sits 6 % under the level (433.1; r = −0.060), inside the ±15 % band (373–503),
which holds 0.56 of the paths; the tails are **asymmetric, 0.31 down against 0.13 up** — the observed Monday (50, below its
profile share), the holiday factor and the attractor all push the same way, and one observed day narrows the band around
a point below the level, so a week under 373 (i.e. the six remaining days under ~323, which is 54/day against the week-51
mean of 62) is reached by nearly a third of the paths while a week above 503 needs the remaining days to average > 75.
From +2 the split narrows (0.35 / 0.26, 0.37 / 0.33, 0.40 / 0.35): the holiday factor lifts, the AR(1) forgets the Monday,
and only the −1 % attractor keeps the downward side ahead; by +4 the compounding random walk has carried 0.75 of the paths
out of the band in one direction or the other, `plateau` (excursion-and-return) reaches 0.09, and `continued_trend` falls to
0.16 — the arithmetic statement that a fourteen-week-old plateau in a series with 10 % weekly noise is not expected to still
look like one four weeks on. One more week of this series is read as more likely to break down than up (the strikes and
holidays on the reporting side; Ituri and Haut-Uélé easing on the epidemiological side) and from +2 as nearly even.
**Deaths** at +1: 0.57 / 0.23 / 0.20 — the organic distribution alone (median 240 against a level of 246.1, r = −0.025)
gives 0.58 `continued_trend`, 0.25 `peak_decline` and 0.17 `reacceleration` (printed by a diagnostic run of the script's
classifier on `new_d_organic`); the revision mixture moves 0.04 of the paths at +1 into `reacceleration` (a +250 step takes
a 240 week to ~490, r = +0.69), net 0.57 / 0.23 / 0.20. The death tails are nearer symmetric than the case tails because
the death level no longer carries a spike (246.1 against an organic expectation of ~240) and the observed Monday's 38 is at
its profile share. At +2…+4 the paths on which the revision has landed and passed are classified `plateau` (an excursion
beyond ±0.30 that nets back inside the band) — the death `plateau` component (0.05–0.13) exceeds the case one (0.03–0.09)
for this reason — while the paths on which it lands in that week join `reacceleration` (0.29 → 0.37 against the cases'
0.26 → 0.35); `continued_trend` for deaths is 0.12 at +4. The regimes are defined on the reported series, so this is the
correct reading of a reporting artefact the series may carry.

**Against last run**: `any_substantial_change` for cases moves 0.46/0.65/0.77/0.84 → **0.44/0.64/0.77/0.84** (the +1 value
down 0.02 for the observed day narrowing the band; the +1 tails now 0.31 / 0.13 instead of 0.24 / 0.22 — the lean); for
deaths 0.54/0.71/0.82/0.90 → **0.43/0.68/0.81/0.88**, the +1 tails 0.23 / 0.20 (the level no longer carrying the spike; the
revision share down 0.06 → 0.04).

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every Numbers path, a weekly importation hazard per neighbour and integrates it:

- **Base rate** `base = (SPILL_PRIOR_EVENTS + SPILL_OBS_EVENTS) / (SPILL_PRIOR_CASES + SPILL_OBS_CASES)` = (2 + 1.9) /
  (3,470 + 11,410) = **2.62 × 10⁻⁴ export events per DRC confirmed case** (was 2.70 × 10⁻⁴) — a Gamma-Poisson posterior
  mean. Prior: the Kivu 2018–20 outbreak produced two export events to Uganda in 3,470 cases. Likelihood: this outbreak has
  produced **1.9 weighted events** (unchanged: the Kenyan index 1.0, the Nigerian case 0.5, the Mutwanga patient who died in
  Uganda 0.4) over the ~11,410 confirmed cases since Uganda's last import (16 Jul; cumulative ~2,300 then → 13,709 now). No
  new export event occurred 14–22 Dec: WHO DON 636, US CDC (21 Dec), Africa CDC (19 and 21 Dec), ECDC (17 Dec), UKHSA (wk50)
  and IOM SitRep 31 list the same countries; Kenya's declaration is due 23 Dec; South Sudan's 119 alerts are all negative;
  CAR, Uganda and Tanzania say "no case"; no neighbour published a suspect. Uganda's own May–July episode is *not* counted
  in the likelihood because it was concurrent with the DRC declaration; it is what defines Uganda's destination share and
  onward-transmission probability.
- **Current weekly hazard** `H_i,now = base × level_cases × SPILL_DEST_SHARE_i × SPILL_PROXIMITY_i`, so Uganda's is
  2.62e-4 × 433.1 × 0.55 × 1.5 = **0.094/week** (a 31 % four-week cumulative probability on a flat DRC path; last run
  0.087/week). On each path the hazard scales with the simulated national weekly cases (`new_c / level_cases`); the
  provincial mix is held at its current value (the descriptive border shares from `BORDER_PROVINCES` are Uganda 0.72,
  Rwanda 0.22, South Sudan 0.05, Tanzania 0.04, Burundi 0.03, Zambia 0.03, Angola 0.02, CAR 0.003, RoC 0.000 — Rwanda's and
  Uganda's rose again with Nord-Kivu's share).
- **Border-belt proximity multiplier** (`SPILL_PROXIMITY`; 1.0 unless named). The hazard is proportional to *national*
  weekly cases, so a change in *where* the cases are relative to a border is invisible to it; this factor carries what changed
  inside the national count. The script computes the border belt's share of national incidence from `BORDER_BELT_WEEKLY`:
  Uganda's belt (Mutwanga, Aru, Mahagi, Ariwara, Tchomia) was **4.6 % of national incidence in week 50 and 11.6 % in week
  51** (Mutwanga 49, its highest week ever; Ariwara 1); South Sudan's (Aru, Dungu, Watsa) stayed at 0.9 % (Watsa 4 / 4);
  CAR's (Wapinda, Dakwa, Yakoma, Bosobolo) fell 0.2 % → 0. The multipliers are **Uganda 1.5 (was 1.3), South Sudan 1.1
  (unchanged), CAR 1.1 (was 1.2)**. Uganda: 1.3 was set on a 5–6 % belt share and the two-week mean is now 8.1 %; the week
  also printed a body intercepted on its way from Mutwanga to Kasindi-Lubiriha, "évasions du CTE et menaces contre les
  équipes à Mutwanga", Mutwanga contact follow-up at 57.2 %, the last PoC-confirmed case in AS Bulongo (Mutwanga), seven PoC
  on strike with Nord-Kivu PoC completeness at 61 %, 72 patients "sortis sans avis médical", festive-season mobility and an
  anthrax response now competing for Mutwanga's teams; held below the step's upper alternative (1.7) because the land border
  is closed, Mutwanga's 49 sit inside the Kasindi-side belt that the October export already priced, and the Kasindi
  escapees of 30 Oct never produced a Ugandan case. South Sudan stays at 1.1: the belt is flat and the alerts negative; the
  two Haut-Uélé escapees and the Adi / Laybo refugee return-flow keep it above 1. CAR falls to 1.1: the belt printed 0 after
  the silent +1 of 13 Dec, no contacts are under follow-up, MSF leaves on 31 Dec.
- **Destination shares** (`SPILL_DEST_SHARE`, sum to 1 over the nine neighbours plus "other"):

| destination | share | rests on |
|---|---|---|
| Uganda | 0.55 (unchanged) | the only neighbour with realised precedent (2019 ×2; 2026 ×15 imports) and the staging country of both October exports; Mutwanga 49 (record), Beni 108, Oicha 32, Kalunguta 25, Katwa 21; Uganda's MoH: importation risk "remained high"; Uganda's PoE line blind in IOM's table; shaded by the closed land border (no December reopening found), the 21-day quarantine, the learner-movement ban, and the fact that both October exports were *confirmed* outside the neighbour set |
| other | 0.12 (was 0.11) | Kenya-type and Nigeria-type air exports and medevacs; both chains closed (Nigeria over 7 Dec, Kenya 23 Dec); +0.01 from CAR |
| South Sudan | 0.08 (unchanged) | Watsa 4 / week, Haut-Uélé 11 → 6, Ariwara +1 on the tri-border, "2 évadés" in the Haut-Uélé CTE lines, ~30,000 South Sudanese refugees arriving in Adi / Laybo (a return-flow corridor); against it 119 alerts all negative, 228,833 screened 7–15 Dec with 0 verified alerts, Juba thermal scanners |
| Central African Republic | 0.07 (was 0.08) | the belt silent (Wapinda / Yakoma unchanged, "aucun contact", a PPL admitted to and discharged from the Yakoma CTE), the Viadana exposure mostly elapsed, no December follow-up on Bodouna → Kémo; MSF's exit and the unfinished Béma CTE are detection-side caveats, not hazard |
| Rwanda | 0.07 (unchanged) | Kibirizi / Kanyabayonga still at one case; Goma, Kayna, Alimbongo silent; the 30-day entry bar unchanged; Rubavu quarantine site equipped |
| Republic of the Congo | 0.04 (unchanged) | Ubangi river corridor from Nord-Ubangi (silent) and Sud-Ubangi (clean since September); health-worker vaccination since 16 Nov |
| Burundi | 0.03 (unchanged) | a new wave toward Gatumba after the Sange fighting (20 Dec) on top of ~3,300 arrivals by 1 Dec; 42,096 IOM screenings / 0 alerts — a dense corridor without a source (Sud-Kivu 0 confirmed since 29 May; Uvira 0) |
| Tanzania | 0.02 | Priority 2; Mabamba / Kyaka screening units, Tanga VHF centre; nothing else |
| Zambia | 0.01 | Priority 2; nothing since July |
| Angola | 0.01 | Priority 2; nothing since August |

- `P(imported by +k) = 1 − exp(−Σ_{j≤k} h_i(j))` per path; **`ANY_NEIGHBOUR` is computed per path as
  `1 − Π_i (1 − p_i,path)` and then averaged** — the stated dependence assumption is *conditional independence of neighbours
  given the DRC trajectory*, which the shared path makes positively dependent (a resurgent DRC week raises every hazard at
  once). This keeps `max_i p_i ≤ ANY ≤ Σ_i p_i` by construction; after rounding to three decimals the bounds are re-imposed
  on the rounded values (`emit_spread`).
- **Local transmission**: an importation observed by week j can yield a confirmed locally acquired case reported from week
  j + 1 (`SPILL_LOCAL_LAG_WEEKS = 1`), with probability `SPILL_ONWARD_P_i` (Uganda 0.35 = 5 local cases from ~3 import
  clusters in 2026; South Sudan / CAR 0.45 for weak systems; Rwanda 0.25 for the highest readiness; others 0.35–0.40), plus
  35 % credit (`same_week_w`) for an importation early in the week whose onward case is confirmed before the week ends.
  `local ≤ imported` is enforced per path.
- **Realised exposures** (`EXPOSURES`; independent of the DRC path; a neighbour-confirmed secondary case counts for
  `imported_case` — any origin — as well as `local_transmission`):
  - **Kept, reduced**: Bas-Uélé's "cas positif évadé de Viadana dont le statut reste à clarifier" (INSP N-0208, 8 Dec; no
    follow-up through N-0221; Bas-Uélé's labs ran 0 positives all week): CAR-side import 0.002 → 0.001, timing (0.70, 1.00,
    1.00, 1.00).
  - **Added**: the Haut-Uélé CTE movement lines of N-0219 and N-0221 print "2 évadés" (no names, zones or recapture noted;
    Watsa / Durba is ~40 km from the South Sudan border): a South Sudan-side import 0.002 with timing (0.40, 0.80, 1.00,
    1.00), no local slot.

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.086 / 0.168 / 0.244 / 0.314 | 0.011 / 0.040 / 0.068 / 0.094 |
| South Sudan | 0.010 / 0.021 / 0.032 / 0.042 | 0.002 / 0.006 / 0.010 / 0.015 |
| Central African Republic | 0.009 / 0.018 / 0.027 / 0.036 | 0.001 / 0.005 / 0.009 / 0.013 |
| Rwanda | 0.008 / 0.016 / 0.024 / 0.032 | 0.001 / 0.003 / 0.005 / 0.007 |
| Republic of the Congo | 0.004 / 0.009 / 0.014 / 0.018 | 0.001 / 0.002 / 0.004 / 0.006 |
| Burundi | 0.003 / 0.007 / 0.010 / 0.014 | 0.000 / 0.002 / 0.003 / 0.005 |
| Tanzania | 0.002 / 0.004 / 0.007 / 0.009 | 0.000 / 0.001 / 0.002 / 0.003 |
| Zambia | 0.001 / 0.002 / 0.003 / 0.005 | 0.000 / 0.001 / 0.001 / 0.001 |
| Angola | 0.001 / 0.002 / 0.003 / 0.005 | 0.000 / 0.001 / 0.001 / 0.001 |
| **ANY_NEIGHBOUR** | **0.121 / 0.231 / 0.329 / 0.414** | **0.016 / 0.059 / 0.100 / 0.139** |

**How the DRC trajectory enters each neighbour's number.** Every hazard is proportional to the simulated national weekly
cases on that path, so the slightly leaning central path leaves the four-week cumulative hazard a little under its
current-level value, and the `reacceleration` tail (0.13–0.35 of paths) is where most of the importation mass sits; the
`peak_decline` tail (0.31–0.40) lowers it. Uganda is driven by Nord-Kivu + Ituri (Beni 108, Oicha 32, Kalunguta 25, Katwa 21
and **Mutwanga 49 at the crossing — 11.6 % of national incidence this week after 4.6 %**; Ariwara 1; Aru, Mahagi, Tchomia
0), Rwanda by southern Nord-Kivu (Kibirizi 1 and silent, Lubero 0, Kayna and Alimbongo silent) and Sud-Kivu (silent), South
Sudan by Haut-Uélé (Watsa 4, Wamba 1, Pawa 1) and northern Ituri (Ariwara 1, Aru 0), CAR and RoC by Nord-Ubangi (silent),
Bas-Uélé's evaded positive and Sud-Ubangi (silent). Uganda's numbers decompose as: base hazard 0.094/week (0.09 at +1 →
0.31 at +4 on the central path) with no realised exposure.

**What moved versus last run.** Uganda's `imported_case` rises slightly (0.084 → **0.086** at +1; 0.303 → **0.314** at +4):
the higher multiplier (1.3 → 1.5, +15 %) against the lower level (448.8 → 433.1), the lower base rate (more cases, no new
event) and the leaning path. `ANY_NEIGHBOUR` imported_case at +4 is 0.414 (last run 0.419); South Sudan 0.044 → **0.042**
(the escapee exposure offsetting the lower level); CAR 0.050 → **0.036** (share 0.08 → 0.07, multiplier 1.2 → 1.1, the
Viadana exposure halved); Rwanda 0.035 → 0.032; every other neighbour is within ±0.002 of last run. **Drivers not
assessed**: whether the Kasindi, Haut-Uélé or Viadana escapees were ever found (no report by the cutoff); the Bujumbura
body's result; where the Sange / Uvira displaced inside Burundi went; whether Kibirizi's case has links across the Bunagana
/ Rutshuru axis; Uganda-side alert or contact counts (none published; Fort Portal's "~250 alerts a week" is the only
figure; IOM's table has no Ugandan screening data); IOM flow monitoring for 14–20 Dec (SitRep 32 not out); any CAR, Rwandan,
Congolese, Zambian or Angolan December surveillance count; whether Uganda will ease the border for the holidays; the effect
of the Mutwanga anthrax response on the zone's Ebola surveillance.

---

## 7. Underreporting (present-state nowcast)

### 7.1 Method

`reporting_rate_draws` combines named signals on the logit scale by precision weighting — each signal is (median reporting
rate it implies, logit-scale sd) — then widens the posterior sd by `UR_EXTRA_SD = 0.35` in quadrature because every signal
is surveillance-derived and shares the same blind spots (no serosurvey exists for this outbreak). The result is ONE
logit-normal distribution per metric of *ever reported ÷ true*; `underreporting_rate = 1 − rr` and
`underreporting_factor = 1 / rr` are read off the same draws, so their quantiles are the flipped quantiles of `rr`
(`lo90` of `underreporting_rate` = 1 − `hi90` of `reporting_rate`, and so on).

**Cases** (`UR_SIGNALS_CASES`; precision weights 0.19, 0.19, 0.13, 0.13, 0.19, 0.19):

| signal | implied rr (median) | logit sd | rests on |
|---|---|---|---|
| epiforecasts confirmed / modelled infections | 0.58 (was 0.56) | 0.50 | 22 Dec build (data cut 18 Dec): `p_drc_national` 30 % 0.525–0.636, 60 % 0.472–0.706, 90 % 0.387–0.812; cumulative infections 30 % 25,469–30,280 against 13,566 confirmed ("1.5–2.9 times" at 90 %) |
| epiforecasts onset-triangle ascertainment | 0.40 (unchanged) | 0.50 | "median modelled ascertainment" 30 % 0.364–0.431, 60 % 0.329–0.472, 90 % 0.270–0.542 (22 Dec build) |
| MoH "confirmed = one third of all cases" | 0.35 | 0.60 | AP, 13 Oct; no newer official ratio; ECDC (17 Dec): "likely … larger than currently reported" because of "gaps in epidemiological information and limited follow-up of contacts"; WHO DG (11, 20 Dec): "six in ten deaths … outside treatment centres, suggesting many infections are detected late or not at all"; DON 636: "ongoing undetected transmission" |
| chain visibility | 0.29 (was 0.30) | 0.60 | Africa CDC (3 Dec): only 11 % of confirmed cases were known contacts; follow-up 73.5–78.9 % over the week ("aucune province n'atteint ce seuil" on 17 Dec), Nord-Kivu 65.6–75.7 % with Beni's contacts lost > 72 h during the strike and Mutwanga at 57.2 %; Ituri's 11,549 flagged by INSP as a probable double count; Mabalako ~1,000–1,100 contacts lost; 72 Nord-Kivu patients "sortis sans avis médical"; WHO AFRO: "one confirmed case in three is still identified only after death" |
| alert cascade | 0.41 (was 0.42) | 0.50 | INSP SE41: 61.2 % of validated alerts tested × ~0.75 share of true cases that raise an alert; week 51: 7 PoC on strike, > 300 Nizi agents on strike, Oicha 18 of 27 health areas, Ituri ambulances 15 of 38, Mahagi teams unavailable, NK new-sample positivity climbing to 28 % on the window's fewest NK samples (testing narrower, not deeper), CODECO attacks on the Djugu sites with gunfire around Drodro hospital, Bas-Uélé's samples mostly invalid, Tshopo 0 confirmed on 7–10 swabs/day, 214 bodies intercepted at Ituri PoC, the anthrax diversion, the security pillar silent; counter-signals: Ituri labs 199–266 samples/day with no closure, isolation down to 890, free care in 14 Ituri zones, the Mabalako RRT, the Tedros visit |
| CFR coherence | 0.60 (unchanged) | 0.50 | observed confirmed CFR 50.3 %, delay-corrected 48.3 % (45.3–51.2 %), structural 0.49–0.54 (30 %), vs the HCW cohort 28 % (Uganda-run units 15–18 %), the therapeutic-trial cohort 24 % and historical BDBV 30–50 %; given death reporting ~0.72, a true CFR of 35–45 % implies rr_c ≈ 0.6–0.7 |

**Deaths** (`UR_SIGNALS_DEATHS`; weights 0.34, 0.28, 0.19, 0.19):

| signal | implied rr | logit sd | rests on |
|---|---|---|---|
| epiforecasts `death_ascertainment` | 0.89 (unchanged) | 0.45 | 30 % 0.879–0.915, 60 % 0.851–0.929, 90 % 0.795–0.950 (22 Dec build, fitted on the un-harmonised series) |
| community-death capture | 0.57 (unchanged) | 0.50 | 155 of week 51's 244 deaths (64 %) swab-positive community deaths (ESR 30: 64 % in week 49); Tedros: "six in ten deaths … outside of treatment centres"; Mandima's MCZ 511 vs INSP's 407; the Nord-Kivu ledger +166 (Beni 1,059 vs 976); 214 bodies intercepted at Ituri PoC (22 positive), a body intercepted Mutwanga → Kasindi; body-bag and decontamination refusals at Beni / Katwa / Butembo / Mabalako; six burial-team members attacked in Ituri; the Beni EDS back on an unpaid promise; Tshopo 0 of 7–10 swabs; an unswabbed or un-alerted community death is never counted (DRC reports zero probable deaths); counter: EDS escorted to the Beni cemeteries, Red Cross SDB vehicles, the funeral ban |
| excess-grave satellite analysis | 0.55 (unchanged) | 0.60 | Reuters (23 Nov): Bunia 1,077 excess deaths vs 707 official by early November; Mongbwalu +25 % by August; excess all-cause deaths include indirect and non-Ebola deaths and Bunia is the worst-hit town, so the implied confirmed-death capture (~0.5–0.7 in Bunia) is read as 0.55 nationally with a wide sd; no new analysis |
| CFR coherence | 0.68 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ≈ 0.45 and true CFR 35–45 % |

Signals that could **not** be assessed: any serosurvey; health-service utilisation after June; the share of suspected cases
never tested after the SE41 window (no SE48–SE51 table); deaths still pending among recent cases (handled by the lag mix in
Numbers, not here); the composition of the Nord-Kivu provincial surplus (+75 / +166), of Mandima's +104 and Katwa's +81
(probable deaths counted locally, confirmed deaths awaiting national entry, or double counts) and of the 493 unallocated
Ituri CTE deaths; how much of Bunia's excess mortality is indirect; the fate of the dispersed Nizi, Cantine, Mabalako and
Djugu contacts; what Bafwasende and the 28 silent zones have not reported; the Viadana and Haut-Uélé escapees; the reason
for the isolation count's fall (1,143 → 890: discharges, deaths, or a tile correction).

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.294 | 0.382 | **0.451** | 0.520 | 0.618 |
| cases | underreporting_rate | 0.382 | 0.480 | **0.549** | 0.618 | 0.706 |
| cases | underreporting_factor | 1.62 | 1.92 | **2.22** | 2.61 | 3.41 |
| deaths | reporting_rate | 0.564 | 0.663 | **0.726** | 0.780 | 0.844 |
| deaths | underreporting_rate | 0.156 | 0.220 | **0.274** | 0.337 | 0.436 |
| deaths | underreporting_factor | 1.19 | 1.28 | **1.38** | 1.51 | 1.77 |

Posterior logit mean/sd: cases −0.203 / 0.411; deaths +0.973 / 0.438 (computed from the signal tables above by
`reporting_rate_draws`).

**Reading and reconciliation.** The case rate moves 0.448 → **0.451**: the model's `p_drc_national` is read one notch higher
(0.58, its 30 % interval having moved up to 0.525–0.636), while the chain-visibility and alert-cascade signals pull down one
notch each for the strike week, the 57 % follow-up in Mutwanga, the lost Mabalako contacts and a positivity that rose on
fewer samples — the first move slightly outweighs the second. Death reporting is unchanged at **0.726**: no signal moved
(64 % community deaths again; the ledgers and Mandima unchanged; the model's 0.89 unchanged). Implied true burden at the
anchor: 13,709 / 0.451 ≈ **30,400 infections** (at the top of the model's 30 % CrI 25,469–30,280 at the 18 Dec cut) and
6,879 / 0.726 ≈ **9,475 deaths**, an **implied true CFR of 31 %** — at the low end of the historical BDBV range (30 % in 2007,
50 % in 2012) and consistent with the health-worker cohort's 28 % and the trial cohort's 24 %. If the harmonisation is still
real, further confirmed deaths exist and are pending; they belong to late reporting (§8, §9.3), and on their arrival the
*reported* death count rises without the true count changing — the death reporting rate nowcast here (ever reported ÷ true)
already counts them as eventually reported; the Bunia graves that no one swabbed and Mandima's unswabbed community deaths
are the part that never arrives.

---

## 8. Late reporting (recent-week backfill, cohort = week 51 by onset / by date of death)

### 8.1 Method

`simulate_late` draws, for each of 40,000 scenarios, a delay distribution and simulates a cohort of 400 *eventually
reported* events whose occurrence dates are uniform over the seven days of the week; it then computes the share reported
by the week's end (day 0) and by 7, 14, 21 and 28 days after it. `unreported_this_week` = 1 − share reported by day 0;
`still_unreported_+k` = 1 − share reported by day 7k; `late_report_+k` = still_+(k−1) − still_+k. The identities
`unreported_this_week = Σ late_+k + still_+4` and `still_+k = unreported_this_week − Σ_{j≤k} late_+j` therefore hold exactly
on every scenario; the CSV quantiles are taken per quantity, so they hold only approximately for the medians (the script
prints the median identity gap: +0.011 for cases, +0.012 for deaths), while at every quantile level `still` is
non-increasing in k and ≤ `unreported_this_week` (checked).

The delay is a mixture: a "fast" gamma (onset → confirmed report; mean `LR_CASE_DELAY_MEAN = 7.0` d drawn with
lognormal sd `0.15` across scenarios, shape `2.2`) and a "slow" backlog gamma (mean `LR_CASE_BACKLOG_MEAN = 21` d, shape 2)
with mixing probability `LR_CASE_BACKLOG_P = 0.16` (was 0.15; lognormal sd 0.5 across scenarios, capped at 0.5). The mixture
puts ~0.52 of eventual reports within 7 days of onset (computed from the parameters by a diagnostic draw), matching the
published model's 0.518–0.583 (30 % 0.544–0.560; its fitted onset-to-report gamma has shape 0.88–1.04 and scale 2.45–3.01 d,
i.e. a mean of ~2.6 d from onset *report* to confirmation on its own onset series, while WHO AFRO's onset-to-report median is
5 d with a 90th percentile of 14 d). What changed: the backlog share rises for the holiday fortnight (investigation,
sampling and data entry deferred by days, the `HOLIDAY_REPORT_FACTOR` shortfall re-entering here), the Nizi strike and the
CODECO attacks cutting Ituri zones off again, the Mutwanga anthrax diversion, the continuing PoC strike, Haut-Uélé's 3 of 13
labs and Bas-Uélé's invalid samples; against it the riposte-provider strike was lifted on 17 Dec with contacts seen up four
points the next day, Ituri's labs ran 199–266 samples/day without closure, and Ituri positivity is 6–17 %. Deaths: fast
gamma mean `3.3` d (sd 0.20, shape 1.6; in-care deaths next day, community deaths by post-mortem swab in 1–4 d) and backlog
`0.16` (unchanged; the harmonisation channel has gone quiet in print but not closed; the PoC body interceptions, refusals
and the attacked burial team keep the queue). `LR_PUBLICATION_LAG_DAYS = 0`: counts are keyed on the reporting date, so the
1.5–2.1-day upload lag is not a reporting delay.

Signals that could **not** be assessed: any INSP onset-date line list after SitRep 200 (the SitReps print no symptom-onset
figure; the model's onset stream is frozen at 21 Oct); the size of Nord-Kivu's "résultats non ventilés" queue this week;
whether the 493 will be allocated by zone (national-neutral) or added (national-positive); how the Christmas / New Year
days will actually be staffed; whether the Nizi strike ends inside +1.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.690 | 0.745 | **0.780** | 0.810 | 0.853 |
| cases | late_report_fraction | +1 | 0.390 | 0.440 | **0.470** | 0.495 | 0.527 |
| cases | late_report_fraction | +2 | 0.117 | 0.155 | **0.182** | 0.208 | 0.245 |
| cases | late_report_fraction | +3 | 0.027 | 0.045 | **0.060** | 0.078 | 0.105 |
| cases | late_report_fraction | +4 | 0.010 | 0.018 | **0.025** | 0.035 | 0.055 |
| cases | still_unreported_fraction | +1 | 0.193 | 0.255 | **0.305** | 0.360 | 0.445 |
| cases | still_unreported_fraction | +2 | 0.060 | 0.093 | **0.120** | 0.157 | 0.225 |
| cases | still_unreported_fraction | +3 | 0.025 | 0.042 | **0.060** | 0.083 | 0.130 |
| cases | still_unreported_fraction | +4 | 0.012 | 0.022 | **0.032** | 0.047 | 0.078 |
| deaths | unreported_this_week | 0 | 0.410 | 0.480 | **0.532** | 0.585 | 0.665 |
| deaths | late_report_fraction | +1 | 0.292 | 0.340 | **0.373** | 0.405 | 0.448 |
| deaths | late_report_fraction | +2 | 0.027 | 0.047 | **0.065** | 0.085 | 0.120 |
| deaths | late_report_fraction | +3 | 0.010 | 0.020 | **0.030** | 0.045 | 0.072 |
| deaths | late_report_fraction | +4 | 0.005 | 0.013 | **0.020** | 0.030 | 0.050 |
| deaths | still_unreported_fraction | +1 | 0.070 | 0.110 | **0.147** | 0.198 | 0.297 |
| deaths | still_unreported_fraction | +2 | 0.035 | 0.057 | **0.083** | 0.118 | 0.190 |
| deaths | still_unreported_fraction | +3 | 0.020 | 0.035 | **0.052** | 0.075 | 0.123 |
| deaths | still_unreported_fraction | +4 | 0.010 | 0.022 | **0.032** | 0.047 | 0.078 |

**Reading.** 78 % of the week-51 onset cohort's eventual confirmed reports had not been reported by Sunday 20 Dec (the
onset-to-report delay is of the order of the week itself), 47 % arrive in the week to 27 Dec, 18 % in the week to 3 Jan, 6 %
and 2.5 % after, and 3.2 % later than four weeks (the backlog tail). Deaths are faster: 53 % unreported at the week's end, 37
% arriving within a week, 3.2 % after four weeks. Against last run the case `unreported_this_week` is 0.775 → 0.780 and
`still_+4` 0.032 → 0.032 (the higher backlog share moves ~0.5 % of the cohort from +1 into +2…+4); deaths are unchanged.
The right-truncation magnitude (the model's "expected confirmed cases at cut-off 13,679–15,021" against 13,566 reported)
is consistent with this: a few hundred cases with onset before 18 Dec are still to be confirmed.

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points

The regime probabilities are computed by `classify_paths` from the same 40,000 paths of `new_c` and `new_d` that produce the
Numbers quantiles (§5.2), never from the median alone: each path is classified at each horizon by its own net change and the
path weights (uniform) are summed. The median case path (408 at +1) is `continued_trend`; 0.31 of the paths end +1 below
373 and 0.13 above 503, and these tails are exactly the lo30-ish and hi85-ish regions of the Numbers distribution (the
Numbers lo30 at +1 is 381, the hi80 is 520). The deaths' `reacceleration` component at +1 (0.20) contains the 0.04 of paths
on which the revision lands (the Numbers hi90 for +1 deaths, 365 vs 325 without the revision, is the same mass). The
attractor (−0.01) the classifier reads is the Numbers attractor; the classifier's reference level is the Numbers level.

### 9.2 Numbers ↔ Underreporting

The Numbers forecast *reported* counts. Ascertainment is assumed **stable over the window** at the nowcast's level (cases
0.45, deaths 0.73), with two named exceptions that are changes in reporting, not in transmission: the `HOLIDAY_REPORT_FACTOR`
(−3 % / −2 % of the mean at +1 / +2, a deferral recovered in late reporting) and the reporting-shock mixture (25 % per
week, symmetric; the strikes, the attacks and the ledgers). The reported death-to-case relationship (0.572 of the lagged
case mix) is consistent with the different ascertainment of the two series: rr_d / rr_c = 0.726 / 0.451 = 1.61, so a true
CFR of ~31 % (§7.2) is reported as 0.31 × 1.61 ≈ 0.50 — the observed cumulative CFR (50.3 %) — and the weekly ratio of 0.57
on the lagged mix is that cumulative CFR plus Nord-Kivu's higher-CFR weight in the current mix. The death-revision mixture
is a change in *reported* deaths with no change in true deaths (a transfer from "pending" to "reported"), which is why it
sits in Numbers and in late reporting (§9.3) and not in the reporting-rate nowcast.

### 9.3 Late reporting ↔ Underreporting

The two partition the missing reports: underreporting is the share that never arrives (1 − rr), late reporting the delay
among the share that does. Implied share of the week-51 cohort's *true* cases reported by +k, `rr × (1 − still_+k)` with
the medians (printed by the script): cases **0.313, 0.397, 0.424, 0.436** (→ 0.451 as k → ∞); deaths **0.619, 0.666,
0.688, 0.702** (→ 0.726). Plausibility: by +2 (3 Jan) about 40 % of the true week-51 infections and two-thirds of the true
week-51 deaths are in the confirmed series, the remainder being either in the backlog (few per cent) or never ascertained
(55 % of cases, 27 % of deaths). This matches the model's picture — reported-by-T onsets 8,498–11,824 against 19,460–38,848
onsets to date — and the WHO reading that a third of confirmed cases are found only after death (those enter the series
with a death-length delay and are part of the "fast" component here, not of underreporting). The assumption that the
cohort's ascertainment matches the nowcast is stated, not tested; a strike-and-holiday week could ascertain *less* than the
average, in which case the cohort's eventual rr is below 0.45 and the +1/+2 reported counts in Numbers are correspondingly
lower — the direction the holiday factor and the attractor already lean.

### 9.4 Late reporting ↔ Numbers

Late reports arriving inside the horizon weeks are part of the reported counts in Numbers. On the plateau the inflow of
newly confirmed cases from earlier onset weeks balances the outflow of the current week's unreported cases: a week's
reported count ≈ 0.22 × (this onset week's eventual total) + 0.47 × (last week's) + 0.18 × (two weeks ago) + … — stable
weights on a stable series give the stable level the Numbers use. The holiday shortfall (−3 % / −2 % of the mean) is the
one place the two deliverables share a parameter: it is assumed to be deferred (raising `LR_CASE_BACKLOG_P` to 0.16) rather
than lost, so the Numbers do not add it back explicitly in +3/+4 (it is inside the noise) and the reporting-rate nowcast
is untouched. A dip in the reported series inside +1 — a Christmas week around 360–400 — should be read in that light:
partly a real easing (the attractor), partly deferral (recoverable late reports), and a rebound week in +2/+3 would not be a
reacceleration of transmission. The death-revision mass (4 % at +1, 18 % by +4) is the same "pending confirmed deaths of
earlier cohorts" that the late-reporting backlog component (0.16) describes for the current cohort; both are in the same
direction and neither is in the nowcast.

### 9.5 Spillover ↔ the rest

Same anchor (13,709 / 6,879 at 20 Dec), same level (433.1), same paths: every neighbour's hazard scales with the simulated
national weekly cases on the path, so the Turning-point `reacceleration` tail is where most importation mass sits and the
`peak_decline` tail where least; the slightly leaning central path leaves the four-week cumulative probabilities a little
below last run's except where a multiplier moved. The hotspot read is shared: Nord-Kivu at 66 % of incidence with Mutwanga's
record week at the Kasindi / Mpondwe crossing drives Uganda (multiplier 1.5) and, through the provincial shares, Rwanda; the
easing of Haut-Uélé (6) and the flat Watsa belt keep South Sudan at 1.1 with two escapees as an exposure; the silent
Nord-Ubangi belt lowers CAR. The underreporting nowcast enters implicitly: the base rate is per *confirmed* case and the
export precedents were themselves confirmed abroad, so unascertained DRC cases are inside the rate; a neighbour's detection
capacity (Uganda's screening data unavailable; CAR's CTE unfinished; South Sudan's night screening gaps) is what limits
`imported_case` to *officially confirmed* cases and is carried by the destination shares.

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** (16 rows): header exact; lo90 ≤ … ≤ median ≤ … ≤ hi90 on every row; all counts non-negative integers;
  cumulative ≥ anchor (13,709 / 6,879) at every quantile; cumulative non-decreasing across +1…+4 at every quantile; `+1`
  cumulative = anchor + `+1` new at every one of the nineteen quantile columns.
- **Turning points** (40 rows): `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau +
  peak_decline + reacceleration` exactly (components rounded first); all probabilities in [0, 1]; computed from the Numbers
  paths; non-monotone across horizons allowed (and realised for `plateau`).
- **Spillover** (80 rows): non-decreasing across +1…+4 for every neighbour and event; `local_transmission ≤ imported_case`
  everywhere; `max_i p_i ≤ ANY_NEIGHBOUR ≤ min(1, Σ_i p_i)` at every horizon and event (e.g. +4 imported: max 0.314 ≤
  0.414 ≤ Σ 0.475).
- **Underreporting** (6 rows): `underreporting_rate` = 1 − flipped `reporting_rate` within 0.0015 at every quantile;
  `underreporting_factor` = 1 / flipped `reporting_rate` within 0.02; rates in (0, 1]; ordering on every row.
- **Late reporting** (18 rows): `still_unreported` non-increasing in k and ≤ `unreported_this_week` at every quantile; all
  fractions in [0, 1]; the identities hold exactly on every scenario (median gap +0.011 / +0.012 printed).
- **Shared frame**: `forecast_date` 2026-12-23 and `anchor_date` 2026-12-20 identical in all five CSVs; `days_from_anchor`
  7 / 14 / 21 / 28; `horizon_date` 2026-12-27 / 2027-01-03 / 2027-01-10 / 2027-01-17; `current_week_ending` 2026-12-20.
- **Determinism**: a second run of the script reproduced all five files byte for byte (md5 compared).

---

## 11. Limitations

- **The holiday factor is a judgment with thin evidence.** No quantitative precedent for Christmas-week reporting in this
  outbreak exists; the −3 % / −2 % is deliberately small and named so it can be scored next run.
- **The attractor rule is mechanical.** Three declines totalling −10 % move `G_LONGRUN` to −0.01 whatever their cause; the
  external reads happen to agree this week, but a strike-driven dip would trigger the same rule.
- **One observed day is a double-edged input**: it narrows +1 but anchors it on a Monday that may be a posting artefact (the
  N-0220 / N-0221 pair came late; the Monday profile share is the least stable of the seven).
- **The revision mixture is a guess about a process that has gone silent**: 4–18 % with a 130–480 size covers the known
  ledger gaps, but the harmonisation could land as a zone allocation (national-neutral), a provincial-base step (+166 /
  +314), a subtraction (Lubunga-type), or never.
- **Spillover rests on 1.9 weighted events** and a border-belt multiplier that reads one record week in Mutwanga; the
  Uganda-side surveillance picture is blind (no screening or alert data in IOM's table; "~250 alerts a week" from one EOC).
- **Underreporting has no serosurvey**; every signal is model- or surveillance-derived and the 0.35 extra sd is a judgment.
- **Late reporting has no onset line list** after SitRep 200 and is calibrated to the published model's 7-day share.
- **The information cutoff fell before N-0222**; Tuesday 22 Dec is unobserved and will be the second observed day in the
  scoring of +1.

---

## 12. Summary

The run anchors on an observed, seam-free week: 13,709 confirmed cases / 6,879 confirmed deaths at Sunday 20 Dec (INSP
N-0220), week 51 = 431 / 244, the lowest case week since September and the third consecutive decline inside a fourteen-week
plateau (383–508), with Nord-Kivu at 66 % of incidence (Mutwanga's record week at the Ugandan border, Beni 108, Oicha and
Kalunguta rising) and Ituri, Haut-Uélé and Tshopo easing; Monday 21 Dec (50 / 38) is observed inside +1. The previous run's
+1 calls were realised within 4 % (447 → 431, 252 → 244), both turning points as called, no revision, no neighbour case. The
central path is a plateau with a faint lean: +1 median 408 new cases (90 % 299–560; Christmas week, two live strikes, a −1 %
attractor by the series' own three-decline rule, a named −3 % holiday factor), then 417, 422, 419; deaths 242 at +1 on a
0.572 ratio with a 4 % chance of a +250-type reconciliation step (18 % by +4); four-week cumulative medians 15,393 / 7,891.
Turning points read the same paths: continued plateau 0.56 at +1 with the tails 0.31 down / 0.13 up, even from +2; deaths
0.57 / 0.23 / 0.20. Spillover: ANY_NEIGHBOUR imported case 0.12 → 0.41 over +1…+4, Uganda 0.09 → 0.31 (multiplier raised for
the belt's jump to 11.6 %), South Sudan 0.04 and CAR 0.04 at +4, local transmission anywhere 0.14 by +4; no neighbour has a
case or a pending alert. Case reporting is nowcast at 0.45 (90 % 0.29–0.62), death reporting 0.73 (0.56–0.84), an implied
true burden of ~30,400 infections and ~9,475 deaths; 78 % of week 51's eventually-reported cases (53 % of deaths) were still
unreported at the anchor, 47 % (37 %) arriving in the week to 27 Dec and ~3 % after four weeks. The five deliverables are
produced from one simulation and one set of named parameters, reconciled in §9, and pass every structural check.
