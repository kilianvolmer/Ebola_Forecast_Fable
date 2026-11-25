# BDBV 2026 DRC outbreak — full forecast, run 2026-11-25

**`forecast_date` 2026-11-25 (Wednesday, ISO week 48) · `anchor_date` 2026-11-22 (Sunday, end of epi week 47) ·
`current_week_ending` 2026-11-22 · horizons +1…+4 = 2026-11-29, 12-06, 12-13, 12-20 (`days_from_anchor` 7, 14, 21, 28) ·
`country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central African
Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Eighteenth weekly run of this series (previous runs are indexed in `forecasts/all/METHODS.md`). All five CSVs are produced
by **`reasoning/code/forecast_2026-11-25.py`** (numpy only, fixed seed 20261125, 40,000 Monte-Carlo paths);
`python3 reasoning/code/forecast_2026-11-25.py --check` rebuilds them byte for byte and runs the structural self-checks.
Every number in the CSVs is traceable to a `DATA` row or a named parameter in the `P = dict(...)` block of that script; this
document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-11-25_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-11-25_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-11-25_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-11-25_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-11-25_full.csv` | 18 |

---

## 0. Headline

**Tenth week of the plateau; the three-week decline ended; the response, not the virus, is what changed.** Weekly-new
confirmed cases: 475 (wk38) → 383 → 487 → 463 → 486 → 508 → 472 → 458 → 442 → **454** (wk47, +2.7 %); confirmed deaths 222 →
192 → 224 → 233 → 221 → 285 → 239 → 228 → 239 → **239**. The anchor Sunday is an observed SitRep: **11,886 confirmed cases /
5,832 confirmed deaths at 22 Nov** (INSP N-0192, uploaded 24 Nov 23:06 UTC in a batch with N-0191 and N-0193). Every SitRep
of the week was published (N-0186…N-0193; N-0172 of 2 Nov is still the only gap in the series), the seven stated 24-hour
case counts (72, 109, 67, 43, 39, 59, 65) sum exactly to the Sunday-to-Sunday difference, the stated deaths (39, 48, 37, 37,
23, 35, 22 = 241) exceed the cumulative step (239) by exactly the two Lubunga deaths withdrawn on 16 Nov, and every daily
step reconciles nationally, per province and per health zone. Monday 23 Nov (N-0193) printed **+69 / +35** and enters the +1
week as an observed day (`OBSERVED_IN_WINDOW`). The +314 Ituri death harmonisation was not re-applied in twenty-three
reports; the 493 "à ventiler" deaths are unchanged.

**The week was lumpy and the map tilted back to Nord-Kivu.** A 109-case Tuesday (Nord-Kivu 71, Beni 30, with 26 of 71
post-mortem swabs positive) was followed by 43 and 39 on 625–753 samples at 5.7–6.2 % positivity, the lowest of the plateau.
Nord-Kivu 169 → **227** (50 % of the week; Beni 71 → **105**, Mutwanga 14 → **28**, Oicha 25 → 29, Katwa 12 → 16), Ituri 227 →
**199** (Mandima 65 → 50, Mangala 31 → 18, Mambasa 24 → 17; Bunia 51 → 59, Nizi 14 → 18, Rwampara 13 → 17), Haut-Uélé 35 → 27
(Pawa 12, Wamba 10, Watsa 9 → 3), Tshopo 10 → **1**. A **69th health zone, Kibirizi** (Rutshuru territory, Nord-Kivu), entered
on 22 Nov with a swab-positive community death at Kanyabayonga — the first case in a territory with contested access and no
isolation capacity. Contact follow-up fell to **75.7 %** at the anchor (Nord-Kivu 71.6 %). Outside the SitReps: fighting
between FARDC and CRP rebels around Akwe, Lopa, Lindji and Iga-Barrière (Djugu, 25 km north of Bunia) from 21 Nov trapped WHO
staff in a maternity ward for three days, moved the WHO team out of Mongbwalu and halted contact tracing and vaccination in
that belt; the Isiro CTE went on a "grève sèche" from 21 Nov; the Butembo / Katwa / Musienene stoppage is unsettled with its
minimum service ended; Bafwasende's response is suspended after a community relay was killed; Reuters' satellite grave
counts (23 Nov) put Bunia's excess deaths above 1,000 against 707 official. WHO (DON 630, 20 Nov) kept the PHEIC and reads
"sustained, high-level transmission … overall"; the published model's Rt on data to 20 Nov is 0.90–1.03 (30 % CrI), Nord-Kivu
P(R > 1) 46 %.

**The previous run (2026-11-18) scored on the median again**: +1 median 448 new cases against **454** realised (ratio 1.013;
50 % band 399–502), deaths 236 against 239 (1.013; 50 % 208–270); cumulative 11,880 vs 11,886 and 5,829 vs 5,832; both
turning-point calls realised (`continued_trend`, given 0.63 for cases and 0.56 for deaths); the revision did not land (given
0.05); no neighbour reported a confirmed case (ANY_NEIGHBOUR imported 0.16 at +1). §3 scores it and §4.1 states what
changes: the trend window grows with the plateau (`TREND_WEEKS` 9 → 10), the long-run attractor returns from −0.01 to **0**
(the decline run it rested on ended), the observed Monday (69 / 35) enters +1, `P_SHOCK` rises 0.18 → **0.20** for the Djugu
fighting, the Isiro stoppage and the batch publication inside the +1 window, the death-revision mixture is cut again (0.05
→ **0.04** at +1; 0.14 → 0.12 at +4), Spillover raises Uganda's proximity multiplier on a border-belt share that doubled
(3.4 % → 6.4 %, Mutwanga 14 → 28), lowers South Sudan's and CAR's, moves one point of destination share from CAR to Rwanda
for Kibirizi, retires the Budaka and Bujumbura exposures, fades the Kasindi escapees and adds a Haut-Uélé-escapee exposure
for South Sudan; Underreporting adds the Reuters grave-count signal on the death side and reads the model's ascertainment
from its cumulative-infection ratio; Late reporting raises the backlog shares 0.13 → 0.14.

**Central path**: +1 median **447** new cases (90 % 334–598; Monday's 69 is observed, the remaining six days simulated),
then 447, 446, 446; deaths **230** at +1 (organic median 228, the mixture adding the 4 % revision mass; 90 % 169–348),
four-week cumulative median **13,692** cases (13,020–14,870) and **6,789** deaths (6,451–7,380). Turning points (plateau
regime, ±15 % band): continued plateau 0.62 at +1 falling to 0.18 at +4, `peak_decline` 0.20 → 0.38, `reacceleration` 0.18 →
0.37; for deaths 0.55 / 0.27 / 0.18 at +1. Spillover: `ANY_NEIGHBOUR` imported case 0.15 → 0.48 across +1…+4, Uganda 0.11 →
0.36, South Sudan 0.06 and CAR 0.05 at +4, every other neighbour ≤ 0.04. Case reporting is nowcast at **0.46** (90 %
0.30–0.62), death reporting at **0.73** (0.57–0.85); 78 % of week 47's eventually-reported cases (52 % of deaths) were still
unreported at the anchor, almost all arriving within two weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (retrieved 2026-11-25 00:30–01:30 UTC, i.e. at or before the information cutoff).

### 1.1 Primary: INSP daily situation reports (national MoH / Institut National de Santé Publique)

| SitRep | reporting date | uploaded (UTC, WordPress media API `date_gmt`) | URL |
|---|---|---|---|
| N-0185 (previous anchor) | 2026-11-15 | 2026-11-17 12:02 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N185_15-11-2026_VF-2.pdf |
| N-0186 | 2026-11-16 | 2026-11-17 19:12 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N186_16-11-2026_VF-1.pdf |
| N-0187 | 2026-11-17 | 2026-11-19 12:29 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N187_17-11-2026_corrige_VF.pdf |
| N-0188 | 2026-11-18 | 2026-11-19 15:18 (`_corrige_VF-2.pdf` of 20 Nov 16:02 byte-identical, md5 0687855566a8b8f4e4708cb62183cdc4) | https://insp.cd/wp-content/uploads/2026/11/SitRep_N188_18-11-2026_corrige_VF.pdf |
| N-0189 | 2026-11-19 | 2026-11-21 09:11 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N189_19-11-2026_corrige_VF.pdf |
| N-0190 | 2026-11-20 | 2026-11-22 09:31 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N190_20-11-2026_corrige_VF-1.pdf |
| N-0191 | 2026-11-21 | 2026-11-24 23:01 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N191_21-11-2026_corrige_VF-1-1.pdf |
| **N-0192** | **2026-11-22** | **2026-11-24 23:06** | https://insp.cd/wp-content/uploads/2026/11/SitRep_N192_22-11-2026_corrige_VF.pdf |
| N-0193 | 2026-11-23 | 2026-11-24 23:11 (newest asset on insp.cd at the cutoff) | https://insp.cd/wp-content/uploads/2026/11/SitRep_N193_23-11-2026_corrige_VF.pdf |
| N-0194 | 2026-11-24 | **not uploaded** at the cutoff (six guessed file names 404; media search empty) | — |
| INSP weekly table SE45 (CNC meeting 18 Nov; week 8–14 Nov) | 2026-11-14 | 2026-11-21 10:37 | https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE45_2026.pdf |
| INSP weekly tables SE46 / SE47 | — | **not published** (404) | — |

The media API (`https://insp.cd/wp-json/wp/v2/media?per_page=40&orderby=date&order=desc&media_type=application`, queried
25 Nov 00:35 UTC) and the posts API list N-0193 as the newest item; posts exist for every SitRep
(e.g. https://insp.cd/sitrep-n192-mve-bdbv-22-11-2026/, post date 2026-11-24T23:08:06). Publication lag this week was 1.4–3.1
days after the reporting date, with N-0191 / N-0192 / N-0193 released together on the evening of 24 Nov. Each PDF was
downloaded and text-extracted (`pdftotext -layout`); the headline box, Tableau 1 (province), Tableau 2 (province × health
zone), Tableau 3 (alerts), the laboratory, contact, EDS, case-management, PoE and vaccination sections were read, and every
daily delta reconciles with the SitRep's own stated 24-hour count nationally, per province and per zone (§2.1). Headline box =
Tableau 1 total = Tableau 2 total on every day.

Earlier days in the `DATA` block (30 Aug – 15 Nov, N-0108…N-0185) are carried from the previous runs' primary-sourced
tables. 16–21 Nov are reproduced identically by the INRB-UMIE `BDBV2026-Data` national series (build 24 Nov 14:17 UTC, through
SitRep 191; 25 key zones identical to N-0191's Tableau 2); 16 Nov by ECDC's 19 Nov update; 17 Nov by WHO DON 630 and US CDC
(19 Nov); 17–20 Nov by the epiforecasts `observations.toml` (data to 20 Nov); 20 Nov by US CDC (23 Nov) and UN News (23 Nov).

### 1.2 Cross-validation, modelling inputs and context

| source | published | data cut | URL |
|---|---|---|---|
| **ECDC epidemiological updates** of 16 and 19 Nov (11,376 / 5,568 at 14 Nov; **11,504 / 5,630 at 16 Nov**, "+128 cases / +64 deaths" since the 16 Nov update with Nord-Kivu 65, Ituri 53, Haut-Uélé 9, Tshopo 1; 1,743 in isolation, 3,142 recovered, 81.6 % of contacts followed; 68 of 178 zones in 8 provinces; no update dated 18, 20, 23, 24 or 25 Nov — the page announces weekly updates on Thursdays) | 2026-11-16 · 11-19 | 11-14 · 11-16 | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-16 · https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-19 |
| **US CDC situation summary** (DRC **11,762 / 5,775 at 20 Nov**, all countries 11,793 / 5,779: Uganda 20 / 2 + 1 probable, Kenya 9 / 2, Nigeria 1 / 0, France 1 / 0; "spreading substantially faster than previous Ebola outbreaks"; prior version of 19 Nov: DRC 11,613 / 5,678 at 17 Nov) · CDC CFA scenario assessment unchanged since 2 Nov (Scenario C; 10,498 / 5,107 at 31 Oct) | 2026-11-23 · 11-19 · 11-02 | 11-20 · 11-17 · 10-31 | https://www.cdc.gov/ebola/situation-summary/index.html · https://www.contagionlive.com/view/ebola-outbreak-climbs-11-645-cases-deaths-near-5700 · https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html |
| **WHO Disease Outbreak News 630** (DRC **11,613 / 5,678 at 17 Nov**, CFR 48.9 %, 3,148 recovered; 68 zones / 8 provinces, 48 with a case in the last 21 days; last 21 days 1,417 cases: Ituri 668 (−13 %), Nord-Kivu 635 (+8 %), Haut-Uélé 90 (+13 %), Tshopo 20 (−47 %), Nord-Ubangi 4; **Nord-Kivu 235 cases in the 7 days to 17 Nov, +40 %**; 452 of 720 deaths since 28 Oct in the community (63 %); contact follow-up 81 % over 14 days (Nord-Kivu 77 %, Tshopo 68 %); Watsa the most recently affected zone, 11 confirmed; third IHR EC met 17 Nov, the DG determined on 18 Nov that the event remains a PHEIC, "updated temporary recommendations to be issued in the coming days"; risk very high in DRC, high for Kenya, Nigeria and land-border neighbours; the UK's medevac'd health worker discharged 18 Nov) · **WHO DG opening remarks, third IHR EC, 17 Nov** ("400 to 500 new cases … every week"; "rapid transmission has been halted in most of the early epicentres" but "still expanding in some areas") · WHO statement 21 Nov via Al Jazeera 23 Nov ("some areas had seen a slight decline in cases, sustained, high-level transmission continues overall") · **WHO AFRO External SitRep 27** (data to 15 Nov: week 46 442 / 239; weeks 44–46 vs 41–43 cases −6.7 %, deaths −4.6 %, Ituri −12.1 %, Nord-Kivu −1.7 %, Haut-Uélé +16.9 %; community deaths 59.4 % in week 46; onset-to-report delay median 5 days, 90th percentile 14 days; 396 health-worker cases / 59 deaths; no Rt) · WHO continental plan Nov 2026 – May 2027 (24 Nov; planning scenarios, R0 sampled 1.15–1.35, no numeric projections) | 2026-11-20 · 11-17 · 11-23 · 11-18 · 11-24 | 11-17 · ~11-16 · ~11-21 · 11-15 · 11-17 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON630 · https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-third-ihr-emergency-committee-meeting-on-bundibugyo-virus-disease-epidemic-in-the-democratic-republic-of-the-congo---17-november-2026 · https://www.aljazeera.com/news/2026/11/23/who-chief-calls-for-peace-amid-heavy-fighting-in-ebola-hit-dr-congo-region · https://iris.who.int/bitstreams/987201a8-7f47-419b-a7d1-9665eb023e42/download · https://www.who.int/publications/i/item/9789240126978 |
| **epiforecasts *BVDOutbreakSize* real-time joint model, results build of 24 Nov** (summary "last updated 24 Nov, data as of 20 Nov", 11,762 confirmed; **Rt 30 % 0.90–1.03, 60 % 0.83–1.10, 90 % 0.70–1.30; growth −0.008 to +0.002/day (30 %; 90 % −0.025 to +0.020)**; cumulative infections 30 % 21,937–26,285, 60 % 19,882–29,179, 90 % 16,952–34,992 ("roughly 1.4–3.0×" confirmed); onset ascertainment 30 % 0.361–0.432, 90 % 0.266–0.557; death ascertainment 30 % 0.877–0.914, 90 % 0.786–0.952; 7-day reporting share 30 % 0.542–0.557, 90 % 0.516–0.583; structural CFR 30 % 0.49–0.55, delay-corrected confirmed CFR 47.8 % (44.6–51.1); **one-week forecast for the week to 27 Nov: 508 cases (90 % 366–703; 30 % 468–547) and 233 deaths (182–294)**; Rt on 27 Nov 0.96 (0.68–1.35); provinces P(R > 1): Ituri 33 % (R 0.63–1.30), Nord-Kivu 46 % (0.66–1.40), Haut-Uélé 47 %, Tshopo 34 %, Nord-Ubangi 65 %; zones: Beni 30 % (forecast ~89, 40–162), Bunia 36 % (56, 23–115), Mandima 22 % (41, 13–95), Oicha 51 %, Mutwanga 42 %, Mangala 41 %; joint fit converges "with warnings" (worst R-hat 1.02); evaluation: the frozen 13 Nov fit's forecast for the week to 20 Nov (30 % 499–580, 90 % 391–743) saw 446 — inside 90 %, below the 60 % band; pooled relative skill 2.38 vs persistence (worse), bias +0.29; deaths 243 vs 181–298 (30 % 218–245), bias +0.04) | 2026-11-24 | 2026-11-20 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary.html (also `estimates/national.html`, `estimates/province.html`, `forecasts/national.html`, `evaluation/forecast/national.html`); https://raw.githubusercontent.com/epiforecasts/BVDOutbreakSize/main/data/observations.toml |
| **INRB-UMIE BDBV2026-Data** (national series to 21 Nov: 11,504 / 5,630 (16 Nov) … 11,821 / 5,810 (21 Nov), identical to the SitReps day by day; SitRep 172 still missing; zone file at 21 Nov identical to N-0191 for 25 key zones; 22–23 Nov not yet in the repository) | build 2026-11-24 14:17 UTC ("CI: release build-2026-11-24", HEAD 33c0d403) | 2026-11-21 | https://github.com/INRB-UMIE/BDBV2026-Data |
| **Africa CDC six-month situation and response report** (20 Nov; data to 8 Nov: 11,021 / 5,358 in five countries; **only 11 % of confirmed cases with onset in weeks 19–45 (1,146 of 10,659) came from contact lists against a 95 % target**; "about 460 to 480 confirmed cases a week since late September", "a sustained plateau and not yet declining"; 51 of 67 zones active) · DG Kaseya (15 Nov, Reuters / Al Jazeera): "still not under control", > 80 % of new cases outside contact lists, > 65 % of deaths in the community; no Africa CDC briefing dated 18–25 Nov found | 2026-11-20 · 11-15 | 11-08 · ~11-14 | https://africacdc.org/download/the-bundibugyo-ebola-outbreak-in-africa-six-month-situation-and-response-report/ · https://www.aljazeera.com/news/2026/11/15/africa-cdc-says-ebola-outbreak-in-dr-congo-still-not-under-control · https://www.cidrap.umn.edu/ebola/ebola-dr-congo-6-months-rampant-spread-new-waves-violence |
| UKHSA Outbreaks under monitoring, week 46 (11,376 / 5,568 at 14 Nov; +334 / +181 on its Monday-to-Monday basis; 68 zones, Watsa new; Ituri 7,858 / 3,715, Nord-Kivu 2,860 / 1,590) — week 47 not published (404) | 2026-11-19 | 2026-11-14 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-46-week-ending-15-november-2026 |
| **Reuters satellite grave-count analysis** ("Fields of graves", via TimesLIVE 23 Nov): Bunia > 580 excess deaths by late June (7× the official toll then), ~950 by September (2×), **> 1,000 by early November against 707 official (> 50 % above)**; Mongbwalu's main cemetery 25 % above the official toll by August; Nyamurongo cemetery 2.4 graves/day pre-outbreak, > 9/day in June, 4.5 in early November; WHO (Le Polain): "We continue to find evidence that a proportion of cases and deaths were never detected" | 2026-11-23 | early Nov | https://timeslive.co.za/news/africa/2026-11-23-fields-of-graves-hidden-deaths-reveal-scale-of-drcs-ebola-disaster |
| **Security (Djugu / Bunia)**: WHO staff, MoH officials and partners sheltered in the maternity ward of the Akwe hospital from Sat 21 Nov during FARDC–CRP fighting; the DG called for safe passage (22 Nov); evacuated Tue 24 Nov "under very challenging circumstances"; **WHO temporarily relocated its Ebola team and partners from Mongbwalu**; contact tracing and vaccination halted in the area; CRP took Lopa and Lindji (22 Nov) and Iga-Barrière, ~25 km north of Bunia (23 Nov), then announced on 24 Nov that it halted its advance; thousands displaced into Bunia; WHO: > 87 attacks on health care in DRC since 1 Jan · Radio Okapi 20 Nov: **7 of 17 health centres in Mambasa-Centre closed** after ADF incursions, staff infected treating suspects without PPE; Juhudi health centre (Nia-Nia) burned; Bafwakoa closed · actualite.cd 22 Nov: WHO calls for the immediate evacuation of the Ituri team | 2026-11-23 · 11-24 · 11-20 · 11-22 | — | https://news.un.org/en/story/2026/11/1168858 · https://news.un.org/en/story/2026/11/1168865 · https://www.yahoo.com/news/world/articles/trapped-ebola-health-workers-rescued-161837971.html · https://www.riotimesonline.com/congo-crp-rebels-pause-bunia-advance-iga-barriere · https://www.radiookapi.net/2026/11/20/actualite/sante/insecurite-et-ebola-entrainent-la-fermeture-de-plusieurs-structures · https://actualite.cd/2026/11/22/ebola-en-ituri-loms-appelle-levacuation-immediate-et-securisee-de-lequipe-de-riposte |
| **Strikes**: Butembo / Katwa / Musienene CTE, transit-centre and IPC staff: "grève sèche" resumed 16 Nov; after a failed crisis meeting (16–17 Nov) the union ended the minimum service ("ne seront désormais plus présents dans les structures sanitaires spécialisées"); no resolution reported by 25 Nov · **Isiro CTE (Haut-Uélé): "grève sèche" from Sat 21 Nov, no minimum service, four months of unpaid salaries** (Radio Okapi 20 Nov) · Komanda–Yedi control points: no update since 13 Nov · N-0187/188/190: Tchomia strike; N-0191: PoC PK25 Koteli (Bas-Uélé) "grève sèche"; N-0191/192: Tshopo health-worker strike | 2026-11-22 · 11-17 · 11-20 | — | https://www.congoquotidien.com/2026/11/22/ebola-nord-kivu-arret-service-minimum/ · https://www.radiomoto.net/2026/11/17/nord-kivu-des-agents-des-cte-de-butembo-katwa-et-musienene-poursuivent-leur-greve-seche/ · https://www.radiookapi.net/2026/11/20/actualite/sante/riposte-contre-ebola-les-agents-disiro-annoncent-une-greve-pour-reclamer |
| **New zone Kibirizi (Rutshuru, Nord-Kivu)**: first confirmed case Sun 22 Nov at the CEPROMI reference centre, Kanyabayonga (Bwito chiefdom): a woman from the Mwendabandu quarter who died at the centre; "premier cas positif … dans la zone de santé de Kibirizi depuis le début de cette épidémie"; centre sealed, contacts being listed; the zone has no isolation or treatment facility; it borders Lubero (all 7 zones affected) and lies in the AFC/M23-influenced Rutshuru territory; Kirumba health centre (Kayna) closed 21 days after 2 confirmed cases (13 Nov) | 2026-11-23 | 11-22 | https://actualite.cd/2026/11/23/ebolarutshuru-un-premier-cas-confirme-kanyabayonga-dans-la-zone-de-sante-de-kibirizi · https://oeildafrique.com/2026/11/23/rdc-ebola-rutshuru-kanyabayonga/ |
| **Haut-Uélé / Watsa / Isiro**: WHO DON 630: Watsa 11 confirmed at 17 Nov (INSP table 12 at 21 Nov); Durba CTE "toujours pas opérationnel" (15 Nov); civil society (Bari-Logo, 23–24 Nov) demands INRB-validated counts for Durba and the accounts of the mining sector's USD 1.1 m (handed to Prof. Muyembe 17 Nov); Isiro CTE manager (17 Nov): 7 confirmed + 6 suspects, "une deuxième vague … après une accalmie d'environ trois semaines"; Dr Élysée Nako died at Isiro 16 Nov; Barrick / Kibali memo (12 Nov): two confirmed deaths linked to the Clinique Bavière and the Centre médical Julien Andavo | 2026-11-24 · 11-22 · 11-18 | — | https://actualite.cd/2026/11/24/haut-uele-durba-la-societe-civile-exige-la-publication-des-rapports-financier-et · https://www.congoquotidien.com/2026/11/22/ebola-isiro-sept-cas-confirmes/ · https://www.radiookapi.net/2026/11/18/actualite/sante/ebola-le-secteur-minier-mobilise-11-million-usd-pour-soutenir-la-0 · https://journaldesnations.net/kibali-barrick-alerte-son-personnel-la-notification-de-deux-cas-confirmes-debola-dans-les-communautes-environnantes/ |
| **Other provincial / zone ledgers**: Council of Ministers, 103rd session (20 Nov, via Reporter.cd 23 Nov): 109 new confirmed on 17 Nov, Nord-Kivu 71 = 65.1 %, Beni 30 cases / 14 deaths that day, 48 deaths (34 community / 14 CTE), 20 of 68 zones without new cases (15 > 42 days), 1,743 in isolation, contact follow-up 82.6 % · Prof. Akilimani (deputy head of the response, 19 Nov): 20 of 68 zones "ne sont plus en épidémie", 48 active zones "contrôlées", mobility in Ituri / Nord-Kivu / Haut-Uélé / Bas-Uélé mining areas the main driver · Tshopo DPS (19 Nov): 109 confirmed in 7 of 23 zones (Makiso-Kisangani 39, Kabondo 28, Bafwasende 20, Mangobo 12, Tshopo 8, Lubunga 1, Wanie-Rukula 1), violence against teams in Bafwasende · Wapinda youth parliament (22 Nov): "plus de 400 cas suspects", 7 confirmed, 2 deaths, actors "abandonnés depuis plus de 45 jours", no CTE · Mandima civil society: 627 / 445 at 15 Nov (no newer ledger) · Nord-Kivu provincial ledger: no figure dated 18–25 Nov found | 2026-11-23 · 11-23 · 11-19 · 11-23 | — | https://www.reporter.cd/ebola-beni-enregistre-30-nouveaux-cas-et-14-deces-le-nord-kivu-concentre-651-des-nouvelles-infections/ · https://www.congoquotidien.com/2026/11/23/ebola-confiance-mobilite-riposte/ · https://acp.cd/province/ebola-dans-la-tshopo-109-cas-confirmes-recenses-dans-sept-zones-de-sante/ · https://www.radiookapi.net/2026/11/23/actualite/sante/ebola-le-parlement-des-jeunes-de-wapinda-denonce-les-insuffisances-dans |
| **Uganda**: no confirmed, probable or suspected case 18–25 Nov in ECDC, US CDC (23 Nov), WHO DON 630 or the Ugandan press; **PS Atwine's National Task Force measures (19 Nov)**: in 34 high-risk border districts concerts / rallies suspended, returnees from DRC to undergo risk assessment and 21-day quarantine or monitored self-isolation, boarding students with exposure quarantined, day-scholar movement across the border prohibited, humanitarian workers and body transfers need DG clearance, illegal crossers "face prosecution", enhanced screening at Entebbe, hotels to keep ID registers; **Uganda commissioned its fourth Ebola treatment centre inside DRC, at Bulongo (Beni territory), 21 Nov**; Qatar (≈ 23 Nov) and the UAE (13 Nov) eased Ebola-related travel restrictions on Uganda; a new national preparedness plan in development; totals unchanged (20 / 2, over since August); **no follow-up on the two Kasindi escapees of 30 Oct or the Budaka absconder** | 2026-11-20 · 11-21 · ~11-23 | — | https://www.the-star.co.ke/news/2026-11-20-uganda-tightens-ebola-measures-along-drc-border · https://nilepost.co.ug/health-2/389007/uganda-bans-mass-gatherings-in-ebola-prone-border-districts-tightens-cross-border-controls · https://nilepost.co.ug/health-2/389387/uganda-commissions-fourth-ebola-treatment-centre-in-dr-congo · https://www.newvision.co.ug/category/news/uganda-sets-up-fourth-ebola-treatment-centre-NV_244568_112026 · https://observer.ug/news/qatar-eases-ebola-related-travel-restrictions-on-uganda/ |
| **South Sudan**: no confirmed case and no new alert dated 18–25 Nov; **WHO AFRO (20 Nov): readiness self-assessment 29 % (May) → 72.5 % (October); the October full-scale simulation (Juba, Yei, Yambio) showed the country "can detect BVD but cannot yet contain it safely"**; temporary isolation units in 8 of 15 high-risk counties; US State Department "grave threat" statement (16 Nov); 76 alerts to 30 Oct all negative or discarded; the Yei alert of early November has no published result; Aweil alert negative (5 Nov) | 2026-11-20 · 11-16 | — | https://afro.who.int/countries/south-sudan/news/south-sudan-strengthens-readiness-bundibugyo-virus-disease · https://eyeradio.org/us-says-ebola-is-a-grave-threat-to-south-sudan-urges-health-sector-funding/ |
| **CAR**: no case or alert; the Ministry's call for "vigilance accrue … aux points d'entrée" (23 Nov, headline only) after its 11 Nov warning that the threat is "de plus en plus croissante" with Yakoma's cases facing the Ouango-Gambo district; UNICEF vehicles / equipment handed over (16 Nov) · **Republic of the Congo**: preventive Ebola vaccination of health workers from 16 Nov (Minister Ibara, 13 Nov: "ne signifie pas qu'Ebola a été déclaré") · **Rwanda, Burundi, Tanzania, Zambia, Angola**: nothing dated 18–25 Nov (standing measures: Rwanda's land-PoE and airport screening and 21-day quarantine for arrivals from DRC; Burundi's Gatumba screening; Tanzania's e-declaration and screening since 17 Oct) · **Kenya**: 9 / 2 unchanged, 135 / 135 contacts traced, countdown to 23 Dec · **Nigeria**: 1 / 0, 62 contacts cleared 13 Nov, countdown from 27 Oct; no new country | 2026-11-23 · 11-16 · 11-13 · 11-20 | — | https://oubanguimedias.com/2026/11/11/ebola-rca-la-menace-se-fait-de-plus-en-plus-croissante-selon-le-ministere-de-la-sante/ · https://oubanguimedias.com/2026/11/16/lunicef-appuie-le-ministere-de-la-sante-en-materiels-roulants-et-equipements-pour-renforcer-la-preparation-contre-ebola/ · https://www.vox.cg/le-personnel-de-sante-se-fera-vacciner-contre-ebola-a-partir-du-16-novembre/ · https://peopledaily.digital/news/kenya-records-100-ebola-contact-tracing-as-december-23-target-approaches · https://dailytrust.com/ncdc-62-contacts-complete-ebola-monitoring-without-secondary-transmission/ |
| Wires / UN / NGO: UN News 23 Nov (11,762 / 5,775; Ituri > 8,000 cases, ~60 % of new infections); UN Geneva briefing 24 Nov; UNICEF 24 Nov (GBV survey, 1,062 women and girls in 5 Ituri zones); no AP, MSF, IFRC or OCHA item dated 18–25 Nov; **no peer-reviewed or preprint estimate of Rt, CFR, ascertainment, delays or forecasts for this outbreak 18–25 Nov** (medRxiv scan of all items posted 1–25 Nov: the only BDBV items are two immunology preprints, 4 and 23 Nov; no Eurosurveillance, MMWR, Lancet or Nature item) | 2026-11-23 · 11-24 · 11-24 | — | https://news.un.org/en/story/2026/11/1168858 · https://www.ungeneva.org/en/news-media/press-briefing/2026/11/un-geneva-press-briefing-4 · https://www.unicefusa.org/press/nearly-6-10-women-and-adolescent-girls-surveyed-ebola-hit-ituri-report-increase-violence-and |
| **INSP weekly table SE45** (CNC of 18 Nov, uploaded 21 Nov): week 8–14 Nov = 456 cases / 245 deaths vs 453 / 220 the week before; by province Ituri 244 / 121, Nord-Kivu 163 / 112 (death/case 68.7 %), Haut-Uélé 37 / 10, Tshopo 11 / 2, Nord-Ubangi 1 / 0; 21-day zone table to 7 Nov: Beni 309 (+75 %), Mandima 220, Bunia 160 (−13 %), Mutwanga 71 (+492 %), Mambasa 64; line-list deaths 19 Oct – 8 Nov 434 vs 564 (−23 %, "saisie récente incomplète"); 15 silent zones ≥ 21 days; **no EpiEstim table, no projections**; its "Tableau 1 au 15/11" actually carries N-0184 (14 Nov) figures | 2026-11-21 | 2026-11-14 | https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE45_2026.pdf |
| Previous run's sources carried forward (MoH "confirmed = a third of all cases", AP 13 Oct; INSP SE41 61.2 % of validated alerts tested; MMWR 75(35) alert testing 72 %; Kivu 2018–20 export precedent; Uganda outbreak-end statement 27 Aug; the Kasindi escapees of 30 Oct; the Bujumbura body of 10 Nov; MSF 12 Nov; the Mandima civil-society ledger of 15 Nov; the Nord-Kivu provincial ledger of 7 Nov; WHO DON 625; INSP SE43 / SE44) | — | — | listed in `reasoning/2026-11-18_all-forecast-full.md` §1 |

Searched and **not found** at the cutoff: INSP SitRep N-0194 and the SE46 / SE47 weekly tables; any INSP, Ministry or
Council-of-Ministers explanation, re-application or withdrawal of the +314 Ituri deaths or of the 493 "à ventiler"; ECDC
updates of 18, 20, 23, 24 and 25 Nov; any WHO DON after 630; the third IHR EC statement and updated temporary
recommendations; WHO AFRO SitRep 28; a CDC CFA update after 2 Nov; UKHSA week 47; an epiforecasts build on SitRep 191 or
later; any peer-reviewed or preprint estimate of Rt, CFR, ascertainment or delays for this outbreak 18–25 Nov; an Africa CDC
briefing dated 18–25 Nov; any Nord-Kivu or Ituri provincial cumulative figure dated 18–25 Nov; a settlement of the Butembo /
Katwa / Musienene or Isiro strikes; the fate of the ~180 Kelekele patients and contacts, the two Kasindi escapees, the Budaka
absconder, the Bujumbura body's test result, the Yei alert's result or Haut-Uélé's four escapees; an official Durba / Watsa
case breakdown; any confirmed, probable or published suspected BDBV case in any of the nine neighbours 18–25 Nov; any new
country with a case; any explanation of N-0193's isolation count (2,124 → 1,161).

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| date | SitRep | cum cases | cum deaths | 24 h cases (by province) | 24 h deaths (community swab+ / CTE) | samples / positives | contacts seen | Δ check |
|---|---|---|---|---|---|---|---|---|
| Sun 15 Nov | N-0185 | 11,432 | 5,593 | 56 (NK 29, It 23, HU 3, Tsh 1) | 25 = 18 + 7 | 435 / 56 (12.9 %) | 85.1 % | previous anchor |
| Mon 16 Nov | N-0186 | 11,504 | 5,630 | 72 (NK 36, It 30, HU 6) | 39 stated = 20 + 19; **cumulative +37** (Lubunga −2) | 488 / 72 (14.8 %) | 81.6 % | cases ✓; deaths: Tshopo 35 → 33 |
| Tue 17 Nov | N-0187 | 11,613 | 5,678 | **109** (NK 71 [Beni 30], It 35, HU 2, Tsh 1) | 48 = 34 + 14 | 668 / 109 (16.3 %) | 82.6 % | ✓ national, province, zone; NK lab 79 positives of 283 (26 of 71 post-mortem swabs); no backlog note |
| Wed 18 Nov | N-0188 | 11,680 | 5,715 | 67 (It 33, NK 28, HU 6) | 37 = 24 + 13 | 643 / 67 (10.4 %) | 79.2 % | ✓ |
| Thu 19 Nov | N-0189 | 11,723 | 5,752 | 43 (It 26, NK 16, HU 1) | 37 = 22 + 15 | 753 / 43 (**5.7 %**) | 85.3 % | ✓ nationally and per province; Ituri's zone 24-h columns printed blank while zone cumulatives step +26 / +13 (presentation) |
| Fri 20 Nov | N-0190 | 11,762 | 5,775 | 39 (It 23, NK 15, HU 1) | 23 = 17 + 6 | 625 / 39 (6.2 %) | 81.2 % | ✓; the lowest day since 7 Nov |
| Sat 21 Nov | N-0191 | 11,821 | 5,810 | 59 (NK 32, It 24, HU 3) | 35 = 23 + 12 | 752 / 59 (7.8 %) | 80.4 % | ✓; Bafwasende response suspended |
| **Sun 22 Nov** | **N-0192** | **11,886** | **5,832** | **65 (NK 29, It 28, HU 8 [Pawa 8])** | 22 = 18 + 4 | 310 / 65 (17.1 %) | **75.7 %** (NK 71.6, HU 72.3, It 80.5) | ✓ — **anchor**; **new zone Kibirizi** (69 / 178; 249 health areas); HU 4 escapees; 2 clandestine corpses intercepted in Ituri |
| Mon 23 Nov | N-0193 | 11,955 | 5,867 | 69 (It 34, NK 34, HU 1) | 35 = 22 + 13 | 505 / 69 (13.6 %) | 77.6 % | ✓ — observed day inside +1 (69 / 35); Ariwara +1; NK lab 89 results "non ventilés"; isolation 2,124 → 1,161 unexplained |
| Tue 24 Nov | N-0194 | not published | | | | | | |

"Δ check" = the change in the cumulative equals the SitRep's stated 24-hour count, nationally and per province and zone
(scripts `parse_sitrep.py` / `zones.py` / `provcheck.py` of the collection step; zone deltas sum to 454 for the week: Ituri
199 / 90, Nord-Kivu 227 / 139, Haut-Uélé 27 / 10, Tshopo 1 / 0). Week 47 = 11,886 − 11,432 = **454** / 5,832 − 5,593 = **239**,
the difference of two *observed* Sundays and exactly the sum of the seven stated daily case counts; the stated daily deaths
sum to 241 because N-0186's 39 included two Lubunga deaths that the cumulative had already dropped. On the seven days, 152 of
the 239 stated deaths (**64 %**) were swab-positive community deaths (59 % in week 46). Samples 4,239 (310–753/day, mean
606), positivity 5.7–17.1 %. The day-of-week profile over weeks 42–47 (printed by the script) is Mon 0.157, Tue 0.152, Wed
0.152, Thu 0.128, Fri 0.130, Sat 0.121, Sun 0.159 for cases: Monday carries ~16 % of a week, so the observed 69 of 23 Nov
reads as a Monday just under the level (it implies ~440 on the profile; the level implies a Monday of 71; the previous
Mondays: 72, 52, 74*, 62, 78, 85).

**The harmonisation.** Ituri cumulative deaths by SitRep: 3,725 (15 Nov) → 3,738 → 3,751 → 3,770 → 3,783 → 3,791 → 3,804 →
3,815 (22 Nov) → 3,832 (23 Nov); increments 13, 13, 19, 13, 8, 13, 11, 17 — each equal to the stated Ituri 24-hour deaths. The
"À ventiler" row prints **493 in every Tableau 2 from N-0185 to N-0193**, footnoted "*décès confirmés survenus dans les
différents CTE de la province qui sont en cours de ventilation", its CFR cell "NA" or "#DIV/0!"; zone deaths + 493 = province
deaths each day. National CFR 48.9–49.1 %. The string "314" appears in no SitRep outside PoE traveller and bed counts. WHO
DON 630 and WHO AFRO SitRep 27 print the reverted series.

### 2.2 Weekly series (Sunday-ending), de-contaminated

| week ending | new cases | new deaths | step (cases) | cum cases | cum deaths |
|---|---|---|---|---|---|
| 2026-07-26 (wk30) | 567 | 296 | — | 3,262 | 1,437 |
| 2026-08-02 (wk31) | 540 | 257 | 0.952 | 3,802 | 1,707 |
| 2026-08-09 (wk32) | 579 | 289 | 1.072 | 4,381 | 2,011 |
| 2026-08-16 (wk33) | 640 | 364 | 1.105 | 5,021 | 2,378 |
| 2026-08-23 (wk34) | 563 | 302 | 0.880 | 5,584 | 2,680 |
| 2026-08-30 (wk35) | 516 | 270 | 0.917 | 6,100 | 2,950 |
| 2026-09-06 (wk36) | 586 | 276 | 1.136 | 6,686 | 3,226 |
| 2026-09-13 (wk37) | 572 | 284 | 0.976 | 7,258 | 3,510 |
| 2026-09-20 (wk38) | 475 | 222 | 0.830 | 7,733 | 3,732 |
| 2026-09-27 (wk39) | 383 | 192 | 0.806 | 8,116 | 3,924 |
| 2026-10-04 (wk40) | 487 | 224 | 1.272 | 8,603 | 4,148 |
| 2026-10-11 (wk41) | 463 | 233 | 0.951 | 9,066 | 4,381 |
| 2026-10-18 (wk42) | 486 | 221 | 1.050 | 9,552 | 4,602 |
| 2026-10-25 (wk43) | 508 | 285 | 1.045 | 10,060 | 4,887 |
| 2026-11-01 (wk44) | 472 | 239 | 0.929 | 10,532 | 5,126 |
| 2026-11-08 (wk45) | 458 | 228 | 0.970 | 10,990 | 5,354 |
| 2026-11-15 (wk46) | 442 | 239 | 0.965 | 11,432 | 5,593 |
| **2026-11-22 (wk47)** | **454** | **239** | **1.027** | **11,886** | **5,832** |

Weeks 30–37 are the corrected series from the previous runs' corrections registers; weeks 38–46 from the daily tables of the
earlier runs; week 47 is computed from the daily table above. The sd of the weekly log step over weeks 31–47 is **0.114**;
the last four steps are −0.07, −0.03, −0.04, +0.03. The published model's one-week forecast for the week to 20 Nov (frozen
13 Nov fit; 30 % 499–580, 90 % 391–743) saw 446 — inside the 90 % band but below the 60 % band, bias +0.29; its zone-level
projections keep missing in both directions (Beni 89 [40; 162] is its central call for the week to 27 Nov after Beni printed
105), which remains the argument for forecasting the national aggregate.

### 2.3 Provincial structure

| province | cum 22 Nov (cases / deaths) | wk44 | wk45 | wk46 | **wk47** (daily 16–22 Nov) | wk47 deaths | CFR |
|---|---|---|---|---|---|---|---|
| Ituri | 8,080 / 3,815 (28/36 HZ) | 220 | 223 | 227 | **199** (30, 35, 33, 26, 23, 24, 28) | 90 | 47.2 % |
| Nord-Kivu | 3,116 / 1,740 (18/34) | 209 | 202 | 169 | **227** (36, 71, 28, 16, 15, 32, 29) | 139 | 55.8 % |
| Haut-Uélé | 553 / 235 (8/13) | 31 | 24 | 35 | **27** (6, 2, 6, 1, 1, 3, 8) | 10 | 42.5 % |
| Tshopo | 109 / 35 (7/23) | 9 | 6 | 10 | **1** (0, 1, 0, 0, 0, 0, 0) | 0 (−2 + 2) | 32.1 % |
| Bas-Uélé | 13 / 4 (4/11) | 0 | 0 | 0 | 0 | 0 | 30.8 % |
| Sud-Kivu | 3 / 1 | 0 | 0 | 0 | 0 | 0 | no case since 29 May |
| Sud-Ubangi | 2 / 1 | 0 | 0 | 0 | 0 | 0 | 50 days without a case |
| Nord-Ubangi | 10 / 1 (2/11) | 3 | 3 | 1 | **0** | 0 | Wapinda 6, Yakoma 4 flat |

69 of 178 health zones affected (Kibirizi added 22 Nov; "Aucune nouvelle zone" on every other day). Week-47 zone deltas on
the cumulative basis (wk46 in brackets): **Beni 105** (71), **Bunia 59** (51), **Mandima 50** (65), **Oicha 29** (25),
**Mutwanga 28** (14), Nizi 18 (14), Mangala 18 (31), Rwampara 17 (13), Mambasa 17 (24), Katwa 16 (12), Pawa 12 (12), Wamba 10
(5), Masereka 9 (7), Lita 8 (12), Butembo 7 (4), Kalunguta 7 (11), Mabalako 7 (7), Musienene 7 (5), Kyondo 5 (3), Watsa 3 (9),
Nyankunde 3 (1), Lubero 2 (1), Isiro 2 (4), Biena 2, Vuhovi 2 (7), Fataki 2, Nia-Nia 2 (1), Komanda 1 (2), Mongbwalu 1 (7), Kilo
1, Drodro 1, **Kibirizi 1 (new)**, Aru 1 (1), Kabondo 1; **Mahagi 0, Ariwara 0 (+1 on 23 Nov), Tchomia 0, Dungu 0, Wapinda 0
(1), Yakoma 0, Goma 0, Kayna 0, Alimbongo 0, Bafwasende 0**, and every Bas-Uélé, Sud-Kivu and Sud-Ubangi zone 0. On 17 Nov
alone Beni printed 30 cases and 14 deaths. Beni + Mandima + Bunia = 47 % of the week (42 %); the Nord-Kivu–Ituri border
belt (Beni, Oicha, Mabalako, Mutwanga, Mandima, Mambasa, Komanda, Lita) = 245 = **54 %** (50 %). The last two weeks'
provincial mix (the descriptive hotspot read used in §6) is Ituri 48 %, Nord-Kivu 44 %, Haut-Uélé 7 %, Tshopo 1 %,
Nord-Ubangi < 1 %. Mandima's civil-society ledger (627 / 445 at 15 Nov) now runs 58 cases *below* and 110 deaths above
INSP's 685 / 335; no Nord-Kivu provincial figure dated 18–25 Nov was found — the national series is the one forecast.

### 2.4 Operational indicators, week 47 (INSP N-0186…N-0193)

- **Laboratory**: 4,239 samples over the seven days (310–753/day), positivity 5.7–17.1 % nationally; the two low-positivity
  days (19–20 Nov, 753 and 625 samples) are the first days of the plateau under 7 %; Nord-Kivu 283 samples / 79 positives on
  17 Nov (37 of 165 new live samples, 16 of 47 re-samples, 26 of 71 post-mortem swabs), 136 new samples with **89 results
  "non ventilés"** on 23 Nov; Haut-Uélé **3 of 13 labs operational**, six PoE/PoC not reporting (connectivity); Tshopo's
  dedicated sample-transport vehicle withdrawn (N-0192).
- **Alerts**: 3,580 notified on 22 Nov, 433 validated suspects (12.1 %), 196 transferred to CT/CTE; Ituri 1,803 contacts
  pre-listed around 9 confirmed cases (N-0192).
- **Contacts**: 81.6 % (16 Nov) → 82.6 → 79.2 → 85.3 → 81.2 → 80.4 → **75.7 % (22 Nov; 24,696 of 32,645)** → 77.6 % (23 Nov);
  Nord-Kivu **71.6 % at the anchor**, Haut-Uélé 72.3 %, Ituri 80.5 %, Tshopo 85.0 %, Nord-Ubangi 100 %; WHO DON 630: 81 % over
  14 days; Africa CDC (20 Nov): only 11 % of confirmed cases ever came from contact lists.
- **Community deaths**: swab-positive community deaths 20, 34, 24, 22, 17, 23, 18 (16–22 Nov) = 152 of 239 stated (64 %); 22
  of 35 on 23 Nov. Nord-Kivu 67 death alerts / 58 EDS / **22 deferred** on 22 Nov, a swab-positive body seized from the EDS
  team at Musienene (N-0188), body bags refused at Kalunguta and Musienene (N-0191), 3 bodies unsecured (N-0193); Ituri 93
  EDS alerts / 71 done / 12 deferred (22 Nov), two corpses transported clandestinely and intercepted at Nizi / Iga-Barrière
  and Dele / Rwampara; Watsa 1 EDS failure.
- **Beds / isolation**: national "in isolation / CTE" 1,743 → 1,722 → 2,079 → 2,036 → 2,208 → **2,124 (22 Nov)** → 1,161 (23
  Nov, unexplained); recoveries 3,142 → 3,282 (140 in the week).
- **Security / access**: Bafwasende (Tshopo) — **temporary suspension of all response activities** after threats and the
  killing of a community relay (N-0191, N-0192); PoC Butuhe (Nord-Kivu) non-functional since 26 Sep; PoC Avakubi
  insecurity (N-0186, N-0191); Watsa: two suspects at CS Bon Berger refusing transfer to the CTE (N-0191…N-0193), **four
  patients "évadés"** in Haut-Uélé (Pawa, Wamba, a Watsa community-CTE suspect; N-0192). Outside the SitReps: the Djugu
  fighting (21–24 Nov) with the WHO team relocated from Mongbwalu, Mambasa's 7 of 17 centres closed, Juhudi (Nia-Nia)
  burned, Lwemba suspended since 16 Nov, Kirumba (Kayna) closed. No SitRep mentions the Akwe siege, the Mongbwalu relocation,
  the Butembo or the Isiro strike.
- **Workforce**: Tchomia strike (N-0187, N-0188, N-0190); PoC PK25 Koteli (Bas-Uélé) "grève sèche" (N-0191); Tshopo
  health-worker strike (N-0191, N-0192); a PoC staff strike over two months of per-diem arrears (N-0186); outside the
  SitReps the Butembo / Katwa / Musienene minimum service ended (~17 Nov) and the Isiro CTE stopped on 21 Nov over four
  months of unpaid salaries. Health-worker infections: 396 cases / 59 deaths nationally (WHO AFRO SitRep 27).
- **Vaccination / trials**: no BDBV-specific candidate dosing reported by 25 Nov (the two candidates are "to join the trial
  in the coming weeks"); Gavi plans to buy up to 1.5 m doses of the Oxford / SII candidate if effective; Nord-Kivu Ervebo
  stock-out reported 10 Nov. **Nothing here bends the forecast**: ring sizes are small and efficacy against BDBV is unknown.

### 2.5 Response context, 16–25 Nov (what could move *reported* counts in the window)

- **Detection-suppressing** (argue for an artefact share in any dip and for lumpy catch-up later): the Djugu fighting
  (contact tracing, sampling and vaccination halted north of Bunia from 21 Nov; the WHO team out of Mongbwalu; the Nizi /
  Mongbwalu / Rwampara / Iga-Barrière belt reports ~37 cases a week); the Isiro CTE stoppage from 21 Nov; the Butembo /
  Katwa / Musienene stoppage without minimum service; Bafwasende's suspension; Lwemba's suspension; Tshopo's transport
  vehicle withdrawn; Haut-Uélé's 3 of 13 labs; Mambasa's closed centres; the Tchomia and Bas-Uélé strikes; contacts at
  75.7 %; the batch publication of N-0191…193. These raise `P_SHOCK` to 0.20.
- **Detection-raising**: the Nord-Kivu lab's 89 pending results of 23 Nov; post-mortem sweeps of the kind that produced 26
  positives on 17 Nov; Kibirizi's first case (a cluster in a zone without an isolation unit surfaces late and in a lump);
  the > 1,000 lost contacts surfacing as community deaths; the Nord-Kivu and Mandima ledgers (+70 / +200 and +110 deaths) —
  any reconciliation is a step up; the Ituri harmonisation if re-applied (deaths only; carried separately, §4.1 step 4b).
  None imposes an ascertainment trend (§9.2).
- **Transmission-raising**: Nord-Kivu's rebound (169 → 227; Beni 105 with ¾ of its patients nosocomial per MSF, Mutwanga
  doubled); the first case in Rutshuru territory; thousands displaced into Bunia by the Djugu fighting; Mambasa's and
  Durba's unserved suspects; the Isiro "second wave"; the strikes removing care; contacts at 71.6 % in Nord-Kivu; > 80 % of
  cases outside contact lists.
- **Transmission-lowering / neutral**: Ituri 227 → 199 (Mandima, Mangala, Mambasa down), Haut-Uélé 35 → 27, Tshopo 10 → 1,
  Nord-Ubangi 0; positivity 5.7–7.8 % on three days; WHO AFRO's −6.7 % over 21 days; "halted in most of the early
  epicentres" (WHO DG), 20 of 68 zones out of epidemic (Akilimani); the published model's Rt 0.90–1.03 with Ituri P(R > 1)
  33 %; Uganda's measures (no effect on DRC counts).

---

## 3. Corrections register and evaluation of the previous run (2026-11-18)

**No publication gap, no seam beyond the one already absorbed.** Every SitRep N-0186…N-0193 exists. The previous anchor
(11,432 / 5,593) is confirmed unchanged by the N-0186 arithmetic (11,432 + 72 = 11,504) and by ECDC (19 Nov), WHO AFRO
SitRep 27 and INRB-UMIE. Every published daily delta 186 → 193 reconciles nationally, per province and per zone; the only
step / stated mismatch of the week is the Lubunga −2 of 16 Nov that the previous run already carried as the observed Monday
(+37 against 39 stated). The +314 harmonisation was not re-applied (§2.1). N-0189's blank Ituri zone columns and N-0193's
isolation-count drop are presentation issues that do not touch the case or death series.

**Scoring the 2026-11-18 forecast against week 47 (realised 454 / 239; anchor 11,886 / 5,832):**

| | forecast median | realised | ratio | 50 % band | 80 % band | 90 % band |
|---|---|---|---|---|---|---|
| +1 new cases | 448 | 454 | **1.013** | 399–502 (inside) | 360–558 | 337–598 (inside) |
| +1 new deaths | 236 | 239 | **1.013** | 208–270 (inside) | 186–315 | 173–423 (inside) |
| +1 cumulative cases | 11,880 | 11,886 | — | 11,831–11,934 (inside) | | 11,769–12,030 (inside) |
| +1 cumulative deaths | 5,829 | 5,832 | — | 5,801–5,863 (inside) | | 5,766–6,016 (inside) |
| turning point, cases +1 | continued 0.63 / peak 0.18 / reacc 0.19 | r = log(454 / 446.8) = +0.016 → `continued_trend` (plateau persists) | | | | |
| turning point, deaths +1 | continued 0.56 / peak 0.21 / reacc 0.23 | r = log(239 / 235.7) = +0.014 → `continued_trend` | | | | |
| death revision | P(landed by +1) 0.05 | did not land | | | | |
| spillover +1 | ANY imported 0.162, Uganda 0.111 | no neighbour reported a confirmed case by the cutoff | | | | |

The case call — a plateau around ~447 with a slight downward lean and an observed high Monday — was realised for the
seventh week running, with the forecast's error (6) half the no-change null's (12). The death call was realised almost
exactly (the organic median 233 would have scored 1.026); the 5 % revision mass did not land. The published model's
one-week-ahead for the week to 20 Nov (30 % 499–580) saw 446, bias +0.29; its new build (data to 20 Nov) forecasts 508
(366–703) for the week to 27 Nov, 14 % above this run's +1 median — the model's case stream has been biased high for six
consecutive evaluations.

**What changes as a result** (§4.1): (i) the plateau regime and the level blend are kept; (ii) the growth-prior window grows
with the plateau (`TREND_WEEKS` 9 → 10: 475 … 454 → +0.002/week), the shrunk prior being +0.001; (iii) the long-run attractor
returns **−0.01 → 0** (`G_LONGRUN`): the three-decline run it rested on ended with +2.7 %, Nord-Kivu rebounded 169 → 227 and
the response deteriorated (contacts 75.7 %, the Djugu fighting, two CTE stoppages, a new zone in Rutshuru), while the
published Rt stayed centred just below 1 and Ituri kept easing — the two sides now balance; (iv) the observed Monday (69 /
35) enters the +1 week as data; (v) `P_SHOCK` rises 0.18 → **0.20** for the named disruptions inside +1 (§2.5); (vi) the
**death-revision mixture is cut to 0.04 / 0.07 / 0.10 / 0.12** after a second week in which the +1 hazard did not realise
(twenty-three reports on the old series), size unchanged; (vii) Spillover raises Uganda's proximity multiplier 1.3 → 1.4 (belt
share 3.4 % → 6.4 %), lowers South Sudan's 1.2 → 1.1 and CAR's 1.3 → 1.2, moves one point of destination share from CAR (0.09
→ 0.08) to Rwanda (0.06 → 0.07) for Kibirizi, retires the Budaka and Bujumbura exposures, fades the Kasindi escapees (0.01 →
0.005) and adds a Haut-Uélé-escapee exposure for South Sudan (0.004); (viii) Underreporting reads the model's
confirmed-pipeline ascertainment from its cumulative-infection ratio (0.57 → 0.54), nudges chain visibility (0.34 → 0.33), the
alert cascade (0.45 → 0.44) and community-death capture (0.62 → 0.60) down and **adds the Reuters grave-count signal (0.55,
wide)** on the death side; (ix) Late reporting raises the backlog shares 0.13 → 0.14 for the Djugu disruption and the pending
Nord-Kivu results inside +1.

### Track record at +1, weekly-new cases, now seventeen runs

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
| **wk47** | **454** | **448** | **1.01** |

Geometric-mean realised/forecast **0.973**, log-sd **0.167** (was 0.971 / 0.172; printed by the script from `TRACK_RECORD`).
The 90 % bands have contained 16/17 at +1 and the 50 % bands 13/17. The empirical log-sd implies a 90 % half-width of
1.645 × 0.167 = 0.27 in log space; this run's model-based +1 band is ×0.75–1.34 of the median (log half-width ≈ 0.29; one of
the seven days is observed), matched to the empirical error. Directionally, the no-change null has beaten eight of seventeen
calls; the seven flat forecasts of the series (runs 10-07 to 11-18) are its seven most accurate.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = 0.7 × 454 + 0.3 × 442 = **450.4** (`LEVEL_WEIGHTS = (0.7, 0.3)`); `level_deaths` = 0.7 × 239 +
   0.3 × 239 = 239.0. Judgment call: "now" is a blend rather than the latest week because the series' one-step noise (11 %)
   is larger than its drift; this week has no stoppage or unpublished day but is the lumpiest of the plateau (109 then 43 /
   39), so the blend matters more than last week. The last three weeks' mean (451) sits on the blend, the last-eight-day
   run-rate (65.4/day = 458/week) just above it, and Monday's 69 implies ~440 on the day-of-week profile. The same weights
   apply to deaths.
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × OLS slope of log(weekly cases) over the last TREND_WEEKS = 10
   weeks` = 0.5 × (+0.0021) = **+0.001**. The script prints the slope for every window: 3-week −0.004, 4-week −0.015, 5-week
   −0.029, 6-week −0.023, 7-week −0.013, 8-week −0.012, 9-week +0.006, **10-week +0.002**; the two-week end-point slope is
   −0.004. The rule written into the script: the trend window is the current regime, never shorter than the regime's lowest
   point plus its rebound — the regime began when the series left the 570–590 level in week 38, so the window is ten weeks
   and contains the week-39 trough, which is why the long window reads +0.2 %/week while the four- to seven-week windows
   read −1 to −3 %/week.
   - `SHRINK_TREND = 0.5`: the no-change null has beaten eight of seventeen directional calls.
   - `G0_SD = 0.13`: the sd of the weekly log step over weeks 31–47 is 0.114; the OLS slope averages ten weeks.
   - `PHI = 0.70`, **`G_LONGRUN = 0.0`** (was −0.01 for one run). What takes the attractor back to zero: (a) the three-decline
     run (508 → 472 → 458 → 442) that earned it ended with +2.7 % (454), inside one noise sd; (b) Nord-Kivu rebounded 169 →
     227 (Beni 71 → 105, Mutwanga 14 → 28; WHO DON 630: +40 % in the 7 days to 17 Nov) with the published model's Nord-Kivu
     P(R > 1) at 46 % and Oicha's 51 %; (c) the response weakened inside the forecast window — contact follow-up 85.1 % →
     75.7 % (Nord-Kivu 71.6 %), the Djugu fighting that moved WHO out of Mongbwalu and halted tracing north of Bunia, the
     Isiro CTE stoppage on top of Butembo's, Bafwasende suspended, a first case in Rutshuru territory with no isolation
     capacity, Mambasa's closed centres; (d) WHO (21 Nov): "sustained, high-level transmission continues overall"; Africa CDC:
     "not yet declining". What keeps it from going positive: the published Rt is still 0.90–1.03 (30 %) with growth −0.008 to
     +0.002/day, Ituri P(R > 1) 33 % and Mandima 22 %; Ituri 227 → 199, Haut-Uélé 35 → 27, Tshopo 10 → 1, Nord-Ubangi 0;
     positivity fell to 5.7–7.8 % on three days of 625–753 samples; WHO AFRO's 21-day comparison is −6.7 %; the DG's "halted
     in most of the early epicentres"; and the model's one-week forecast (508) has been biased high for six evaluations
     running. With the attractor at 0 and PHI 0.7, the central path is flat: the lean of the long run is now entirely the
     shrunk +0.001 prior.
   - `G_INNOV_SD = 0.10`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic median path is g = +0.001, +0.001, +0.000, +0.000 → cumulative factors 1.001, 1.001, 1.002, 1.002 → 451,
   451, 451, 451 expected cases on a full week; the simulated medians (447, 447, 446, 446) sit ~1 % below it because the
   observed Monday (69) is a slightly below-profile day (step 3) and the negative-binomial and shock mixtures are right-skewed
   around the mean.
3. **Observation noise and the observed Monday.** Reported weekly counts are negative-binomial around the path mean with
   `NB_SIZE_CASES = 80` (CV ≈ 0.11 at 450/week; daily counts ranged 39–109 this week and 52–83 last week, but the weekly
   aggregate's log steps stay at ±0.03–0.07) and a **reporting-shock mixture**: with probability `P_SHOCK = 0.20` (was 0.18) a
   week's reported count is multiplied by `exp(N(0, SHOCK_SD = 0.22))` — the 22 Jul WHO batch, the 22 Aug incomplete day, the
   26 Sep Mandima dump, the unpublished 3 Oct and 2 Nov days, the 40 / 97 pair of 17–18 Oct, the −1 seam of 12 Oct, the −10
   Beni revision of 21 Oct, the 88 / 96 pair of 24–25 Oct, the +3 silent Yakoma entry of 28 Oct, the 30–31 Oct death
   harmonisation / reversion, the 41 of 7 Nov, the Nord-Kivu 7 of 13 Nov, the Lubunga +2 / −2 of 15–16 Nov and this week's
   109 / 43 / 39 sequence with its batch release are the precedents, and the +1/+2 windows carry the named one-off events of
   §2.5 (the Djugu fighting and the Mongbwalu relocation, the Isiro and Butembo stoppages, Bafwasende, Lwemba, Tshopo's
   transport, Haut-Uélé's labs, Mambasa's centres on the suppressing side; the 89 pending Nord-Kivu results, post-mortem
   sweeps, Kibirizi, the ledgers and the lost contacts on the other). The raise from 0.18 to 0.20 is for the Djugu
   disruption, which is larger than any single event in last week's list and sits squarely inside +1. The shock is
   symmetric: the suppressing and raising events are of similar size and neither is certain. **The +1 week is partly
   observed**: Monday 23 Nov printed 69 cases / 35 deaths (N-0193), so on every path `new_+1 = 69 + NB(λ_+1 × 0.843, 80 ×
   0.843)` where 0.843 is the Tue–Sun share of a week from the day-of-week profile of weeks 42–47 (`dow_profile`, Monday share
   0.157); deaths likewise with the death profile (Monday 0.153, remaining 0.847). This is why the +1 median (447) sits
   slightly below the level: 69 is a just-under-profile Monday (the level implies 71), and the six remaining days are
   simulated at the level. The +1 band (×0.75–1.34) is as narrow as last week's because one seventh of the week is data.
4. **Deaths.** (a) Organic: reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`,
   negative-binomial with `NB_SIZE_DEATHS = 50`, where `dcr` is logit-normal around `DCR_MEAN = 0.512` (the last four weeks'
   deaths divided by the same lagged mix: 0.493, 0.493, 0.534, **0.531**) with `DCR_SD_LOGIT = 0.15` and no drift
   (`DCR_DRIFT_PER_WEEK = 0`). `DCR_LAG_WEIGHT = 0.35` because roughly a third of a week's confirmed deaths are deaths in care
   of cases confirmed earlier (community deaths, 64 % of the total this week, are confirmed and counted as cases on the
   same day). No drift: the ratio (0.53) equals last week's; Nord-Kivu (CFR 55.8 %) at 50 % of new cases with 139 deaths on
   227 cases pulls it up, Ituri's 90 on 199 and the community share pull it down. The four-week mean (0.512) sits two points
   below the last two weeks, which is why the organic +1 death median is **228** (35 observed on the Monday plus the
   simulated remainder) against a level of 239 — the ratio is held at its four-week mean rather than its latest value, as in
   every previous run.
   (b) **Revision mixture** (`DEATH_REVISION_P_CUM = (0.04, 0.07, 0.10, 0.12)`, `DEATH_REVISION_SIZE = 314`,
   `DEATH_REVISION_SIZE_SD_LOG = 0.30`): on each path a reconciliation step enters the INSP cumulative death series in at
   most one horizon week, with cumulative probability 0.04 by the end of +1, 0.07 by +2, 0.10 by +3, 0.12 by +4 (a hazard
   0.04, 0.03, 0.03, 0.02), landing in that week's reported new deaths; its size is 314 × exp(N(0, 0.30)), i.e. a central 90 %
   range of ~190–510 that covers the Mandima-type (+110) and Nord-Kivu-type (+200) provincial gaps as well as the Ituri 314.
   Cases are untouched. What changed since last run's 0.05 → 0.14: the +1 hazard of 0.05 did not realise; twenty-three
   reports (1–23 Nov) are on the old series with the 493 untouched; WHO's DON 630 and AFRO SitRep 27 print the reverted
   series. What keeps it above zero: the footnote says the exercise is live, two provincial ledgers of comparable size are
   open, and Reuters' grave counts (Bunia > 1,000 excess deaths against 707 official) add public pressure to reconcile without
   saying when. The script prints the realised share: the revision landed on 0.120 of paths (0.039 / 0.070 / 0.099 / 0.120 by
   +1…+4).
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution, i.e. the bounds of
the central q % interval; `median` is the 0.5 quantile. Counts are rounded to integers after quantile extraction and the
ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 | 334 | 398 | **447** | 501 | 598 |
| cases | new | +2 | 274 | 368 | **447** | 544 | 722 |
| cases | new | +3 | 235 | 344 | **446** | 580 | 840 |
| cases | new | +4 | 203 | 323 | **446** | 616 | 976 |
| cases | cumulative | +1 | 12,220 | 12,284 | **12,333** | 12,387 | 12,484 |
| cases | cumulative | +2 | 12,529 | 12,669 | **12,784** | 12,920 | 13,159 |
| cases | cumulative | +3 | 12,794 | 13,032 | **13,238** | 13,489 | 13,950 |
| cases | cumulative | +4 | 13,020 | 13,373 | **13,692** | 14,099 | 14,870 |
| deaths | new | +1 | 169 | 203 | **230** | 263 | 348 |
| deaths | new | +2 | 142 | 189 | **230** | 282 | 405 |
| deaths | new | +3 | 122 | 178 | **230** | 300 | 467 |
| deaths | new | +4 | 105 | 167 | **229** | 317 | 516 |
| deaths | cumulative | +1 | 6,001 | 6,035 | **6,062** | 6,095 | 6,180 |
| deaths | cumulative | +2 | 6,171 | 6,240 | **6,299** | 6,374 | 6,579 |
| deaths | cumulative | +3 | 6,322 | 6,437 | **6,543** | 6,680 | 6,951 |
| deaths | cumulative | +4 | 6,451 | 6,626 | **6,789** | 6,993 | 7,380 |

(The CSV carries all nineteen quantile columns; the five shown are the ones a reader checks first. The organic death
quantiles, printed by the script, are 169 / 228 / 309 at +1 and 105 / 226 / 484 at +4 for q05 / q50 / q95.)

**Why this path.** Ten weeks of oscillation between 383 and 508 around a mean of ~463, the last four steps −7 %, −3 %, −4 %
and +3 %, all within one noise sd; a complete but lumpy data week; positivity 6–17 % on ~606 samples/day; a published Rt of
0.90–1.03 with Nord-Kivu now the province most likely growing; the agencies' "halted in most early epicentres" against
"sustained, high-level transmission … overall"; Nord-Kivu's rebound (Beni 105, Mutwanga 28, a new zone in Rutshuru) against
Ituri's ease (Mandima 50, Mangala 18, Mambasa 17; Bunia 59 and Nizi 18 up); the response visibly weaker (contacts 75.7 %,
Djugu, two CTE stoppages, Bafwasende) — which this run treats as a plateau whose engine keeps rotating (Bunia–Mangala–Oicha
–Watsa last week; Beni–Mutwanga–Bunia–Pawa this week) and whose downward lean of last week is no longer earned. The
four-week increment median is **1,806** cases (90 % 1,134–2,984) against the flat-at-450 null of 1,800 (with the observed
Monday) and the previous run's 1,786.

**Interval width across horizons.** The 90 % band on new cases is ×0.75–1.34 of the median at +1 and ×0.46–2.19 at +4:
the growth-rate random walk compounds (the sd of the cumulative log-growth grows roughly as √k × 0.10 on top of the g₀
uncertainty of 0.13), while the observation-noise share of the width is roughly constant; the +1 band is narrow because one
day of the week is observed. For cumulative counts the *relative* width narrows with the anchor in the denominator
(12,220–12,484 at +1 is ±1.1 %; 13,020–14,870 at +4 is ±6.8 %) even as the absolute width grows, because the anchor is
observed. **Deaths are wider and right-heavy, but less so than last week**: the organic band is ×0.74–1.36 at +1 (smaller NB
size, ratio uncertainty), and the revision mixture puts a second, broad mode ~190–510 above it carrying 4 % of the mass at +1
(the hi80 → hi90 step 303 → 348 in the CSV is where the mixture's upper mode begins; last week 315 → 423 at 5 %) and 12 % by +4
(where, spread over four landing weeks, it widens the band rather than splitting it: 105–516 for +4 new deaths, 6,451–7,380
cumulative). The case bands are near-symmetric in log space; no skew is imposed beyond the mixtures' own.

**Reported death-to-case relationship.** On the organic path the implied cumulative CFR drifts from 49.1 % to 49.3 % at +4
(weekly ratio 0.512 against the cumulative 49.1 %); with the revision mass the +4 cumulative medians give 6,789 / 13,692 =
**49.6 %**, i.e. the median path carries about a fifth of a 314-sized step's 1.4-point CFR effect. The ratio path is held
flat inside the observed range 0.49–0.53 of the last four weeks.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases**: 475 → 383 → 487 → 463 → 486 → 508 → 472 → 458 → 442 → 454; log steps −0.22, +0.24, −0.05, +0.05, +0.04,
  −0.07, −0.03, −0.04, +0.03; ten-week OLS slope **+0.002/week** (nine-week +0.006, eight-week −0.012, seven-week −0.013,
  six-week −0.023, five-week −0.029, four-week −0.015, three-week −0.004); the published model's Rt at 20 Nov is 0.90–1.03
  (30 % CrI; 90 % 0.70–1.30), growth −0.008 to +0.002/day (30 %), Ituri P(R > 1) 33 %, Nord-Kivu 46 %, Haut-Uélé 47 %; WHO AFRO:
  −6.7 % over the last 21 days against the previous 21; WHO DG: "400 to 500 new cases every week"; Africa CDC: "a sustained
  plateau and not yet declining". The doubling time on the ten-week slope is ~330 weeks, the halving time on the five-week
  slope ~24 weeks — neither is a trend; the three-week decline that last week's lean rested on reversed by one noise step.
  Positivity 6–17 % on ~606 samples/day, alerts ~3,600/day, validated suspects ~430/day. **Current regime: plateau** —
  volatile, 383–640 for seventeen weeks; the last four steps are each within a noise sd and net to −11 % over four weeks
  (inside one sd of a four-step random walk, 0.23). Nord-Kivu's engine has moved back to Beni + Mutwanga + Oicha (+ Katwa),
  Ituri's to Bunia + Mandima + Nizi + Rwampara; Haut-Uélé's focus is Pawa / Wamba with Watsa easing; Tshopo is nearly silent.
- **New deaths**: 222 → 192 → 224 → 233 → 221 → 285 → 239 → 228 → 239 → 239; log steps −0.15, +0.15, +0.04, −0.05, +0.25, −0.18,
  −0.05, +0.05, 0.00; ten-week OLS slope +0.016/week (the week-43 spike reverted and the series settled at ~0.5 of cases);
  the death series lags cases by roughly a week and is noisier (daily 22–48 this week); the ratio 0.53 for the second week.
  **Current regime: plateau** — with a pending reconciliation step in the *reported* series now at 4–12 % (§4.1 step 4b)
  that, if it lands, is read by the classifier as a reacceleration of reported deaths in that week and as an excursion
  thereafter.

`TP_CURRENT_REGIME = "plateau"` for both metrics.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 simulated paths of the *new* reported series (never the cumulative) and
assigns the path at each horizon to exactly one regime by the **net log change at the end of +k relative to now**,
`r_k = log(new_+k / level_now)` with `level_now` = 450.4 (cases) / 239.0 (deaths):

| regime | rule (plateau regime) | reading |
|---|---|---|
| `reacceleration` | `r_k > +TP_PLATEAU_BAND` (= +0.15, i.e. > 523 cases / > 278 deaths) | net upward: the week ends materially above today's level |
| `peak_decline` | `r_k < −0.15` (< 388 cases / < 206 deaths) | net downward: the plateau breaks into a decline |
| `plateau` | `|r_k| ≤ 0.15` **and** an intermediate week left ±`TP_EXCURSION_BAND` (= ±0.30, i.e. < 334 or > 608 cases; < 177 or > 323 deaths) | up-then-down / down-then-up: a substantial excursion that nets to zero |
| `continued_trend` | `|r_k| ≤ 0.15` with no such excursion | the plateau simply persists |

`any_substantial_change = reacceleration + plateau + peak_decline`; `continued_trend = 1 − any_substantial_change`.
Components are rounded to two decimals first and the aggregates are formed from the rounded components, so the identities
hold exactly in the CSV. `TP_PLATEAU_BAND = 0.15` is tied, as in every previous run, to the reported series' own one-step
noise (sd of the weekly log step 0.114); `TP_EXCURSION_BAND = 0.30` is two noise sds. At +1 there is no intermediate week, so
`plateau` is 0 by construction and every inside-band path is `continued_trend`. Probabilities are point-in-time (the
classification is re-done at each horizon), so they need not be monotone in k.

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.62 | 0.38 | 0.00 | 0.20 | 0.18 |
| cases | +2 | 0.38 | 0.62 | 0.02 | 0.31 | 0.29 |
| cases | +3 | 0.25 | 0.75 | 0.05 | 0.36 | 0.34 |
| cases | +4 | 0.18 | 0.82 | 0.07 | 0.38 | 0.37 |
| deaths | +1 | 0.55 | 0.45 | 0.00 | 0.27 | 0.18 |
| deaths | +2 | 0.33 | 0.67 | 0.05 | 0.35 | 0.27 |
| deaths | +3 | 0.20 | 0.80 | 0.10 | 0.38 | 0.32 |
| deaths | +4 | 0.11 | 0.89 | 0.13 | 0.41 | 0.35 |

**Reading.** At +1 the median case path (447) sits just under the level (450.4; r = −0.008), inside the ±15 % band (388–523),
which holds 0.62 of the paths; the tails are near-symmetric, **0.20 down against 0.18 up**: the attractor is 0, so the
0.02 surplus on the downward side is the observed Monday's doing (69 is two below the profile's 71) plus the right skew of
the mixtures in count space, which puts slightly more paths below 388 than above 523 when the median is a touch under the
level. From +2 the observed day no longer binds and the split stays within 0.02 of even at every horizon (0.31 / 0.29, 0.36 /
0.34, 0.38 / 0.37); by +4 the compounding random walk has carried 0.75 of the paths out of the band in one direction or the
other, `plateau` (excursion-and-return) reaches 0.07, and `continued_trend` falls to 0.18 — the arithmetic statement that a
ten-week-old plateau in a series with 11 % weekly noise is not expected to still look like one four weeks on. One more week
of this series is read as even between breaking down (Ituri easing, the "halted" epicentres, low positivity, the Djugu and
Isiro disruptions suppressing detection) and breaking up (Nord-Kivu's rebound, Kibirizi, contacts at 75.7 %, the pending
Nord-Kivu results, the lost contacts surfacing, the ledgers entering), and from +2 as even.
**Deaths** at +1: 0.55 / 0.27 / 0.18 — the organic distribution alone (median 228 against a level of 239, r = −0.047; 35
observed on the Monday) gives 0.27 `peak_decline` (the four-week ratio 0.512 sits two points under the last two weeks'
0.53, so the organic median is 11 under the level and more paths exit below 206) and ~0.14 `reacceleration`; the revision
mixture moves 0.04 of the paths at +1 into `reacceleration` (a +314 step takes a 228 week to ~540, r = +0.82), net 0.18 / 0.27
/ 0.55. At +2…+4 the paths on which the revision has landed and passed are classified `plateau` (an excursion beyond ±0.30
that nets back inside the band) — the death `plateau` component (0.05–0.13) exceeds the case one (0.02–0.07) for this
reason — while the paths on which it lands in that week join `reacceleration` (0.27 → 0.35 against the cases' 0.29 → 0.37);
`continued_trend` for deaths is 0.11 at +4. The regimes are defined on the reported series, so this is the correct reading of
a reporting artefact the series may still be carrying; the organic death dynamics are the same plateau as the cases, with
the ratio-mean effect leaning the organic path slightly down.

**Against last run**: `any_substantial_change` for cases moves 0.37/0.62/0.74/0.82 → **0.38/0.62/0.75/0.82** (unchanged
within rounding; the tails now balanced instead of leaning down from +2); for deaths 0.44/0.66/0.80/0.87 →
**0.45/0.67/0.80/0.89**, the +1 downward tail up 0.21 → 0.27 for the ratio-mean effect and the revision share down 0.05 → 0.04.

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every Numbers path, a weekly importation hazard per neighbour and integrates it:

- **Base rate** `base = (SPILL_PRIOR_EVENTS + SPILL_OBS_EVENTS) / (SPILL_PRIOR_CASES + SPILL_OBS_CASES)` = (2 + 1.9) /
  (3,470 + 9,590) = **2.99 × 10⁻⁴ export events per DRC confirmed case** (was 3.10 × 10⁻⁴) — a Gamma-Poisson posterior mean.
  Prior: the Kivu 2018–20 outbreak produced two export events to Uganda in 3,470 cases. Likelihood: this outbreak has produced
  **1.9 weighted events** (unchanged: the Kenyan index 1.0, the Nigerian case 0.5, the Mutwanga patient who died in Uganda 0.4;
  nothing new on any of them this week) over the ~9,590 confirmed cases since Uganda's last import (16 Jul; cumulative ~2,300
  then → 11,886 now). No new export event occurred 16–25 Nov: ECDC (16, 19 Nov), US CDC (19, 23 Nov) and WHO DON 630 (20 Nov)
  list the same countries; the DG kept the PHEIC on 18 Nov naming no new country; Kenya's countdown runs to 23 Dec and
  Nigeria's from 27 Oct; South Sudan's Yei alert has no published result and its Aweil alert was negative; Uganda's 19 Nov
  package reported no suspect. Uganda's own May–July episode (15 imported + 5 locally acquired confirmed cases, outbreak over
  27 Aug) is *not* counted in the likelihood because it was concurrent with the DRC declaration; it is what defines Uganda's
  destination share and onward-transmission probability.
- **Current weekly hazard** `H_i,now = base × level_cases × SPILL_DEST_SHARE_i × SPILL_PROXIMITY_i`, so Uganda's is
  2.99e-4 × 450.4 × 0.55 × 1.4 = **0.104/week** (a 34 % four-week cumulative probability on a flat DRC path before the
  realised exposures; last run 0.099/week). On each path the hazard scales with the simulated national weekly cases (`new_c /
  level_cases`); the provincial mix is held at its current value (the descriptive border shares from `BORDER_PROVINCES` are
  Uganda 0.65, Rwanda 0.16, South Sudan 0.10, Tanzania 0.03, Zambia 0.02, Burundi 0.02, Angola 0.02, CAR 0.01, RoC 0.001).
- **Border-belt proximity multiplier** (`SPILL_PROXIMITY`; 1.0 unless named). The hazard is proportional to *national*
  weekly cases, so a change in *where* the cases are relative to a border is invisible to it; this factor carries what changed
  inside the national count. The script computes the border belt's share of national incidence from `BORDER_BELT_WEEKLY`:
  Uganda's belt (Mutwanga, Aru, Mahagi, Ariwara, Tchomia) rose from **3.4 % of national incidence in week 46 to 6.4 % in week
  47** (Mutwanga 14 → 28, Aru 1 → 1; Mahagi, Ariwara, Tchomia 0 — Ariwara's +1 falls on 23 Nov, outside the week); South
  Sudan's (Aru, Dungu, Watsa) fell 2.3 % → **0.9 %** (Watsa 9 → 3, Aru 1); CAR's (Wapinda, Dakwa, Yakoma, Bosobolo) fell 0.2 %
  → 0. The multipliers are **Uganda 1.4 (was 1.3), South Sudan 1.1 (was 1.2), CAR 1.2 (was 1.3)**. Uganda returns to the 1.4
  of the 11-11 run (belt 7.9 % then): Mutwanga doubled, Beni printed 105, Bulongo now has a Uganda-built CTE (a sign of where
  Uganda expects pressure), Ariwara printed its first case since October, and the two Kasindi escapees of 30 Oct remain
  unaccounted for; against it Uganda's 19 Nov package (quarantine of returnees, day-scholar ban, prosecution of illegal
  crossers) and the closed official crossings. South Sudan eases with Watsa but stays above 1 for Haut-Uélé's four escapees
  and the Isiro stoppage; CAR eases with a zero week in Nord-Ubangi but stays above 1 for the unserved Wapinda cluster
  (local claim 7 confirmed / > 400 suspects, no CTE) and the ministry's PoE call.
- **Destination shares** (`SPILL_DEST_SHARE`, sum to 1 over the nine neighbours plus "other"):

| destination | share (was) | rests on |
|---|---|---|
| Uganda | 0.55 (0.55) | the only neighbour with realised precedent (2019 ×2; 2026 ×15 imports) and the staging country of both October exports; Mutwanga 28 in the week (Kasindi 60 confirmed since 14 Sep), Beni 105, Bulongo's new CTE, Ariwara +1, Kibirizi in Rutshuru territory (which fronts Bunagana); shaded by the 19 Nov measures in 34 districts and the closed crossings, and by the fact that both October exports were *confirmed* outside the neighbour set |
| other | 0.10 (0.10) | Kenya-type and Nigeria-type air exports and medevacs; both chains closed |
| South Sudan | 0.09 (0.09) | Watsa 3, Pawa 12, Wamba 10, Isiro's "second wave" and CTE stoppage, four Haut-Uélé escapees, Aru 1, Ariwara +1; WHO AFRO (20 Nov): readiness 72.5 %, "can detect but cannot yet contain"; the Yei alert without a published result |
| Central African Republic | 0.08 (0.09) | Nord-Ubangi 0 in the week (Wapinda 6 / Yakoma 4 flat; Sud-Ubangi 50 days clean); Wapinda's local claim of 7 confirmed and > 400 suspects with no CTE; CAR's ministry: PoE vigilance (23 Nov), threat "de plus en plus croissante" (11 Nov) |
| Rwanda | 0.07 (0.06) | Kibirizi / Kanyabayonga is the first zone of Rutshuru territory, the Goma corridor's northern end, with no isolation capacity and contested (M23-area) access; Lubero 2, Kayna and Alimbongo 0, Goma 0; screening at land PoE and Kigali airport, 21-day quarantine for arrivals from DRC |
| Republic of the Congo | 0.04 (0.04) | Ubangi river corridor from Nord-Ubangi (0 this week) and Sud-Ubangi (50 days); preventive health-worker vaccination from 16 Nov |
| Burundi | 0.03 (0.03) | Sud-Kivu silent since 29 May; the Bujumbura body's exposure retired (no result, no alert in two more weeks) |
| Tanzania | 0.02 (0.02) | Priority 2; nothing after 22 Oct |
| Zambia | 0.01 (0.01) | Priority 2; nothing since July |
| Angola | 0.01 (0.01) | Priority 2; nothing since August |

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
  - **Kasindi escapees of 30 Oct**: a fourth week without any report of recapture or crossing; the incubation window for the
    escape date has closed and only an onward chain could still surface: import 0.01 → **0.005** (0.50, 0.85, 1.00, 1.00);
    local 0.01 → **0.005** (0.35, 0.70, 0.95, 1.00).
  - **Budaka absconder**: **retired** (0.005 → 0): three weeks without follow-up, incubation window closed.
  - **Bujumbura death of 5 Nov** (Burundi): **retired** (0.005 → 0): no test result or Burundian alert in two further weeks.
  - **Haut-Uélé's four escapees of 22 Nov** (South Sudan, new): Pawa, Wamba and a Watsa community-CTE suspect, 150–250 km
    from the Aba / Faradje crossings: **0.004**, back-loaded (0.30, 0.70, 0.95, 1.00).

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.105 / 0.200 / 0.284 / 0.358 | 0.014 / 0.049 / 0.081 / 0.109 |
| South Sudan | 0.015 / 0.030 / 0.044 / 0.058 | 0.002 / 0.008 / 0.014 / 0.020 |
| Central African Republic | 0.013 / 0.026 / 0.039 / 0.053 | 0.002 / 0.008 / 0.014 / 0.020 |
| Rwanda | 0.009 / 0.019 / 0.029 / 0.039 | 0.001 / 0.003 / 0.006 / 0.008 |
| Republic of the Congo | 0.005 / 0.011 / 0.017 / 0.022 | 0.001 / 0.003 / 0.005 / 0.007 |
| Burundi | 0.004 / 0.008 / 0.012 / 0.017 | 0.001 / 0.002 / 0.004 / 0.006 |
| Tanzania | 0.003 / 0.005 / 0.008 / 0.011 | 0.000 / 0.001 / 0.002 / 0.003 |
| Zambia | 0.001 / 0.003 / 0.004 / 0.006 | 0.000 / 0.001 / 0.001 / 0.002 |
| Angola | 0.001 / 0.003 / 0.004 / 0.006 | 0.000 / 0.001 / 0.001 / 0.002 |
| **ANY_NEIGHBOUR** | **0.150 / 0.279 / 0.388 / 0.478** | **0.021 / 0.074 / 0.124 / 0.168** |

**How the DRC trajectory enters each neighbour's number.** Every hazard is proportional to the simulated national weekly
cases on that path, so the flat central path leaves the four-week cumulative hazard at its current-level value, the
observed just-under-profile Monday lowers the +1 hazard by the same 1 % it lowers the +1 case median, and the
`reacceleration` tail (0.18–0.37 of paths) is where most of the importation mass sits; the `peak_decline` tail lowers it.
Uganda is driven by Nord-Kivu + Ituri (Beni 105, Oicha 29, Mabalako 7; Mutwanga / Kasindi at the crossing, 6.4 % of national
incidence this week after 3.4 %; Aru 1, Ariwara +1 on the Monday, Mahagi and Tchomia 0), Rwanda by southern Nord-Kivu
(Kibirizi 1, Lubero 2, Kayna and Alimbongo silent) and Sud-Kivu (silent), South Sudan by Haut-Uélé (Pawa 12, Wamba 10, Watsa
3, Isiro 2) and northern Ituri (Aru 1), CAR and RoC by Nord-Ubangi's two zones (0 in the week), Bas-Uélé and Sud-Ubangi
(silent). Uganda's numbers decompose as: base hazard 0.104/week (0.10 at +1 → 0.34 at +4 on the central path with the
observed Monday) ⊕ 30 Oct escapees import 0.0025 → 0.005 ⊕ their local 0.002 → 0.005.

**What moved versus last run.** Uganda's `imported_case` is flat (0.111 → **0.105** at +1; 0.358 → **0.358** at +4): the
higher proximity multiplier (belt 3.4 % → 6.4 %) and the slightly higher level add ~5 % to the base hazard, the lower base rate
(more cases, no new event), the flat rather than declining path and the faded / retired exposures take it back off.
`ANY_NEIGHBOUR` imported_case at +4 is 0.478 (last run 0.487); South Sudan 0.061 → **0.058** (multiplier 1.2 → 1.1, the new
escapee exposure adding 0.004); CAR 0.066 → **0.053** (share 0.09 → 0.08, multiplier 1.3 → 1.2); Rwanda 0.034 → **0.039** (share
0.06 → 0.07 for Kibirizi); Burundi 0.022 → 0.017 (exposure retired); every other neighbour is within ±0.002 of last run.
**Drivers not assessed**: whether the two Kasindi escapees or Haut-Uélé's four have been found (no report by the cutoff); the
Bujumbura body's test result; the Yei alert's result; whether Kibirizi's case has links across the Bunagana / Rutshuru
axis; whether the displacement into Bunia reaches Lake Albert's crossings (Tchomia 0, Kasenyi); Uganda-side alert or contact
counts (none published); IOM flow monitoring for the three borders in November; any CAR, Rwandan, Congolese, Zambian or
Angolan November surveillance count (none found); whether Bulongo's and Lubiriha's structures changed the Kasindi flow.

---

## 7. Underreporting (present-state nowcast)

### 7.1 Method

`reporting_rate_draws` combines named signals on the logit scale by precision weighting — each signal is (median reporting
rate it implies, logit-scale sd) — then widens the posterior sd by `UR_EXTRA_SD = 0.35` in quadrature because every signal
is surveillance-derived and shares the same blind spots (no serosurvey exists for this outbreak). The result is ONE
logit-normal distribution per metric of *ever reported ÷ true*; `underreporting_rate = 1 − rr` and
`underreporting_factor = 1 / rr` are read off the same draws, so their quantiles are the flipped quantiles of `rr`
(`lo90` of `underreporting_rate` = 1 − `hi90` of `reporting_rate`, and so on).

**Cases** (`UR_SIGNALS_CASES`):

| signal | implied rr (median) | logit sd | rests on |
|---|---|---|---|
| epiforecasts confirmed / modelled infections | 0.54 (was 0.57 as `p_drc_national`) | 0.50 | 24 Nov build (data cut 20 Nov): cumulative infections 30 % 21,937–26,285, 60 % 19,882–29,179, 90 % 16,952–34,992 against 11,762 confirmed, i.e. confirmed / infections 0.45–0.54 (30 %), 0.34–0.69 (90 %); the `p_drc_national` line (0.512–0.624 in the 17 Nov build) was not on the retrieved summary page, so the signal is read from the ratio plus the ~5 % of eventual reports still pending at the cut |
| epiforecasts onset-triangle ascertainment | 0.40 (unchanged) | 0.50 | "median modelled onset ascertainment" 30 % 0.361–0.432, 60 % 0.325–0.478, 90 % 0.266–0.557 (24 Nov build) |
| MoH "confirmed = one third of all cases" | 0.35 | 0.60 | AP, 13 Oct; no newer statement |
| chain visibility | 0.33 (was 0.34) | 0.60 | Africa CDC six-month report (20 Nov): only 11 % of confirmed cases with onset in weeks 19–45 (1,146 of 10,659) came from contact lists against a 95 % target; follow-up 85.1 % → 75.7 % at the anchor (Nord-Kivu 71.6 %, Haut-Uélé 72.3 %); WHO DON 630: 81 % over 14 days; tracing halted north of Bunia from 21 Nov; 64 % of the week's stated deaths swab-positive community deaths (26 of 71 post-mortem swabs positive in Nord-Kivu on 17 Nov alone); Kibirizi's first case a community death without a prior alert |
| alert cascade | 0.44 (was 0.45) | 0.50 | INSP SE41: 61.2 % of validated alerts tested × ~0.75 share of true cases that raise an alert; week 47: Bafwasende suspended, the Isiro stoppage from 21 Nov, Butembo / Katwa / Musienene unsettled, Lwemba suspended, Mambasa's 7 of 17 centres closed, Haut-Uélé with 3 of 13 labs and six PoE/PoC not reporting, the Djugu belt's tracing halted, Wapinda's > 400 suspects claimed locally with no CTE, Watsa's suspects refusing transfer, four escapees, 2 clandestine corpses; counter-signals: samples 310–753/day (4,239 in the week), 3,580 alerts / 433 validated on 22 Nov, positivity 5.7–7.8 % on three days (testing reaching further down the alert list), 15/15 Ituri labs working |
| CFR coherence | 0.60 (unchanged) | 0.50 | observed confirmed CFR 49.1 %, delay-corrected 47.8 % (44.6–51.1), structural 30 % 0.49–0.55 (90 % 0.40–0.63), vs the HCW cohort 28 % (Uganda-run units 15–18 %) and historical BDBV 30–50 %; given death reporting ~0.75, a true CFR of 35–45 % implies rr_c ≈ 0.6–0.7 |

**Deaths** (`UR_SIGNALS_DEATHS`):

| signal | implied rr | logit sd | rests on |
|---|---|---|---|
| epiforecasts `death_ascertainment` | 0.89 (unchanged) | 0.45 | 30 % 0.877–0.914, 60 % 0.848–0.931, 90 % 0.786–0.952 (24 Nov build, data cut 20 Nov, fitted on the un-harmonised series) |
| community-death capture | 0.60 (was 0.62) | 0.50 | WHO DON 630: 452 of 720 deaths since 28 Oct (63 %) in the community; 152 of the week's 239 stated deaths (64 %) swab-positive community deaths; Nord-Kivu 22 EDS deferred on 22 Nov, a swab-positive body seized at Musienene, body bags refused at Kalunguta / Musienene, 3 bodies unsecured; Ituri 93 EDS alerts / 71 done / 12 deferred and two clandestine corpses intercepted; Tshopo's sample transport disrupted; Mandima's ledger 445 deaths vs INSP 335; INSP SE45: line-list deaths "saisie récente incomplète"; an unswabbed or un-alerted community death is never counted (DRC reports zero probable deaths) |
| **excess-grave satellite analysis (new)** | 0.55 | 0.60 | Reuters (23 Nov): Bunia > 580 excess deaths by late June (7× the official toll then), ~950 by September (2×), > 1,000 by early November against 707 official (> 50 % above); Mongbwalu's main cemetery 25 % above the official toll by August; WHO: "evidence that a proportion of cases and deaths were never detected". Excess all-cause deaths include indirect and non-Ebola deaths and Bunia is the worst-hit town, so the implied confirmed-death capture (~0.5–0.7 in Bunia) is read as 0.55 nationally with a wide sd |
| CFR coherence | 0.68 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ≈ 0.45 and true CFR 35–45 % |

Signals that could **not** be assessed: any serosurvey; health-service utilisation after June; the share of suspected cases
never tested after the SE41 window; deaths still pending among recent cases (handled by the lag mix in Numbers, not here);
the composition of the Nord-Kivu provincial surplus and of Mandima's 110-death gap (probable deaths counted locally,
confirmed deaths awaiting national entry, or double counts) and of the 493 unallocated Ituri CTE deaths; how much of Bunia's
excess mortality is indirect; the fate of the ~180 dispersed Kelekele patients and the > 1,000 lost contacts; Durba's
test status beyond the 12 tabulated; Wapinda's > 400 claimed suspects.

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.297 | 0.387 | **0.455** | 0.523 | 0.620 |
| cases | underreporting_rate | 0.380 | 0.477 | **0.545** | 0.613 | 0.703 |
| cases | underreporting_factor | 1.61 | 1.91 | **2.20** | 2.59 | 3.37 |
| deaths | reporting_rate | 0.572 | 0.671 | **0.732** | 0.787 | 0.849 |
| deaths | underreporting_rate | 0.151 | 0.213 | **0.268** | 0.329 | 0.428 |
| deaths | underreporting_factor | 1.18 | 1.27 | **1.37** | 1.49 | 1.75 |

Posterior logit mean/sd: cases −0.186 / 0.411; deaths +1.007 / 0.438 (computed from the signal tables above by
`reporting_rate_draws`).

**Reading and reconciliation.** The case rate moves 0.464 → **0.455**: the model's confirmed-pipeline ascertainment is read
one notch lower from its cumulative-infection ratio and the chain-visibility and alert-cascade signals pull down for the 11 %
contact-list share, the 75.7 % follow-up and the Djugu / Isiro / Bafwasende disruptions. Death reporting moves 0.773 →
**0.732**: the new grave-count signal (0.55, wide) and the community-death channel (0.60) pull against the model's 0.89.
Implied true burden at the anchor: 11,886 / 0.455 ≈ **26,100 infections** (inside the model's 30 % CrI 21,937–26,285 at the
20 Nov cut) and 5,832 / 0.732 ≈ **7,970 deaths**, an **implied true CFR of 30.5 %** — at the low end of the historical BDBV
range (30 % in 2007, 50 % in 2012) and consistent with the health-worker cohort's 28 %. If the harmonisation or a provincial
reconciliation is real, further confirmed deaths exist and are pending; they belong to late reporting (§8, §9.3), and on
their arrival the *reported* death count rises without the true count changing — i.e. the death reporting rate as nowcast
here (ever reported ÷ true) already counts them as eventually reported; the Bunia graves that no one swabbed are the part
that never arrives.

---

## 8. Late reporting (recent-week backfill, cohort = week 47 by onset / by date of death)

### 8.1 Method

`simulate_late` draws, for each of 40,000 scenarios, a delay distribution and simulates a cohort of 400 *eventually
reported* events whose occurrence dates are uniform over the seven days of the week; it then computes the share reported
by the week's end and by 7, 14, 21, 28 days after it. `unreported_this_week` = 1 − share reported by day 0;
`late_report_fraction_+k` = share arriving during week +k; `still_unreported_+k` = share not yet reported at the end of week
+k. On every scenario `unreported_this_week = Σ late_+k + still_+4` and `still_+k = unreported_this_week − Σ_{j≤k} late_+j`
hold exactly; the CSV quantiles are taken across scenarios, so the identities hold only approximately for the medians (the
script prints the gap: +0.010 for cases, +0.011 for deaths). Never-reported cases are excluded by construction — they belong
to §7.

Delay for **cases** (onset → confirmed report), all named parameters:

- Fast component: Gamma with mean `LR_CASE_DELAY_MEAN = 7.0` days (unchanged; scenario-varied by `exp(N(0, 0.15))`) and shape
  `LR_CASE_DELAY_SHAPE = 2.2`. Rests on the published model's estimate of the **share of eventual reports within 7 days of
  onset, 30 % 0.542–0.557, 90 % 0.516–0.583 (build 24 Nov, data cut 20 Nov; unchanged for the third week)** and WHO AFRO
  SitRep 27's DHIS2 extract (onset-to-report median 5 days, 90th percentile 14 days); the mixture below reproduces a 7-day
  share of ~0.53.
- Backlog component: with scenario probability `LR_CASE_BACKLOG_P = 0.14` (was 0.13; varied ×`exp(N(0, 0.5))`) the delay is
  instead Gamma(2, mean `LR_CASE_BACKLOG_MEAN = 21` days): retrospective investigation of community clusters and data
  harmonisation — the Djugu fighting stops investigation and sampling north of Bunia for part of the +1 week (confirmations of
  week-47 onsets in Nizi / Mongbwalu / Iga-Barrière deferred, not lost), the Nord-Kivu lab's 89 results "non ventilés" on 23
  Nov, the Isiro stoppage from 21 Nov, the Butembo / Katwa / Musienene stoppage, Bafwasende and Lwemba suspended, Kibirizi's
  first case in a zone with no isolation unit, Watsa's suspects refusing transfer, four escapees, the Nord-Kivu provincial
  ledger ~70 cases above the national table. Late confirmations enter the INSP series as *new* cases on the entry date, so
  they never revise the truncated week — the right-truncation is invisible on the report-date basis and must be read on the
  onset basis, which is what this block does.

Delay for **deaths** (death → confirmed-death report): fast Gamma mean `LR_DEATH_DELAY_MEAN = 3.3` (×`exp(N(0, 0.20))`),
shape 1.6; backlog p = **0.14** (was 0.13), mean 21 days. In-care deaths of confirmed cases (36 % of deaths this week) are
reported the next day; community deaths are confirmed by post-mortem swab in 1–4 days, with the EDS tables' deferred
burials (Nord-Kivu 22 deferred on 22 Nov, Ituri 12, bodies seized and unsecured, Tshopo's transport withdrawn) as the
visible queue. The backlog share rises because the queue is longer than last week, Mandima's ledger runs 110 above INSP, and
the 493 CTE deaths are still "en cours de ventilation"; those are deaths of earlier cohorts, but the channel that produced
them is open to the week-47 cohort too. The Reuters grave analysis says part of the gap is never recovered — that part is
§7's, not this block's. Deaths remain **faster** than cases (7-day share 0.85): a death is an event with a swab, an onset is
a date recalled at investigation.

Signals not assessed: INSP's onset-basis curve carries no cumulative *n*, so the level of the onset triangle cannot be
measured from the primary source; the 14/21/28-day shares are not published by the model (only the 7-day share), so the tail
shape is this run's; how long the Djugu disruption and the Isiro / Butembo stoppages last inside the window (a settlement in
+1 shifts confirmations back into +1); whether the 89 pending Nord-Kivu results are week-47 onsets.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.685 | 0.740 | **0.775** | 0.807 | 0.848 |
| cases | late_report_fraction | +1 | 0.402 | 0.448 | **0.475** | 0.500 | 0.532 |
| cases | late_report_fraction | +2 | 0.115 | 0.153 | **0.180** | 0.208 | 0.245 |
| cases | late_report_fraction | +3 | 0.025 | 0.042 | **0.057** | 0.075 | 0.103 |
| cases | late_report_fraction | +4 | 0.008 | 0.015 | **0.023** | 0.032 | 0.050 |
| cases | still_unreported_fraction | +1 | 0.182 | 0.245 | **0.295** | 0.348 | 0.430 |
| cases | still_unreported_fraction | +2 | 0.055 | 0.085 | **0.113** | 0.145 | 0.208 |
| cases | still_unreported_fraction | +3 | 0.022 | 0.037 | **0.052** | 0.075 | 0.115 |
| cases | still_unreported_fraction | +4 | 0.010 | 0.020 | **0.030** | 0.042 | 0.070 |
| deaths | unreported_this_week | 0 | 0.400 | 0.470 | **0.520** | 0.573 | 0.647 |
| deaths | late_report_fraction | +1 | 0.295 | 0.345 | **0.378** | 0.410 | 0.453 |
| deaths | late_report_fraction | +2 | 0.025 | 0.043 | **0.060** | 0.080 | 0.115 |
| deaths | late_report_fraction | +3 | 0.010 | 0.018 | **0.027** | 0.040 | 0.062 |
| deaths | late_report_fraction | +4 | 0.005 | 0.010 | **0.017** | 0.025 | 0.043 |
| deaths | still_unreported_fraction | +1 | 0.062 | 0.100 | **0.135** | 0.177 | 0.267 |
| deaths | still_unreported_fraction | +2 | 0.030 | 0.052 | **0.073** | 0.103 | 0.167 |
| deaths | still_unreported_fraction | +3 | 0.017 | 0.030 | **0.045** | 0.065 | 0.108 |
| deaths | still_unreported_fraction | +4 | 0.010 | 0.017 | **0.027** | 0.040 | 0.068 |

**Reading.** Just over three-quarters of the week-47 onset cohort's eventual confirmed reports had not been made by Sunday
22 Nov — because with a mean onset-to-confirmation delay of ~7 days an onset on the Thursday of the week has roughly a
one-in-four chance of being confirmed by Sunday and an onset on the Sunday almost none. Just under half the cohort arrives
during the +1 week, another 18 % in +2; 3.0 % arrives after four weeks (the backlog component, up from 2.7 %). Deaths are far
less truncated (52 % unreported at week end, 13.5 % after one more week; the larger death backlog raises
`unreported_this_week` 0.518 → 0.520 and the +4 tail 2.5 % → 2.7 %). The right-truncation magnitude is large in fraction terms
but modest in *count* terms for the report-date series the Numbers block forecasts, because the report-date series is by
construction complete (see §9.4).

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points
Same 40,000 paths. The regime probabilities in §5 are the shares of paths whose *new* reported cases (deaths) at the end of
+k fall in each regime zone; the median is never classified alone. Check: at +1 the median case path (447) has
r = log(447 / 450.4) = −0.008, inside the ±0.15 band, and `continued_trend` (0.62) is indeed the largest component; the
near-even 0.20 / 0.18 tail split is the zero attractor with a just-under-profile Monday (one seventh of the week is known to
be slightly low); at +4 the median (446) has r = −0.010, still inside the band, but `continued_trend` is only 0.18 because the
band holds the median and little else once the random walk has compounded — the two tails (0.38 / 0.37) are the
distribution's spread, not a directional call. For deaths the mixture median at +1 (230) has r = −0.038, inside the band,
while the organic median (228) has r = −0.047; the `peak_decline` component (0.27) is the organic lower tail enlarged by the
ratio held at its four-week mean (0.512) two points under the latest weeks, the `reacceleration` component (0.18) the organic
upper tail (~0.14) plus the 0.04 revision mass, and the `plateau` component at +2…+4 (0.05–0.13) is the revision's excursion
netting back — all are what the Numbers distribution says about the reported series, which is what the regimes are defined on.

### 9.2 Numbers ↔ Underreporting
The Numbers block forecasts *reported* counts under **stable ascertainment** over the four weeks for cases: no trend is
imposed on the reporting rate and none is in the data (sample volume ~606/day with positivity 6–17 % and no trend, alert
volume ~3,600/day, contact follow-up 76–85 % in the week; the detection-raising and detection-suppressing events of §2.5 are
of the size of the shock mixture, now 0.20, not of a trend, and the two that could become trends — the Djugu disruption and
the Nord-Kivu pending results — point in opposite directions). For deaths, ascertainment is stable on the organic path, and
the one *change in reporting over the window* that is known — a pending reconciliation step — is carried explicitly by the
revision mixture rather than by a trend. The organic death-to-case ratio in Numbers (0.512) is the *reported* ratio,
consistent with the ascertainment pair: true CFR × rr_d / rr_c = 0.305 × 0.732 / 0.455 = 0.491 — the reported cumulative
ratio (49.1 %) is reproduced from the underreporting pair (the two blocks were built to agree on this identity); the weekly
path ratio sits two points above it because the four-week window includes two 0.53 weeks. The lower death reporting rate this
week (0.773 → 0.732, the grave-count signal) raises the implied true CFR 29.4 % → 30.5 % without touching the reported
ratio. If a reconciliation lands, the reported cumulative CFR steps to ~50–51 % with no change in the true CFR: it is a change
in death *capture* (late allocation of confirmed in-care deaths or of swabbed community deaths held in a provincial ledger),
exactly the community-death / CTE channel in §7 and §8, not in lethality.

### 9.3 Late reporting ↔ Underreporting
The two partition the cohort's missing reports: §7 covers reports that never arrive (54.5 % of true cases, 26.8 % of true
deaths at the median), §8 the delay among the 45.5 % / 73.2 % that do. Implied share of the week-47 cohort's **true** cases
reported by +k, `reporting_rate × (1 − still_unreported_+k)` at the medians (printed by the script): **0.32 / 0.40 / 0.43 /
0.44** (cases); **0.63 / 0.68 / 0.70 / 0.71** (deaths). Plausible: by a month after the week the reported count of that week's
onsets is essentially its permanent value, a little under half of the true onsets; the deaths of that week are ~seven in ten
counted within a week. The 493 "en cours de ventilation" deaths, the +314 if real, and whichever part of the Nord-Kivu and
Mandima surpluses is confirmed deaths awaiting national entry are the same partition applied to earlier cohorts: confirmed
deaths that exist in CTE or provincial registers, i.e. inside the "ever reported" 73 %, whose national entry is delayed —
late reporting, not underreporting; Bunia's unswabbed graves are the complement.

### 9.4 Late reporting ↔ Numbers
The Numbers block is on the report-date basis, on which INSP's cumulative is complete every day (silent subtractions of
12 and 21 Oct, a silent +3 on 28 Oct, a +314 that lived for one report, a never-published 2 Nov and a +2 / −2 Lubunga pair
are all inside the shock and revision mixtures). Backfill of week-47 onsets shows up in Numbers as *new* reports in the +1
and +2 weeks: at the medians, 0.475 × (eventual week-47 onset reports) arrives in +1, i.e. roughly half of the 447 forecast
for +1 is late confirmation of week-47 onsets — which is why the +1 week's reported count is largely determined by onsets
that have already happened, and why the observed Monday (69) carries information about the whole week. The 43 / 39 of 19–20
Nov and the 109 of 17 Nov are read in this light: the week's confirmations were not interrupted, the low days came with the
week's largest sample counts and lowest positivity (a transmission signal, or testing reaching further down the alert list),
the high day with a post-mortem sweep (a detection signal), and the week still summed to 454 — the level blend (0.7 / 0.3),
the zero attractor and the symmetric shock carry that; the backlog assumption (14 % of cases and deaths confirmed > 2 weeks
after the event) is the same one that motivates the reporting-shock mixture in Numbers (`P_SHOCK = 0.20`), and the
death-backlog channel is the same one that produced the +314 and the Lubunga pair. The Djugu disruption inside +1 is
carried in both blocks the same way: as deferred, not lost, confirmations (backlog p up) and as a symmetric shock on the
+1 count (P_SHOCK up).

### 9.5 Spillover ↔ the rest
Same anchor (22 Nov), same paths, same hotspot read: Ituri 48 % / Nord-Kivu 44 % / Haut-Uélé 7 % of the last two weeks'
incidence, all inside the plateau with the engine rotated back to Beni–Mutwanga–Bunia–Pawa and the border belt up to 54 %
of the week; Mutwanga / Kasindi at the crossing (6.4 % of national incidence after 3.4 %, two escapees unaccounted for,
Kasindi 60 cumulative, Bulongo's new CTE) is what the raised proximity multiplier carries into Uganda's hazard; Watsa's
ease and Haut-Uélé's four escapees net to a slightly lower South Sudan; Nord-Ubangi's zero week lowers CAR; Kibirizi's
first case is the nearest focus to the Rwanda corridor and raises its share; Kayna, Alimbongo and Goma silent. The flat
central path leaves every neighbour's four-week hazard at its current-level value; the observed just-under-profile Monday
lowers every +1 hazard by 1 %; the `reacceleration` tail of §5 is where the importation mass concentrates. Uganda's
local_transmission (0.11 at +4) sits below its imported_case (0.36) by the factor ONWARD_P × lag structure plus the realised
exposures, and ANY local (0.17) < ANY imported (0.48). The death-revision mixture does not enter Spillover (hazards scale with
cases).

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** 16 rows; header exact; all 19 quantile columns non-decreasing within every row; non-negative integers;
  cumulative ≥ anchor at every quantile and non-decreasing across horizons; `+1` cumulative = anchor + `+1` new at every
  quantile (11,886 + 334 = 12,220 … 11,886 + 598 = 12,484; 5,832 + 169 = 6,001 … 5,832 + 348 = 6,180).
- **Turning points** 40 rows; `continued_trend + any_substantial_change = 1` and
  `any_substantial_change = plateau + peak_decline + reacceleration` exactly at every metric × horizon; regimes derived from
  the Numbers paths; non-monotone across horizons where the paths say so.
- **Spillover** 80 rows; non-decreasing in k; `local ≤ imported` everywhere; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at every
  event × horizon on the rounded values (e.g. imported +4: max 0.358 ≤ 0.478 ≤ 0.570).
- **Underreporting** 6 rows; each quantity's quantiles ordered; `underreporting_rate` = 1 − flipped `reporting_rate` and
  `underreporting_factor` = 1 / flipped `reporting_rate` within rounding; `reporting_rate` ∈ (0, 1].
- **Late reporting** 18 rows; fractions ∈ [0, 1]; `still_unreported` non-increasing in k and ≤ `unreported_this_week` at
  every quantile; identities exact on every scenario, median gaps +0.010 / +0.011.
- Shared frame: `forecast_date` 2026-11-25, `anchor_date` 2026-11-22, `days_from_anchor` 7/14/21/28, horizon dates
  identical across the four horizon-bearing CSVs; `current_week_ending` 2026-11-22; `country` = `DRC`,
  `source_countries` = `DRC`. `python3 scripts/validate_forecasts.py` (the repository's validator for the runs to
  2026-09-22) still passes for those nine runs. Re-running the script reproduces the five committed CSVs byte for byte
  (md5 checked after the final comment edits).

---

## 11. Limitations

1. **The death series carries a reconciliation risk of uncertain size and status**, now at 4 → 12 % with a size range of
   ~190–510: if INSP re-applies the 314 in +1 the realised new deaths (~540) sit above this run's hi90; if a Mandima-type
   +110 lands it sits near the hi80; if nothing lands the death medians are ~2 high at +1 and the upper bounds too wide.
2. **The organic death median (228) sits 11 under the last two weeks' 239** because the ratio is held at its four-week mean
   (0.512) by the method's rule; two more 0.53 weeks would put it at 0.53 and the +1 death median at ~239. The 50 % band
   (203–263) covers both readings.
3. **The zero attractor** rests on the end of a three-week decline and on a response that weakened inside the window; if
   Nord-Kivu's rebound and Kibirizi compound, the central path is ~5 % low by +2 and ~10 % by +4; if Ituri's ease spreads to
   Beni, it is high by the same amounts — both inside the 50 % band at +2 and at its edge by +4.
4. **The +1 window carries the Djugu disruption** (tracing and sampling halted in a belt that reports ~37 cases a week, the
   WHO team out of Mongbwalu) and two CTE stoppages, whose net sign on *reported* counts is not known; `P_SHOCK = 0.20` is
   symmetric by design, and the batch publication of N-0191…193 shows the data pipeline itself can lag.
5. **The observed Monday (69) is a single day** read against a six-week profile; the NB noise on the remaining six days and
   the symmetric shock are the hedge.
6. **Nord-Kivu is at 50 % of the week with contacts at 71.6 %**, a new zone in Rutshuru territory, 89 pending lab results and
   Beni's patients three-quarters nosocomial (MSF): the province where a step change upward would not be an artefact.
7. **No serosurvey.** Every underreporting signal is surveillance-derived and shares blind spots; `UR_EXTRA_SD` is the
   acknowledgement, not a measurement. The grave-count signal is the first non-surveillance evidence and is used with a wide
   sd because excess mortality is not Ebola mortality; the published model's `p_drc_national` was not retrievable this week
   and is replaced by its cumulative-infection ratio.
8. **The onset triangle's level is not measurable** from INSP; the late-reporting shape beyond 7 days is this run's.
9. **Spillover rests on a base rate** from one prior outbreak and 1.9 weighted export events whose weights have not moved
   for lack of new evidence; the proximity multipliers are judgmental (Uganda's returns to 1.4 on a belt share of 6.4 %);
   Uganda has published no alert or contact counts, so its clean sheet is attested by its ministries, ECDC, US CDC and WHO
   rather than evidenced; the Yei alert and the escapees are unknowns. Kenya and Nigeria are outside the neighbour set and
   both chains are closed.
10. **Structural**: the late-reporting block and the underreporting block are linked only through the reconciliation in
    §9.3; the "recoverable" cohort is defined as eventually-reported, so `still_unreported_+4` is a pure delay tail (3.0 %).

---

## 12. Summary

Anchor Sunday 22 Nov 2026: **11,886 confirmed cases / 5,832 confirmed deaths** (INSP N-0192, uploaded 24 Nov, verified from
the PDF; 16–21 Nov reproduced by INRB-UMIE, 17 Nov by WHO DON 630, 20 Nov by US CDC). Week 47 printed 454 / 239, the tenth
week of a volatile plateau (383–508) and the end of its three-week decline, in a complete but lumpy data week (every SitRep
published, every delta reconciling, a 109-case Tuesday followed by two sub-7 %-positivity days, Monday 23 Nov observed at
+69 / +35 and entering the +1 week as data). Nord-Kivu rebounded (Beni 105, Mutwanga 28) while Ituri, Haut-Uélé and Tshopo
eased; a 69th zone, Kibirizi in Rutshuru territory, was added on 22 Nov; contact follow-up fell to 75.7 %; fighting north of
Bunia moved WHO out of Mongbwalu and halted tracing there, the Isiro CTE joined Butembo's on strike, and Reuters' grave
counts put Bunia's excess deaths above 1,000 against 707 official; the +314 Ituri death harmonisation was not re-applied in
twenty-three reports, so its re-entry risk is cut to 4–12 %. The published model's Rt (0.90–1.03 on data to 20 Nov,
Nord-Kivu now the province most likely growing) and the agencies' "halted in most early epicentres" against "sustained,
high-level transmission overall" leave the central path flat with no lean (long-run attractor back to 0): +1 median 447 new
cases (90 % 334–598), four-week cumulative median 13,692 (13,020–14,870); deaths 230 at +1 (organic 228 plus a 4 % chance of
a reconciliation step; 90 % 169–348) and 6,789 cumulative at +4 (6,451–7,380). The turning-point block, read off the same
40,000 paths, gives the case plateau 0.62 at +1 with a near-even 0.20 / 0.18 tail split, and by +4 a three-way split (0.18
persists, 0.38 breaks down, 0.37 breaks up); for deaths 0.55 / 0.27 / 0.18 at +1. Spillover raises Uganda's proximity
multiplier on a border-belt share that doubled to 6.4 %, lowers South Sudan's and CAR's, moves a point of share to Rwanda
for Kibirizi, retires the Budaka and Bujumbura exposures and adds Haut-Uélé's escapees: ANY_NEIGHBOUR imported case 0.15 →
0.48 across the four weeks, Uganda 0.11 → 0.36, South Sudan 0.06 and CAR 0.05 at +4, every other neighbour ≤ 0.04; no
neighbour reported a confirmed case this week. Case reporting is nowcast at 0.46 and death reporting at 0.73 (implied true
CFR 30.5 %), and 78 % of week 47's eventually-reported cases (52 % of deaths) were still unreported at the anchor, almost all
arriving within two weeks. The five deliverables share one anchor, one path set and one ascertainment pair, and every
identity between them is checked in code.
