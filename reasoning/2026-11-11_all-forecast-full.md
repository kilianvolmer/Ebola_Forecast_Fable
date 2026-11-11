# BDBV 2026 DRC outbreak — full forecast, run 2026-11-11

**`forecast_date` 2026-11-11 (Wednesday, ISO week 46) · `anchor_date` 2026-11-08 (Sunday, end of epi week 45) ·
`current_week_ending` 2026-11-08 · horizons +1…+4 = 2026-11-15, 11-22, 11-29, 12-06 (`days_from_anchor` 7, 14, 21, 28) ·
`country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central African
Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Sixteenth weekly run of this series (previous runs are indexed in `forecasts/all/METHODS.md`). All five CSVs are produced
by **`reasoning/code/forecast_2026-11-11.py`** (numpy only, fixed seed 20261111, 40,000 Monte-Carlo paths);
`python3 reasoning/code/forecast_2026-11-11.py --check` rebuilds them byte for byte and runs the structural self-checks.
Every number in the CSVs is traceable to a `DATA` row or a named parameter in the `P = dict(...)` block of that script; this
document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-11-11_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-11-11_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-11-11_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-11-11_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-11-11_full.csv` | 18 |

---

## 0. Headline

**Eighth week of the plateau, second small decline, and the week the response was attacked.** Weekly-new confirmed cases:
475 (wk38) → 383 → 487 → 463 → 486 → 508 → 472 → **458** (wk45); confirmed deaths 222 → 192 → 224 → 233 → 221 → 285 → 239 →
**228**. The anchor Sunday is an observed SitRep: **10,990 confirmed cases / 5,354 confirmed deaths at 8 Nov** (INSP N-0178,
uploaded 10 Nov 07:53 UTC; reproduced by ECDC's 10 Nov update). Week 45 is the difference of two observed Sundays, but one
of its days was never published (N-0172, 2 Nov: implied 74 / 38 by subtraction from N-0173) and one is an artefact-looking
trough (Sat 7 Nov: **41** cases, positivity 9.7 %, Nord-Kivu 12, contact follow-up 69.8 %) that followed the ADF attack on
Cantine / Kelekele (Mabalako–Beni) on the night of 5–6 Nov, after which "response activities scheduled for 6 November were
suspended" (WHO), ~180 patients and every monitored contact of the Kelekele observation centre dispersed, three Mabalako
health centres were burned and an arson attempt hit MSF's Beni CTE with 36 patients inside. The other days were 62–76. Beni
printed **103** (its weekly record), Mandima **79** (58 the week before), Mutwanga **35** (22), Mambasa 30 (22); Bunia fell 63 →
35, Katwa 17 → 7, Butembo 12 → 7, Oicha 19 → 13; Aru and Tchomia 0 again; Haut-Uélé 24, Tshopo 6 (not silent), Nord-Ubangi
3 (Wapinda 2, Yakoma 1). Ituri 223 and Nord-Kivu 202 — the Minister told the Council of Ministers on 6 Nov that Nord-Kivu is
now "le principal foyer de nouvelles notifications" and Ituri "ne conduit plus la dynamique". Deaths 228 (ratio 0.49 for a
second week; 63 % of the stated deaths swab-positive community deaths).

**The +314 Ituri death harmonisation was not re-applied.** Nine further SitReps (N-0171, N-0173…N-0179) stayed on the
reverted series — Ituri deaths 3,492 → 3,628 in step with the stated daily deaths, national CFR 48.7–48.8 % every day, the
493 "à ventiler" CTE deaths still unallocated in every Tableau 2 — INSP's own weekly SE43 product (uploaded 10 Nov) repeats
the reverted 10,467 / 5,103, and ECDC's 9–10 Nov updates dropped the harmonisation note. The re-application risk is cut
(`DEATH_REVISION_P_CUM` 0.20/0.32/0.40/0.45 → **0.07/0.13/0.18/0.21**) and the death distribution is correspondingly less
right-heavy than last week's. Monday 9 Nov (N-0179, uploaded 10 Nov 21:50 UTC: **+52 / +33**) is an observed day inside the
+1 window and is carried as such (`OBSERVED_IN_WINDOW`).

**The previous run (2026-11-04) scored inside its 50 % band on every Numbers row**: +1 median 483 new cases (50 % 424–551)
against 458 realised (ratio 0.95), deaths 257 (50 % 216–332) against 228 (ratio 0.89); cumulative 11,015 against 10,990 and
5,383 against 5,354; both turning-point calls realised (`continued_trend`, given 0.56 for cases and 0.40 for deaths); the
revision step did not land (given 0.20); no neighbour reported a confirmed case (ANY_NEIGHBOUR imported 0.20 at +1). §3
scores it and §4.1 states what changes: the trend window grows with the plateau (`TREND_WEEKS` 7 → 8, slope +0.019 →
+0.011/week), the Monday observation enters the +1 week, the reporting-shock probability rises 0.15 → **0.18** for the Butembo
/ Katwa / Musienene "grève sèche illimitée" announced for 12 Nov and the suspended Beni / Mabalako activities on one side and
the dispersed Kelekele patients and contacts, Oicha's six fugitives and the Nord-Kivu provincial ledger (2,826 / 1,738 on
10 Nov against INSP's 2,720 / 1,488) on the other, the death-revision mixture is cut by two-thirds, Spillover raises Uganda's
proximity multiplier on a belt share that rose 4.9 % → 7.9 % (Mutwanga 35), retires the 12 Oct Kasindi escapee, fades the
30 Oct escapees and the Nigeria chain, adds a Budaka absconder, and lowers South Sudan after Morobo's samples resolved as
yellow fever.

**Central path**: +1 median **443** new cases (90 % 329–598; Monday's 52 is observed, the remaining six days simulated),
then 462, 464, 463; deaths **228** at +1 (organic median 224, the mixture adding the 7 % revision mass; 90 % 165–505),
four-week cumulative median **12,841** cases (12,153–14,066) and **6,351** deaths (5,984–6,961). Turning points (plateau
regime, ±15 % band): continued plateau 0.59 at +1 falling to 0.17 at +4, `peak_decline` 0.27 → 0.37, `reacceleration` 0.14 →
0.38 (the +1 asymmetry is the observed low Monday); for deaths 0.53 / 0.25 / 0.22 at +1. Spillover: `ANY_NEIGHBOUR` imported
case 0.18 → 0.54 across +1…+4, Uganda 0.13 → 0.42, CAR 0.02 → 0.08, South Sudan 0.05 at +4, every other neighbour ≤ 0.04.
Case reporting is nowcast at **0.47** (90 % 0.31–0.64), death reporting at **0.79** (0.64–0.89); 77 % of week 45's
eventually-reported cases (51 % of deaths) were still unreported at the anchor, almost all arriving within two weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (retrieved 2026-11-11 00:05–01:10 UTC, i.e. at or before the information cutoff).

### 1.1 Primary: INSP daily situation reports (national MoH / Institut National de Santé Publique)

| SitRep | reporting date | uploaded (UTC, WordPress media API `date_gmt`) | URL |
|---|---|---|---|
| N-0171 (previous anchor) | 2026-11-01 | 2026-11-03 09:41 | https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N_171_01-11-2026_1.pdf |
| N-0172 | 2026-11-02 | **never published** | — (absent from the media API pages 1–2, the posts API, the "EBOLA 17ème épidémie" page and eight guessed file names, all 404; N-0173 does not mention it) |
| N-0173 | 2026-11-03 | 2026-11-05 07:16 | https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_173_03-11-2026.pdf |
| N-0174 | 2026-11-04 | 2026-11-06 10:27 | https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_174_04-11-2026.pdf |
| N-0175 | 2026-11-05 | 2026-11-07 07:24 | https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_175_05-11-2026.pdf |
| N-0176 | 2026-11-06 | 2026-11-08 15:49 | https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N176_06-11-2026_vf.pdf |
| N-0177 | 2026-11-07 | 2026-11-09 05:17 | https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N177_07-11-2026_final_corrige.pdf ("final_corrigé", unresolved editor notes "(À l'équipe : …)") |
| **N-0178** | **2026-11-08** | **2026-11-10 07:53** | https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N178_08-11-2026_corrige.pdf |
| N-0179 | 2026-11-09 | 2026-11-10 21:50 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N179_09-11-2026_corrige.pdf (newest asset on insp.cd at the cutoff) |
| N-0180 | 2026-11-10 | **not uploaded** at the cutoff | — |
| INSP weekly table SE43 (CNC meeting 4 Nov; data as of SitRep 170, 31 Oct) | 2026-10-31 | 2026-11-10 08:48 | https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE43_2026.pdf |
| INSP weekly tables SE44 / SE45 | — | **not published** (404) | — |

The media API (`https://insp.cd/wp-json/wp/v2/media?per_page=40&orderby=date&order=desc&media_type=application`, queried
11 Nov 00:06 UTC) and the posts API list N-0179 as the newest item; posts exist for every published SitRep
(e.g. https://insp.cd/sitrep-n178-mve-bdbv-08-11-2026/) and none for 172 or 180. Publication lag this week was 1.5–2.5 days
after the reporting date. Each PDF was downloaded and text-extracted (`pdftotext -layout`); the headline box, Tableau 1
(province), Tableau 2 (province × health zone), the alerts, laboratory, contact, EDS, case-management and vaccination
sections were read directly, and every published daily delta reconciles with the SitRep's own stated 24-hour count
nationally, per province and per zone (§2.1); the only gap is the never-published 2 Nov.

Earlier days in the `DATA` block (30 Aug – 1 Nov, N-0108…N-0171) are carried from the previous runs' primary-sourced
tables. 3–9 Nov are reproduced identically by the INRB-UMIE `BDBV2026-Data` national series (build 10 Nov 23:05 UTC, "add sitRep 179"; N-0172 is missing from that repository too; 30 Oct deaths 5,058, i.e. un-harmonised) and by the epiforecasts `observations.toml` (which now skips the 30 Oct harmonised value); 3, 4, 7 and 8 Nov by ECDC's 5, 6, 9 and 10 Nov updates; 3 Nov by WHO DON 625; 1 and 7 Nov by WHO AFRO SitReps 24 and 25; 8 Nov by US CDC (10 Nov).

### 1.2 Cross-validation, modelling inputs and context

| source | published | data cut | URL |
|---|---|---|---|
| **ECDC epidemiological updates** of 5, 6, 9 and 10 Nov (10,668 / 5,198 at 3 Nov; 10,741 / 5,230 at 4 Nov; 10,920 / 5,323 at 7 Nov, a three-day bundle "+179 cases and 93 deaths across SitReps 175–177"; **10,990 / 5,354 at 8 Nov**, provincial table identical to N-0178; 5–6 Nov: "Following data harmonisation, the 31 October situation report added 314 deaths … not reflected in the subsequent reports" — dropped on 9–10 Nov for "data … under continuous review and harmonisation"; a British health worker evacuated to the UK 5 Nov; Kenya 9 / 2 with 52 contacts under monitoring; Nigeria 62 contacts; "likely larger than currently reported"; no update posted on 4, 7, 8 or 11 Nov) | 2026-11-05 · 11-06 · 11-09 · 11-10 | 11-03 · 11-04 · 11-07 · 11-08 | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-05 · …/2026-11-06 · …/2026-11-09 · …/2026-11-10 · https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda (updated 6 Nov) |
| **US CDC situation summary** (DRC 10,990 / 5,354 at 8 Nov, 0 probable; Uganda 20 + 1 probable, "no reported active cases"; Kenya 9 / 2; Nigeria 1; France 1; suspected DRC cases excluded "pending ongoing investigations and data standardization") · CDC CFA scenario assessment unchanged since 2 Nov (Scenario C "most likely"; detection 30–40 % as of 20 Aug; 67 % of deaths in the community) | 2026-11-10 · 11-02 | 11-08 · 10-31 | https://www.cdc.gov/ebola/situation-summary/index.html · https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html |
| **WHO DON 625** (data to 3 Nov: 10,668 / 5,198, CFR 48.7 %; 51 of 67 zones active; last 21 days 1,463 cases — Ituri 710, Nord-Kivu 640, Haut-Uélé 77, Tshopo 31, Nord-Ubangi 5; Nord-Kivu 232 in the last 7 days, provincial CFR 54.8 %; **335 of 512 deaths since 21 Oct in the community**; contacts seen 14-day average 86 % (Ituri 91 %, Nord-Kivu 82 %, Tshopo 71 %); Yakoma the newest zone; "No new country has reported cases"; risk DRC very high, land-border neighbours high; RRA v4 "currently being revised") — DON 626 not published | 2026-11-06 | 2026-11-03 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON625 |
| **WHO AFRO External SitReps 24 and 25** (No. 24: data to 1 Nov, 10,532 / 5,126, 21-day comparison +10 %; **No. 25: data to 7 Nov, 10,920 / 5,323; 7-day average 64.7/day on 7 Nov (67.0 on 1 Nov; mid-August peak 94); Ituri 29/day, Nord-Kivu 31/day "now above Ituri on several days"; 21-day comparison 18 Oct – 7 Nov vs 27 Sep – 17 Oct: cases 1,472 vs 1,388 (+5.5 %), Ituri 696 vs 763, Nord-Kivu 671 vs 513 (+31 %), deaths 763 vs 660; zones: Beni 309 vs 177, Mutwanga 71 vs 12, Oicha 54 vs 26, Mambasa 64 vs 41, Katwa 45 vs 84, Bunia 160 vs 184, Rwampara 59 vs 82, Butembo 38 vs 55; deaths 1–7 Nov 220 vs 262, 66.8 % community; contacts 80.6 % in the week, 69.8 % on 7 Nov (Nord-Kivu 62.3 %); 25,369 alerts, 51 % isolated within 24 h**; neither mentions the harmonisation) | 2026-11-06 · 2026-11-10 (IRIS) | 11-01 · 11-07 | https://iris.who.int/handle/10665/388027 · https://iris.who.int/handle/10665/388073 |
| **epiforecasts *BVDOutbreakSize* real-time joint model, results build of 10 Nov** (release results-3494, data cut SitRep 176 / 6 Nov; `observations.toml` now **skips the 30 Oct harmonised death value** (GitHub issue #1191), so the fit is on the un-harmonised series; Rt 30 % 1.00–1.13, 60 % 0.93–1.21, 90 % 0.79–1.42; growth 0.000–0.009/day (30 %; 90 % −0.016 to +0.027); cumulative infections 30 % 20,483–24,238, 90 % 15,981–32,304; Ituri R 0.66–1.37, P(R > 1) 44 %; Nord-Kivu 0.80–1.59, 71 %; Beni 69 % (forecast 128, 66–232 for the week to 13 Nov), Mutwanga 78 %, Oicha 54 %, Mambasa 47 %, Mandima 25 % (57, 21–123), Bunia 23 % (46, 17–106); p_drc_national 30 % 0.525–0.637, 90 % 0.388–0.829; onset-triangle ascertainment 30 % 0.369–0.437 (onset fit flagged, R-hat 2.03); death_ascertainment 30 % 0.881–0.917; 7-day share 30 % 0.543–0.559, 90 % 0.519–0.586; delay-corrected CFR 47.7 % (44.4–51.2), structural 52.3 %; **one-week forecast 577 cases (416–786) and 259 deaths (202–329) for 7–13 Nov**; the 3 Nov build's 668 (497–922) for 31 Oct – 6 Nov **missed** (465 observed; that release's 90 % coverage 0, bias +0.95); pooled case bias +0.40, relative skill worse than a persistence baseline, 90 % coverage 0.87) · the 7 Nov build (data to 4 Nov): Rt 30 % 1.05–1.19, forecast 598 (434–809) for 5–11 Nov | 2026-11-10 02:33 · 2026-11-07 | 2026-11-06 · 11-04 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary.html (also `estimates/national.html`, `estimates/province.html`, `forecasts/national.html`, `evaluation/forecast/national.html`); https://github.com/epiforecasts/BVDOutbreakSize/releases |
| **INRB-UMIE BDBV2026-Data** (national series to 9 Nov: 10,668 / 5,198 (3 Nov) … 10,990 / 5,354 (8 Nov), **11,042 / 5,387 (9 Nov)**; SitRep 172 missing from the repo too; 30 Oct deaths 5,058 (un-harmonised); health-zone file at 9 Nov: Beni 831 / 537, Bunia 2,050 / 726, Mandima 582 / 303, Mutwanga 102 / 24, Oicha 108 / 44, Mabalako 127 / 41, Katwa 686 / 425, Butembo 351 / 205, Rwampara 1,221 / 446, Nizi 867 / 320, Mambasa 143 / 75, Kalunguta 112 / 50, Yakoma 4 / 0, Aru 25 / 7, Tchomia 86 / 27; zone deaths sum to 4,894 against 5,387 — the 493 unallocated) | build 2026-11-10 23:05 ("add sitRep 179") | 2026-11-09 | https://github.com/INRB-UMIE/BDBV2026-Data |
| UKHSA Outbreaks under monitoring, week 44 (10,532 / 5,126 at 1 Nov; +472 / +239; contact tracing 84.0 %) — week 45 not published (404) | 2026-11-05 | 2026-11-01 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-44-week-ending-1-november-2026 |
| Africa CDC: AFP / Reuters via Al Jazeera (3 Nov) 5,376 deaths "of which 5,372 in DRC" (the harmonised figure) · briefing of 5 Nov (Wessam Mankoula, via Xinhua): 10,699 cases, "more than 5,202" deaths, CFR 48.6 % — i.e. **back on the un-harmonised series by 5 Nov**; ten high-risk countries, no new country; 31-country survey "found critical gaps" · DG Kaseya in Kampala 6 Nov and on the Cantine attack 9 Nov · Africa CDC: "Let us focus on isolating the virus, not isolating countries" | 2026-11-03 · 11-06 · 11-07 · 11-09 | ~11-02 · ~11-03 | https://www.aljazeera.com/news/2026/11/3/ebola-outbreak-kills-more-than-5300-people-in-dr-congo · https://english.news.cn/africa/20261106/6d1e01c734cf438e9b67946591101083/c.html · https://english.news.cn/20261106/3c6cb90f80f14eaf82ce0bd0e5c4ff2f/c.html |
| Wires: Reuters 4 Nov (British health worker to be evacuated; "more than 10,000 … nearly 5,000 deaths by late October"); AP 5 Nov ("10,600 … more than 5,100"); UN News / IOM 10 Nov (10,400 / 5,103 as of 31 Oct, WHO); Contagion Live 9 Nov (CDC 10,741 / 5,230 at 4 Nov) — no Bloomberg or wire with new totals 6–11 Nov; no peer-reviewed or preprint estimate of Rt, CFR, ascertainment, delays or forecasts for this outbreak 1–11 Nov (medRxiv API scan of 743 of 914 records 28 Oct – 11 Nov; Eurosurveillance, MMWR, Lancet, NEJM, Nature) | 2026-11-04 · 11-05 · 11-10 · 11-09 | — | https://cp24.com/news/world/2026/11/04/british-healthcare-worker-with-ebola-to-be-evacuated-from-congo-to-uk-document-shows · https://www.ksat.com/health/2026/11/05/british-doctor-who-tested-positive-for-ebola-in-congo-is-evacuated-to-london-hospital/ · https://news.un.org/en/story/2026/11/1168781 · https://www.contagionlive.com/view/ebola-update-drc-outbreak-tops-10000-cases-as-kenya-nigeria-report-spread |
| **INSP weekly table SE43** (as of SitRep 170: 10,467 / 5,103; 21-day 11–31 Oct 1,489 cases, 70.9/day, +14 % vs the prior 21 days; Beni 261 (+56 %), Mandima 248 (+37 %), Bunia 195 (+23 %), Rwampara 72 (−15 %), Mambasa 60 (+200 %); EpiEstim Rt 5–25 Oct: Beni 1.16 [1.02; 1.31] (P(Rt > 1) 99 %), Mandima 1.08 [0.93; 1.25], Bunia 1.06 [0.89; 1.26], Rwampara 1.10, Mambasa 1.27, Mutwanga 1.76 [1.27; 2.34], Oicha 1.39, Mabalako 1.25, Aru 2.98, Kabondo 2.38; 7-day projections Beni 118 [108; 130], Mandima 95, Bunia 109, Rwampara 77, Aru 40, Mutwanga 26, Oicha 23; lab 7-day 3,114 tests / 500 positives (16.1 %); contacts SE44 83.2 %, 36,660 remaining; 412 of 449 confirmed deaths in the 21 days community deaths, < 5 y 25.8 %) | 2026-11-10 | 2026-10-31 | https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE43_2026.pdf |
| **Council of Ministers, 6 Nov (Minister Kamba)**: "58 of 178 zones currently affected", 25 zones ≥ 21 days without a case (15 ≥ 42 d); Sud-Ubangi > 42 d; Mandima "a dépassé son pic"; Ituri 70 % of cumulative but 37.1 % of new cases; Nord-Kivu "le principal foyer de nouvelles notifications"; "un recul de la transmission dans plusieurs foyers … doivent être consolidés"; > 2,881 recovered; follow-up 83.9 % | 2026-11-10 | 2026-11-03 | https://actualite.cd/2026/11/10/ebola-en-rdc-le-nord-kivu-devient-le-principal-foyer-de-nouvelles-notifications-lituri · https://www.aa.com.tr/fr/afrique/rdc-ebola-se-d%C3%A9place-vers-le-nord-kivu-plus-de-5-300-d%C3%A9c%C3%A8s-enregistr%C3%A9s-depuis-le-d%C3%A9but-de-l-%C3%A9pid%C3%A9mie/4119021 (AA sources 8 Nov figures of 10,920 / 5,323 to the "Task Force présidentielle" SitRep — the 7 Nov INSP values) |
| **ADF attack, Cantine / Kelekele (Mabalako–Beni), night 5–6 Nov**: ≥ 33 killed; Dr Christian Kakule Vulembera: "Vers minuit, l'hôpital s'est vidé de ses malades … y compris ceux qui étaient en isolement pour une suspicion d'infection au virus Ebola"; ~180 patients fled incl. one confirmed, suspects and high-risk contacts, all now "dispersés dans la communauté"; Cantine "près de 100 cas positifs" | 2026-11-06 · 11-07 · 11-07 · 11-09 | — | https://www.aljazeera.com/news/2026/11/6/armed-men-kill-at-least-33-in-village-in-ebola-hit-eastern-drc · https://www.radiookapi.net/2026/11/07/actualite/sante/la-fuite-de-malades-suspects-debola-apres-une-attaque-des-adf-inquiete-0 · https://www.mediacongo.net/article-actualite-169149_beni_la_fuite_de_malades_d_ebola_a_cantine_fait_craindre_une_nouvelle_flambee.html · https://www.yahoo.com/news/world/articles/fears-over-ebola-spread-drc-160317031.html |
| **WHO on the attacks** (Tedros, 7 Nov; Radio Okapi 10 Nov): three Mabalako health centres set on fire 5–6 Nov, "patients died"; Beni CTE attacked 6 Nov, police prevented arson; "response activities scheduled for 6 November were suspended"; contacts under monitoring fled; "Sans paix, nous ne pouvons pas arrêter Ebola" · Africa CDC (Kaseya, 9 Nov): condemns, calls for a "corridor de paix" · MSF Beni (Byautu) CTE arson attempt 6 Nov ~22:00, 36 patients inside, no casualties · grenade found at the Beni health-zone office (7–8 Nov) | 2026-11-10 · 11-09 · 11-09 · 11-09 | — | https://www.radiookapi.net/2026/11/10/actualite/sante/ebola-au-nord-kivu-loms-alerte-sur-les-consequences-des-attaques-contre · https://actualite.cd/2026/11/09/est-de-la-rdc-africa-cdc-condamne-lattaque-des-adf-cantine-et-alerte-sur-les-risques-de · https://actualite.cd/2026/11/09/beni-msf-condamne-une-tentative-dincendie-de-son-centre-ebola-ou-etaient-hospitalises-36 · https://actualite.cd/2026/11/09/ebola-en-rdc-une-grenade-decouverte-devant-le-bureau-de-la-zone-de-sante-de-beni |
| **Butembo / Katwa / Musienene strike notice**: CTE, transit-centre and PCI-WASH staff: "grève sèche à partir de jeudi 12 novembre 2026 pour une durée indéterminée" (letter of 9 Nov; demands: contracts, ministry pay scale, parity, protection) · Oicha CTE memorandum (4 Nov): "quatre mois qu'aucun agent n'a reçu sa prime"; conditions "inhumaines" · Katwa MCZ Dr Papy Mafuta: 725 / 440 cumulative, "auparavant … 15 nouveaux cas confirmés par jour", now 2–3, "la tendance commence à chuter" | 2026-11-10 · 11-10 · 11-06 · 11-10 | — | https://acp.cd/province/ebola-a-butembo-personnel-implique-dans-la-riposte-annonce-une-greve-des-jeudi/ · https://www.reporter.cd/butembo-les-prestataires-des-centres-ebola-annoncent-une-greve-seche-illimitee-des-le-12-novembre/ · https://www.radiookapi.net/2026/11/06/actualite/sante/nord-kivu-les-agents-du-centre-de-traitement-debola-doicha-denoncent-des · https://acp.cd/province/ebola-a-butembo-baisse-du-nombre-des-cas-confirmes-par-jour-en-zone-de-sante-de-katwa/ |
| **Nord-Kivu provincial coordination ledger** (above the national table): 2,576 / 1,531 at 30 Oct (ACP 4 Nov); 2,754 / 1,649 (CFR 60 %), 640 active, 54 "sortis sans avis médical", 19,262 contacts / 79 % followed, 32 new on 5 Nov (Beni 22, Kalunguta 5, Mabalako 2, Butembo 1, Mutwanga 1, Masereka 1), Beni 814 / Katwa 714 / Butembo 377 cumulative (bulletin of 5 Nov via Congoquotidien 10 Nov); **2,826 / 1,738**, 442 recovered, 152 health workers infected, 4 doctors dead (Dr Guy Mutombo, Congo-Press 10 Nov) — vs INSP 2,720 / 1,488 at 8 Nov | 2026-11-04 · 11-10 · 11-10 | 10-30 · 11-05 · ~11-09 | https://acp.cd/province/ebola-au-nord-kivu-la-jeunesse-de-beni-exige-une-riposte-permanente-et-transparente/ · https://www.congoquotidien.com/2026/11/10/ebola-nord-kivu-beni-22-cas/ · https://www.congo-press.com/provinces/nord-kivu-le-manque-depi-expose-les-soignants-a-ebola-quatre-medecins-decedes/ |
| Beni CTEs "ont atteint et dépassé leurs capacités … près de 80 patients" for ~60 beds, a third large CTE planned (Dr Katsavara, 4 Nov); 13 discharged 9 Nov, "les deux centres … continuent d'enregistrer de nouveaux cas"; "Les déplacements fréquents des habitants compliquent les efforts de surveillance" · Oicha: six confirmed cases fled during transfer to the CTE, one died in hiding; ambulance attacked at Ntwani; 11 discharged 6 Nov (ACP 6 Nov) · Mutwanga: 68 confirmed at 3 Nov, peak "à la 43e semaine", Mutwanga HGR CTE operational, Bulongo CTE (Ugandan support) "fonctionnel à la fin de cette semaine", Lubiriha transit centre (WHO) due 5 Nov, Kasindi checkpoint / transit centre planned (ACP 3 Nov) · Lubero: Kitsombiro and Kasingiri reopened 5 Nov after a month closed (Radio Okapi 10 Nov) · Mandima: Socico "> 520 cas confirmés, > 300 décès", patients "s'évadent des centres de traitement" (10 Nov) · Mambasa: 85 / 51 (MCZ, 2–3 Nov), 18 community-death alerts pending EDS · Lolwa 43 / 24, one motorcycle | 2026-11-03 · 11-10 · 11-06 · 11-03 · 11-10 · 11-10 · 11-03 · 11-10 | — | https://fr.allafrica.com/stories/202611030551.html · https://www.radiookapi.net/2026/11/10/actualite/sante/beni-13-patients-gueris-debola-quittent-le-centre-de-traitement · https://acp.cd/province/ebola-au-nord-kivu-onze-malades-gueris-sortent-du-centre-de-traitement-doicha/ · https://acp.cd/anglais/north-kivu-measures-taken-against-ebola-in-mutwanga-health-zone/ · https://www.radiookapi.net/2026/11/10/actualite/sante/lubero-deux-structures-sanitaires-rouvrent-apres-leur-fermeture-liee · https://www.congoquotidien.com/2026/11/10/riposte-ebola-mandima-ituri/ · https://acp.cd/anglais/ebola-in-mambasa-85-confirmed-cases-and-51-deaths-recorded-2/ · https://www.congoquotidien.com/2026/11/10/ebola-lolwa-seule-moto/ |
| Ituri access: Djugu / Fataki clashes since 8 Nov near Plaine Savo (76,000 IDPs), humanitarian movements restricted since late October (OCHA, 9 Nov); Iga-Barrière–Nizi crossing blocked and Bunia–Kasenyi road cut after the Kisege 1 bridge washed away (8 Nov); Bunia airport closed to 8 Feb 2027 ("health sources say new Ebola infections in Ituri have declined over recent weeks"); MONUSCO reinforcing Bamande, Djugu, Rwampara, Mongbwalu, Nia-Nia (6 Nov) · Tshopo: Red Cross volunteers threatened (chlorine-tablet rumour), Kisangani facilities notifying cases, 105 facilities prioritised for IPC (DPS, 10 Nov); Bafwasende still without a functioning response · Bas-Uélé provincial minister (2 Nov): 13 / 4, Yakoma–Monga–CAR movement flagged, refusals of post-mortem swabs | 2026-11-09 · 11-09 · 11-10 · 11-07 · 11-10 · 11-03 | — | https://www.radiookapi.net/2026/11/09/actualite/securite/le-coordonnateur-humanitaire-preoccupe-par-les-violences-djugu-et · http://www.radiookapi.net/2026/11/09/actualite/societe/la-degradation-des-routes-entrave-la-riposte-contre-ebola-en-ituri · https://www.radiookapi.net/2026/11/10/actualite/sante/la-fermeture-de-laeroport-de-bunia-prolongee-jusquau-8-fevrier-2027 · https://fr.allafrica.com/stories/202611070191.html · https://acp.cd/province/ebola-dans-la-tshopo-105-etablissements-de-soins-cibles-pour-proteger-le-personnel-soignant/ · https://acp.cd/province/ebola-dans-le-bas-uele-la-presse-est-une-force-contre-linfodemie-ministre-provincial-de-la-sante/ |
| Health-worker deaths: nurse Justin Kataliko (Beni, 5 Nov), Dr Safari Samuel (Lwemba, 29 Oct), Dr Marie-France Shogogo (Beni CTE, 28 Oct); a British doctor with a humanitarian organisation confirmed in DRC and evacuated to the Royal Free Hospital, London, 5 Nov ("the risk to the wider public remains low", UKHSA) · INRB: 1,526 complete BDBV genomes sequenced by 9 Nov · TUMAINI: "four vaccination rings are in place" (5 Nov), no enrolment number · Save the Children 15-bed child-contact "crèche" in Bunia · payroll context (actualite.cd investigation 31 Oct: ~20 % of registered staff fictitious; 83 NGOs, 25 justified spending) | 2026-11-07 · 11-05 · 11-10 · 11-05 · 11-10 · 10-31 | — | https://actualite.cd/2026/11/07/beni-un-autre-infirmier-emporte-par-ebola · https://www.itv.com/news/2026-11-05/british-doctor-infected-with-ebola-in-congo-being-treated-in-london-hospital · https://acp.cd/science-sante-environnement/ebola-en-rdc-linrb-realise-un-sequencage-de-1-526-genomes-du-virus-bundibugyo/ · https://fr.allafrica.com/stories/202611050597.html · https://acp.cd/province/ebola-a-bunia-une-creche-de-15-lits-pour-proteger-les-enfants-contacts/ · https://actualite.cd/2026/10/31/rdc-ebola-des-millions-promis-des-agents-impayes-et-des-listes-de-paie-gonflees-enquete |
| **Uganda**: no confirmed, probable or suspect case 4–11 Nov in WHO DON 625, ECDC (6, 10 Nov), US CDC (10 Nov), the Uganda Media Centre (no Ebola release 3–9 Nov), Daily Monitor, New Vision, Nile Post, KFM, ChimpReports; one alert: a Budaka (eastern Uganda) man who "recently returned from the Democratic Republic of Congo", isolated 31 Oct at Nasanga HC III, first sample negative, fled before the second sample (Deputy RDC Stephen Ogwang; MoH PRO Allan Ssempebwa) — no follow-up found; 60 contacts of the Kenyan case completed follow-up 25 Oct (ECDC 10 Nov); Africa CDC DG in Kampala 6 Nov (US$25 M Pandemic Fund; "transparency and cross-border collaboration"); IOM (10 Nov): Kasese 17 priority points of entry, 13 informal; ECDC (10 Nov): Uganda "announced new points-of-entry measures and movement restrictions on the Uganda–DRC border"; no reopening of Mpondwe-Lhubiriha found | 2026-11-04 · 11-04 · 11-07 · 11-10 | — | https://www.monitor.co.ug/uganda/news/national/budaka-searches-for-man-who-fled-health-facility-after-ebola-scare-5658452 · https://www.kfm.co.ug/suspected-ebola-patient-flees-health-facility-in-budaka/ · https://techreviewafrica.com/news/8183/africa-cdc-supports-uganda-to-unlock-us25-million-for-ebola-preparedness-and-pandemic-response · https://www.iom.int/news/71-ebola-cases-detected-drc-routes-funding-gap-risks-outbreak-remaining-out-control-iom-warns |
| **South Sudan**: Morobo (Central Equatoria) — the two pending samples "tested negative for Ebola" twice and RT-PCR "confirmed Yellow Fever Virus" (NPHI acting ED Dr Ader Macar Achiek, 10 Nov): a 48-year-old farmer who had travelled to **Ariwara (Aru territory, Ituri)** ~2 weeks before onset on 24 Oct, died 1 Nov; Aweil (Malual-Kon PHCC) suspect negative (5 Nov): "South Sudan has not recorded any confirmed case of Ebola"; UNICEF > 50 t of supplies, national simulation "identified … gaps" (3 Nov); IOM: 12 border locations monitored | 2026-11-10 · 11-10 · 11-05 · 11-03 | — | https://www.sudanspost.com/south-sudan-confirms-yellow-fever-death-in-morobo-county/ · https://www.radiotamazuj.org/en/news/article/fatal-yellow-fever-case-confirmed-in-morobo-county · https://eyeradio.org/south-sudan-reports-no-confirmed-ebola-cases-after-aweil-alert-tests-negative/ · https://www.unicef.org/southsudan/press-releases/unicef-scales-preparedness-response-ebola-outbreaks-neighbouring-countries |
| **Burundi**: COUSP (MoH) at Rumonge: "trois personnes suspectes ont déjà été soumises aux examens de laboratoire … négatifs"; six clandestine lake entry points (Kigwena, Gatete, Rumonge, Kizuka, Minago) where travellers "échappent à toute forme de contrôle" · **Kenya**: 9 / 2, no case since 19 Oct; sixth patient discharged, one in care; 52 contacts "expected to complete quarantine by November 11" (not confirmed released by the cutoff); 760,415 travellers screened (DON 625) · **Nigeria**: 62 contacts, 28 remaining at 9 Nov, all out by 13 Nov; Adamawa (2) and Rivers (1) suspects negative; provisional end-of-outbreak 7 Dec · **Israel**: two DRC returnees negative (4 Nov) · **CAR, Republic of the Congo, Rwanda, Tanzania, Zambia, Angola**: no statement, alert or suspect dated 4–11 Nov found (ECDC 10 Nov: Rwanda screening reinforced at land borders and Kigali airport) · Africa CDC (5 Nov briefing): 31-country survey "found critical gaps" in IPC, case management, logistics; ten high-risk countries unchanged (South Sudan, Rwanda, Zambia, CAR, Tanzania, Ethiopia, Angola, RoC, Burundi, Somalia); "isolating the virus, not isolating countries"; IOM (10 Nov): 71 confirmed cases detected at IOM-supported surveillance points since the start, "95 per cent of them on informal routes", 258 bodies intercepted, USD 59.8 M gap | 2026-11-09 · 11-06 · 11-10 · 11-04 · 11-06 · 11-10 | — | https://www.iwacu-burundi.org/region-sud-rumonge-la-menace-de-la-maladie-a-virus-ebola-est-bien-reelle/ · https://www.radio47.fm/news/kenya-discharges-sixth-ebola-patient-as-52-contacts-remain-under-monitoring-43597/ · https://www.vanguardngr.com/2026/11/ebola-28-contacts-under-surveillance-in-nigeria-ncdc/ · https://www.jpost.com/health-and-wellness/article-913833 · https://english.news.cn/20261106/3c6cb90f80f14eaf82ce0bd0e5c4ff2f/c.html · https://news.un.org/en/story/2026/11/1168781 |
| Previous run's sources (MoH "confirmed = a third of all cases", AP 13 Oct; Africa CDC / AP "80 % outside monitored contacts", 31 Oct; MMWR 75(35) alert testing 72 %; INSP SE41 61.2 % of validated alerts tested; Kivu 2018–20 export precedent; Uganda outbreak-end statement 27 Aug; the Kasindi escapees of 12 and 30 Oct; the Wapinda escapee) | 2026-10-13 · 10-31 · 09-10 · 10-24 · — · 08-27 · 10-13 / 10-30 · 10-26 | — | listed in `reasoning/2026-11-04_all-forecast-full.md` §1 |

Searched and **not found** at the cutoff: INSP SitReps N-0172 and N-0180 and the SE44/SE45 weekly tables; any INSP, Ministry
or Council-of-Ministers explanation, re-application or withdrawal of the +314 Ituri deaths; ECDC updates of 4, 7, 8 and 11 Nov and CDTR weeks 44–45; any WHO DON after 625 on this outbreak; WHO AFRO bulletins 43–45, DG remarks 4–11 Nov, an RRA v5 or a third IHR EC meeting; a CDC CFA update after 2 Nov; UKHSA week 45; an epiforecasts build on SitRep 177 or later; any peer-reviewed or preprint estimate of Rt, CFR, ascertainment or delays for this outbreak 1–11 Nov; an Africa CDC figure for the share of cases outside known contacts; any Ituri, Haut-Uélé or Tshopo provincial-coordination
cumulative bulletin for November; confirmation that the Beni–Butembo–Lubero union strike (notice expired ~29 Oct) began, or
any settlement at Nia-Nia, Rwampara, Kasenyi / Tchomia, Oicha, Bas-Uélé or Tshopo, or any report of arrears paid; resumption of
Bafwasende's response; recapture of the Bafwasende, Wapinda or Kasindi (30 Oct) escapees or the Budaka absconder; a second
Budaka sample result; confirmation that the Bulongo CTE or the Lubiriha transit centre opened; the names of the burned
Mabalako health centres or a patient death toll there; a Butembo Ervebo campaign on 9 Nov or TUMAINI enrolment numbers;
laboratory kit / buffer status in Beni or Kisangani; any announced switch to weekly SitReps, a dashboard or onset-date
re-basing; any confirmed, probable or published suspected BDBV case in any of the nine neighbours 4–11 Nov (every alert
found resolved negative); release of Kenya's last 52 contacts on 11 Nov; any new country with a case other than the UK
medevac; any Ugandan alert-test or contact count; IOM / OCHA flow-monitoring for the three borders; a per-country Africa CDC
readiness list.

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| date | SitRep | cum cases | cum deaths | 24 h cases (by province) | 24 h deaths (community swab+ / CTE) | samples / positives | contacts seen | Δ check |
|---|---|---|---|---|---|---|---|---|
| Sun 1 Nov | N-0171 | 10,532 | 5,126 | 65 (NK 39, It 19, HU 7) | 23 = 20 + 3 | 464 / 65 (14.0 %) | 84.0 % | previous anchor |
| Mon 2 Nov | *N-0172* | *10,606* | *5,164* | *74 implied* (It 31, NK 39, Tshopo 2, NU 2 [Wapinda 3 → 5]) | *38 implied* (It 24, NK 13, Tshopo 1) | — | — | **never published**; implied by N-0173 cumulative − stated 62 / 34; provincial split by Tableau 1 subtraction |
| Tue 3 Nov | N-0173 | 10,668 | 5,198 | 62 (NK 36, It 23, HU 3) | 34 = 18 + 16 | 441 / 62 (14.1 %) | 83.9 % | ✓ national and per province; 22 cases / 10 deaths parked under Biena, moved to Beni in N-0174 |
| Wed 4 Nov | N-0174 | 10,741 | 5,230 | 73 (NK 36, It 30, HU 6, Tshopo 1) | 32 = 23 + 9 | 526 / 73 (13.8 %) | 82.7 % | ✓; Mahagi notifies a case after 91 days |
| Thu 5 Nov | N-0175 | 10,803 | 5,267 | 62 (NK 32, It 28, HU 1, Tshopo 1) | 37 = 22 + 15 | 454 / 62 (13.7 %) | 82.6 % | ✓; 13 suspects uninvestigated (Ituri) |
| Fri 6 Nov | N-0176 | 10,879 | 5,302 | 76 (It 47, NK 24, HU 4, NU 1) | 35 = 22 + 13 | 456 / 76 (16.7 %) | **75.4 %** | ✓ (lab text says NK 14, table 24; PEC paragraphs copied from N-0175; "non investigués" column prints 262); ADF attack night 5–6 Nov, "fuite de plusieurs malades, dont des contacts à haut risque" |
| Sat 7 Nov | N-0177 | 10,920 | 5,323 | **41** (It 24, NK 12, HU 5) | 21 = 12 + 9 | 423 / 41 (**9.7 %**) | **69.8 %** | ✓ (editor notes unresolved in the narrative; tables reconcile) |
| **Sun 8 Nov** | **N-0178** | **10,990** | **5,354** | **70 (It 40, NK 23, HU 5, Tshopo 2)** | 31 = 22 + 9 | 614 / 70 (11.4 %) | 79.2 % | ✓ — **anchor** (lab paragraphs copy-forwarded from N-0177; NK EDS "données du 05/11") |
| Mon 9 Nov | N-0179 | 11,042 | 5,387 | 52 (It 30, NK 17, HU 5) | 33 = 19 + 14 | 557 / 52 (9.3 %) | 79.7 % | ✓ — observed day inside +1 |
| Tue 10 Nov | N-0180 | not published | | | | | | |

"Δ check" = the change in the cumulative equals the SitRep's stated 24-hour count, nationally and per province and zone
(script `arith.py` of the collection step; the agent's parsed Tableau 2 deltas sum to 458). Week 45 = 10,990 − 10,532 =
**458** / 5,354 − 5,126 = **228** on the cumulative basis, the difference of two *observed* Sundays; the six published 24-hour
counts sum to 384 / 190 and the never-published 2 Nov accounts for exactly the remainder (`DATA_NOTE_N0172`). On the seven
days, 119 of the 190 stated deaths (**63 %**) were swab-positive community deaths and ~31 % of the stated cases were
post-mortem confirmations (33 % in week 44). Samples 3,471 on the six published days (~580/day, up from ~440), positivity
9.3–16.7 %. The day-of-week profile over weeks 40–45 (printed by the script) is Mon 0.151, Tue 0.127, Wed 0.144, Thu 0.137,
Fri 0.140, Sat 0.135, Sun 0.165 for cases: Monday carries ~15 % of a week, so the observed 52 of 9 Nov is read as a
below-level Monday (the previous Mondays: 81, 74*, 85, 78, 62).

**The harmonisation.** Ituri cumulative deaths by SitRep: 3,492 (1 Nov) → 3,532 (3 Nov) → 3,541 → 3,565 → 3,584 → 3,594 →
3,613 (8 Nov) → 3,628 (9 Nov); increments 40 (two days), 9, 24, 19, 10, 19, 15 — each equal to the stated Ituri 24-hour deaths.
The "À ventiler" row (unallocated Ituri CTE deaths) prints **493 in every Tableau 2 from N-0171 to N-0179**; zone deaths + 493
= province deaths each day. National CFR 48.7–48.8 %. No "harmonisation", "réconciliation", "correction" or "mise à jour"
wording in N-0173…N-0179 beyond a Bas-Uélé "rectification des données de Bondo" (4 suspects, not 19). The weekly SE43 slide
(CNC of 4 Nov, uploaded 10 Nov) is on the reverted series (10,467 / 5,103 as of SitRep 170).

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
| **2026-11-08 (wk45)** | **458** | **228** | **0.970** | **10,990** | **5,354** |

Weeks 30–37 are the corrected series from the previous runs' corrections registers; weeks 38–44 from the daily tables of the
earlier runs; week 45 is computed from the daily table above. The sd of the weekly log step over weeks 31–45 is **0.121**;
the last four steps are +0.05, +0.04, −0.07, −0.03. INSP's SE43 table (21 days to 31 Oct: 1,489 cases, +14 % on the prior 21
days) and its zone Rt estimates (EpiEstim 5–25 Oct: Beni 1.16, Mandima 1.08, Bunia 1.06, Mutwanga 1.76, Oicha 1.39, Aru 2.98)
describe the three rising weeks that preceded the two declines; its 7-day projections against the realised week 45: Beni 118
[108; 130] vs 103, Mandima 95 vs 79, Bunia 109 vs 35, Rwampara 77 vs 16, Aru 40 vs 0, Mutwanga 26 vs 35 — the zone-level
projections again miss by factors of two to infinity in both directions, which is the argument for forecasting the national
aggregate.

### 2.3 Provincial structure

| province | cum 8 Nov (cases / deaths) | wk42 | wk43 | wk44 | **wk45** (daily, 2 Nov implied) | CFR |
|---|---|---|---|---|---|---|
| Ituri | 7,654 / 3,613 (28/36 HZ) | 266 | 251 | 220 | **223** (31*, 23, 30, 28, 47, 24, 40) | 47.2 % |
| Nord-Kivu | 2,720 / 1,488 (17/34) | 173 | 225 | 209 | **202** (39*, 36, 36, 32, 24, 12, 23) | 54.7 % |
| Haut-Uélé | 491 / 214 (7/13) | 32 | 21 | 31 | **24** (0*, 3, 6, 1, 4, 5, 5) | 43.6 % |
| Tshopo | 98 / 32 (7/23) | 14 | 10 | 9 | 6 (2*, 0, 1, 1, 0, 0, 2) | 32.7 % |
| Bas-Uélé | 13 / 4 (4/11) | 0 | 0 | 0 | 0 | 30.8 % |
| Sud-Kivu | 3 / 1 | 0 | 0 | 0 | 0 | no case since 29 May |
| Sud-Ubangi | 2 / 1 | 0 | 0 | 0 | 0 | > 42 days (Council of Ministers, 6 Nov) |
| Nord-Ubangi | 9 / 1 (2/11) | 2 | 1 | 3 | **3** (Wapinda 2 on 2 Nov, Yakoma 1 on 6 Nov) | no CTE; 12 isolated at HGR Wapinda |

67 of 178 health zones affected (unchanged all week; "Aucune nouvelle zone de santé" every day; the government now counts
"58 zones currently affected" and 25 zones ≥ 21 days silent). Week-45 zone deltas on the cumulative basis (wk44 in
brackets): **Beni 103** (99), **Mandima 79** (58), **Bunia 35** (63), **Mutwanga 35** (22), **Mambasa 30** (22), Mangala 21 (11),
Rwampara 16 (19), Oicha 13 (19), Nizi 12 (16), Kalunguta 12 (9), Mabalako 11 (16), Mongbwalu 10 (5), Pawa 10 (7), Lita 8 (9),
Isiro 8 (6), **Katwa 7 (17)**, **Butembo 7 (12)**, Masereka 5 (4), Wamba 4 (14), Kabondo 4 (4), Rimba 4 (3), Vuhovi 3 (0),
Nia-Nia 2 (5), Musienene 2 (5), Lubero 2 (2), Nyankunde 2 (3), Wapinda 2 (0), Boma-Mangbetu 2 (1), Mahagi 1 (0), Yakoma 1 (3),
Biena 1, Kyondo 1 (1), Fataki 1, Kilo 1 (2), Drodro 1, Mangobo 1, Makiso-Kisangani 1 (4); **Aru 0 (0), Tchomia 0 (1)**, Ariwara 0,
Komanda 0 (0), Kayna 0, Goma 0, Alimbongo 0 (1), Bafwasende 0 (0), Dungu 0, and every Bas-Uélé, Sud-Kivu and Sud-Ubangi zone 0.
Beni + Mandima + Bunia = 47 % of the week (as last week, with Mandima replacing Bunia in second place); the Nord-Kivu–Ituri
border belt (Beni, Oicha, Mabalako, Mutwanga, Mandima, Mambasa, Komanda, Lita) = **62 %** (53 %). The last two weeks'
provincial mix (the descriptive hotspot read used in §6) is Ituri 48 %, Nord-Kivu 44 %, Haut-Uélé 6 %, Tshopo 2 %,
Nord-Ubangi < 1 %. The Nord-Kivu provincial coordination's own ledger (2,754 / 1,649 at 5 Nov; 2,826 / 1,738 on 10 Nov) runs
**100–160 cases and 210–250 deaths above** the INSP table (2,720 / 1,488 at 8 Nov; provincial CFR 60 % vs 54.7 %), a wider gap
than at 25 Oct (+114 / +131); no statement of reconciliation was found — the national series is the one forecast.

### 2.4 Operational indicators, week 45 (INSP N-0173…N-0179)

- **Laboratory**: 3,471 samples over the six published days (441–614/day), positivity 9.3–16.7 % nationally; Ituri 8.6–15.1 %,
  Nord-Kivu 4.3–17.8 % (Beni 36.8 % on 9 Nov re-samples excluded), Haut-Uélé 5.6–26.3 %. Ituri blood-stock rupture every day;
  Tshopo MVE buffer rupture, two RadiOne modules down, diesel pre-rupture (4–8 Nov); Bas-Uélé Buta generator down (3–4 Nov);
  N-0178's laboratory paragraphs are copy-forwarded from N-0177. INRB: 1,526 genomes sequenced.
- **Alerts**: 3,242–4,726 notified/day, 441–573 validated suspects; 13 uninvestigated on 5 Nov (Ituri); the N-0176 table
  prints **262 "non investigués"** (Ituri 99, Nord-Kivu 149, Haut-Uélé 13) against a text that says 100 %; Nord-Ubangi now
  reporting (97.7–98.5 %).
- **Contacts**: 83.9 % (3 Nov) → 82.7 → 82.6 → **75.4 → 69.8 % (7 Nov; 23,276 of 33,346)** → 79.2 → 79.7 % (9 Nov); Nord-Kivu
  **62.3 %** on 7 Nov, Beni 65.3–66.8 % (3–4 Nov), Kayna 0 of 141, Lubero 0 of 301, Vuhovi 0 of 587 (4 Nov), Mangala 0 of 659
  (4 Nov), Tshopo 46–76 %; six Bas-Uélé contacts lost > 27 days. WHO DON 625: 14-day averages to 3 Nov national 86 %,
  Nord-Kivu 82 %, Tshopo 71 %.
- **Community deaths**: swab-positive community deaths 18, 23, 22, 22, 12, 22, 19 (3–9 Nov); 63 % of the week's stated deaths;
  WHO DON 625: 335 of 512 deaths since 21 Oct (65 %). Ituri EDS 53–83 done/day on 77–125 alerts (59–83 %), 4–23 swab
  failures/day (23 on 9 Nov, 18 %), 6–20 postponed; Nord-Kivu 54–71 done, **16–28 postponed every day** (N-0178's figures
  "datent du 05/11"); Tshopo **0 of 10 on 9 Nov, 10 failures** ("le pilier se dégrade"); Bas-Uélé 0 (reticence); Mambasa 18
  community-death alerts pending (2 Nov); Beni EDS teams attacked, rumours of empty coffins (Red Cross, 3 Nov).
- **Beds**: Nord-Kivu CTE/CT occupancy **94.6 % (401 / 424) on 3 Nov**, 90.8 % on 4–5 Nov, **233 → 210 → 184 → 155 confirmed
  patients outside CTE/CT** (3 → 8 Nov); Beni's two CTEs "ont atteint et dépassé leurs capacités" (~80 for ~60 beds, a third
  CTE planned); PEC completeness Nord-Kivu 71–79 % (Oicha, Vuhovi, Mabalako, Biena, Mutwanga, Lubero missing on different
  days); Ituri 33–36 % (341–364 patients, 32–37 critical), Kasenyi CTE not reporting (strike), low capacity at Kilo, Lolwa,
  Mandima, Biakato; Haut-Uélé 24–25 %; Nord-Ubangi 12 isolated at HGR Wapinda, no CTE. National in isolation 1,056 → 966 → 651
  (9 Nov). Recoveries 2,834 → 2,990 (156 in the week).
- **Security / access**: the ADF attack on Cantine / Kelekele (Baswagha-Madiwe, Mabalako–Beni) night 5–6 Nov — "l'hôpital s'est
  vidé de ses malades", ~180 patients incl. one confirmed, suspects and high-risk contacts dispersed; 44 bodies counted at
  Aloya / Mabalako, three health centres burned, Beni CTE arson attempt (36 patients), **response activities of 6 Nov
  suspended** (WHO); N-0178: suspects and contacts lost to follow-up after the Aloya massacres; Oicha EDS team stoned (2 Nov),
  six confirmed fled transfer, one died in hiding, ambulance attacked at Ntwani; grenade at the Beni health-zone office; ADF
  attacks on Maikengu / Kambau (Lubero, 3 Nov); Djugu / Fataki clashes from 8 Nov with humanitarian access restricted; Nizi
  crossing and Bunia–Kasenyi road cut (8 Nov); PoC Avakubi (Nia-Nia) closed; Bafwasende suspended with its two confirmed
  escapees untraced; Kabondo case #84 refusing hospitalisation (12 days); CTE Météo (Tshopo) invaded to seize a body;
  Mongbwalu PoC refusals 30–43 %; Mandima patients "s'évadent".
- **Workforce**: N-0178: "grèves dans les quatre provinces en raison des salaires impayés"; N-0179: September unpaid (Ituri,
  Haut-Uélé), three months' arrears Nord-Kivu; Kasenyi CTE strike all week; Bas-Uélé "grève sèche" paralysing 13 HGR (4–6 Nov);
  Tshopo public-agent strike; Haut-Uélé strike threat (3 Nov); **Butembo / Katwa / Musienene CTE, transit-centre and PCI-WASH
  staff announce a "grève sèche illimitée" from Thu 12 Nov** (letter of 9 Nov; ACP, Reporter.cd 10 Nov); Oicha CTE
  memorandum (4 Nov, four months unpaid); Nia-Nia unresolved since 22 Oct; the Beni–Butembo–Lubero intersyndicale notice
  (expired ~29 Oct) never reported as started; no arrears reported paid. Health-worker infections: Nord-Kivu 152 cumulative,
  4 doctors dead; nurse Justin Kataliko died 5 Nov (Beni); a British NGO doctor evacuated 5 Nov.
- **Vaccination / trials**: Ervebo Ituri 3,023 (6 Nov) → 3,368 (9 Nov); **Nord-Kivu 2,599 of 2,600 doses used on 8 Nov,
  stock exhausted** (Beni 1,790, Oicha 200, Kalunguta 150, Mabalako 126); Haut-Uélé 3,000 doses received at Isiro (5 Nov);
  Bas-Uélé 2,000 of 13,202; Nord-Ubangi 500 doses, campaign 9–14 Nov; Tshopo 13,310 (89 %). TUMAINI "four vaccination rings
  are in place" (5 Nov), no enrolment number. **Nothing here bends the forecast**: ring sizes are tiny and efficacy against
  BDBV is unknown.

### 2.5 Response context, 2–11 Nov (what could move *reported* counts in the window)

- **Detection-suppressing** (argue for an artefact share in any dip and for lumpy catch-up later): the suspended Beni /
  Mabalako activities after 5–6 Nov and the 41-case Saturday that followed; the Butembo / Katwa / Musienene "grève sèche
  illimitée" from 12 Nov (sampling at the transit centres and admissions stop in the outbreak's second Nord-Kivu cluster);
  the Kasenyi, Nia-Nia, Bas-Uélé and Tshopo stoppages and the Oicha memorandum; Tshopo's EDS pillar at 0 of 10; the 262
  uninvestigated suspects of 6 Nov; Djugu / Fataki access restricted and the Nizi / Kasenyi roads cut; the Nord-Kivu vaccine
  stock exhausted (a reason for contacts not to present); N-0177's unresolved editor notes and N-0178's copy-forwarded
  laboratory section; the never-published 2 Nov. These raise `P_SHOCK` to 0.18.
- **Detection-raising**: the ~180 dispersed Kelekele patients and contacts and Oicha's six fugitives surfacing as confirmed
  cases or swabbed community deaths; the Nord-Kivu provincial ledger 100–160 cases / 210–250 deaths above the national table
  (any reconciliation is a step up); Mandima's ledger (> 300 deaths vs INSP 299 — the week's 35 added deaths narrowed that gap
  but Mandima's 79 cases suggest more community deaths to swab); Mambasa's 18 pending community-death alerts; the Ituri
  harmonisation if re-applied (deaths only; carried separately, §4.1 step 4b); a catch-up of the 6–7 Nov stoppage; batched
  SitRep release (ECDC bundled three days on 9 Nov). None imposes an ascertainment trend (§9.2).
- **Transmission-raising**: the dispersal itself ("fears spread to Madiwe grouping"); Beni at its weekly record with CTEs over
  capacity and 155–233 confirmed patients outside standardised structures; Mandima 79 and Mambasa 30 rising with patients
  escaping; Mutwanga 35 at the border; Nord-Kivu contact follow-up at 62–77 %; the Butembo strike removing care for the
  Katwa / Butembo / Musienene cluster from 12 Nov; the Nord-Kivu vaccine stock exhausted.
- **Transmission-lowering / neutral**: Bunia 63 → 35, Katwa 17 → 7, Butembo 12 → 7, Oicha 19 → 13, Rwampara 16; "la tendance
  commence à chuter" (Katwa MCZ), "un recul de la transmission dans plusieurs foyers" (Minister), Ituri "ne conduit plus la
  dynamique"; Mutwanga's peak "à la 43e semaine" (provincial coordination); 25 zones ≥ 21 days silent, Sud-Ubangi > 42 days;
  Aru and Tchomia 0; Lubero's structures reopened; Uganda's measures (no effect on DRC counts).

---

## 3. Corrections register and evaluation of the previous run (2026-11-04)

**One publication gap, no seam.** N-0172 (2 Nov) was never published; the 2 Nov row of `DAILY_ROWS` is implied by subtracting
N-0173's stated 24-hour counts (62 / 34) from its cumulative, as was done for 3 Oct (N-0142). Week 45's total is the
difference of two observed Sundays and is unaffected. The previous anchor (10,532 / 5,126) is confirmed unchanged by the N-0173
arithmetic (10,532 + 74 + 62 = 10,668) and by ECDC (5 and 6 Nov). Every published daily delta 173 → 179 reconciles nationally,
per province and per zone; the one intra-week quirk (22 cases / 10 deaths parked under Biena in N-0173 and moved to Beni in
N-0174) leaves the provincial and national totals untouched. The +314 harmonisation was not re-applied (§2.1).

**Scoring the 2026-11-04 forecast against week 45 (realised 458 / 228; anchor 10,990 / 5,354):**

| | forecast median | realised | ratio | 50 % band | 80 % band | 90 % band |
|---|---|---|---|---|---|---|
| +1 new cases | 483 | 458 | **0.948** | 424–551 (inside) | 394–590 | 347–668 (inside) |
| +1 new deaths | 257 | 228 | **0.887** | 216–332 (inside) | 198–517 | 171–600 (inside) |
| +1 cumulative cases | 11,015 | 10,990 | — | 10,956–11,083 (inside) | | 10,879–11,200 (inside) |
| +1 cumulative deaths | 5,383 | 5,354 | — | 5,342–5,458 (inside) | | 5,297–5,726 (inside) |
| turning point, cases +1 | continued 0.56 / peak 0.22 / reacc 0.22 | r = log(458 / 482.8) = −0.053 → `continued_trend` (plateau persists) | | | | |
| turning point, deaths +1 | continued 0.40 / peak 0.26 / reacc 0.34 | r = log(228 / 252.8) = −0.103 → `continued_trend` | | | | |
| death revision | P(landed by +1) 0.20 | did not land | | | | |
| spillover +1 | ANY imported 0.203, Uganda 0.152 | no neighbour reported a confirmed case by the cutoff (the UK medevac is outside the set and not an export event) | | | | |

The case call — a volatile plateau around ~480 with a +1 %/week drift prior — was realised for the fifth week running, on the
low side again (ratio 0.95; the no-change null's error of 14 against the forecast's 25). The death call was realised and
the revision mixture, which put 20 % of the +1 mass at ~550, cost calibration at the median (the organic median, 240, would
have scored 0.95); the realised 228 sat at the lo40 of the mixture distribution. The published model's one-week-ahead
(668, 90 % 497–922, for 31 Oct – 6 Nov on data to 30 Oct) **missed**: the model's own evaluation page records 465 observed on that window, 90 % coverage 0 and bias +0.95 for that release, and a pooled case bias of +0.40 with relative skill worse than a persistence baseline; its new build (data to 6 Nov) forecasts 577 (416–786) for 7–13 Nov, 25 % above this run's level.

**What changes as a result** (§4.1): (i) the plateau regime and the level blend are kept; (ii) the growth-prior window grows
with the plateau (`TREND_WEEKS` 7 → 8: 475, 383, 487, 463, 486, 508, 472, 458 → +0.011/week), so the second decline is an
interior point of a flat window rather than a new direction, but the shrunk prior (+0.006) is now nearly zero; (iii) the
observed Monday (52 / 33) enters the +1 week as data, with the remaining six days simulated from the level and the day-of-week
profile; (iv) `P_SHOCK` 0.15 → 0.18 for the named stoppages and dispersals of §2.5; (v) the **death-revision mixture is cut to
0.07 / 0.13 / 0.18 / 0.21** (`DEATH_REVISION_P_CUM`) after nine reports on the old series, INSP's own weekly product on it and
ECDC's note withdrawn; (vi) `G_LONGRUN` stays 0 (two small declines against a dispersal that seeds +2…+3 and zone Rt's above 1
in INSP's own table); (vii) Spillover raises Uganda's proximity multiplier 1.3 → 1.4 on a belt share that rose 4.9 % → 7.9 %
(Mutwanga 35), retires the 12 Oct escapee, fades the 30 Oct escapees (import 0.03 → 0.02) and the Nigeria chain (0.02 → 0.01),
adds the Budaka absconder (0.01), lowers South Sudan's share 0.09 → 0.08 (Morobo = yellow fever) and raises "other" to 0.11;
(viii) Underreporting nudges the chain-visibility, alert-cascade and community-death signals down for the follow-up collapse,
the suspended activities, Tshopo's EDS and the provincial ledgers; (ix) Late reporting raises the backlog shares (cases and
deaths 0.10 → 0.12) for the dispersal and the stoppages.

### Track record at +1, weekly-new cases, now fifteen runs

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
| **wk45** | **458** | **483** | **0.95** |

Geometric-mean realised/forecast **0.969**, log-sd **0.177** (was 0.970 / 0.183; printed by the script from `TRACK_RECORD`).
The 90 % bands have contained 14/15 at +1 and the 50 % bands 11/15. The empirical log-sd implies a 90 % half-width of
1.645 × 0.177 = 0.29 in log space; this run's model-based +1 band is ×0.74–1.35 of the median (log half-width ≈ 0.30; narrower
than last week's 0.33 because one of the seven days is observed), matched to the empirical error. Directionally, the no-change
null has beaten eight of fifteen calls; the five flat forecasts of the series (runs 10-07 to 11-04) are its five most accurate.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = 0.7 × 458 + 0.3 × 472 = **462.2** (`LEVEL_WEIGHTS = (0.7, 0.3)`); `level_deaths` = 0.7 × 228 +
   0.3 × 239 = 231.3. Judgment call: "now" is a blend rather than the latest week because week 45 contains a suspended-response
   Saturday (41) and a never-published Monday, so part of the −3 % is an artefact that returns; the last three weeks' mean
   (479) sits above the blend, the last-eight-day run-rate (65.1/day = 456/week) on it. The same weights apply to deaths.
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × OLS slope of log(weekly cases) over the last TREND_WEEKS = 8
   weeks` = 0.5 × (+0.0115) = **+0.006**. The script prints the slope for every window: 3-week −0.052, 4-week −0.025, 5-week
   −0.005, 6-week −0.006, 7-week +0.020, **8-week +0.011**; the two-week end-point slope is −0.052. The rule written into the
   script: the trend window is the current regime, never shorter than the regime's lowest point plus its rebound — the regime
   began when the series left the 570–590 level in week 38, so the window is eight weeks. The short windows now say −2 to −5 %
   a week and the long ones +1 to +2 %; the eight-week slope says the drift is +1 %/week, a tenth of the one-step noise.
   - `SHRINK_TREND = 0.5`: the no-change null has beaten eight of fifteen directional calls.
   - `G0_SD = 0.13`: the sd of the weekly log step over weeks 31–45 is 0.121; the OLS slope averages eight weeks.
   - `PHI = 0.70`, `G_LONGRUN = 0.0` (unchanged): the reported series has fallen two weeks running and the government reads a
     retreat (Ituri "ne conduit plus la dynamique"; Katwa "commence à chuter"; Mutwanga past its week-43 peak by the
     provincial coordination's reading — though it printed 35 this week), but (a) the week-45 count carries a response
     stoppage and a never-published day, (b) ~180 patients and every monitored contact of the Kelekele centre dispersed on
     5–6 Nov, six confirmed cases fled transfer at Oicha and Mandima's patients "s'évadent", which seeds chains that surface
     in +2…+3, (c) Beni (103), Mandima (79), Mutwanga (35) and Mambasa (30) are at or near their weekly records while Bunia,
     Katwa, Butembo and Rwampara fall — a hotspot rotation, not a decline, (d) INSP's own EpiEstim table has Beni 1.16
     [1.02; 1.31], Mandima 1.08 and Mutwanga 1.76 for 5–25 Oct and the published model (data to 6 Nov) has Rt 30 % 1.00–1.13 (90 % 0.79–1.42), down from 1.13 a week earlier, with Nord-Kivu P(R > 1) 71 %, Beni 69 %, Mutwanga 78 %, Ituri 44 %, Mandima 25 %, Bunia 23 % — but its case stream has run high at every release (pooled bias +0.40; its 668 for 31 Oct – 6 Nov missed against 465 observed) and its 577 (416–786) for 7–13 Nov is 25 % above this run's level. The direction of the long run is not
     earned by either reading, so the attractor stays zero; the drift enters through `g_0` only. (If the dispersal and the
     Beni–Mandima–Mambasa axis compound and the Butembo strike removes care rather than detection, the national series rises
     ~5 %/week; if the stoppages dark Nord-Kivu's second cluster and Ituri's easing continues, it falls ~5 %/week — both are
     inside the band, §4.2.)
   - `G_INNOV_SD = 0.10`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic median path is g = +0.004, +0.003, +0.002, +0.001 → cumulative factors 1.004, 1.007, 1.009, 1.010 →
   464, 465, 466, 467 expected cases on a full week; the simulated medians (443, 462, 464, 463) sit below it at +1 because the
   observed Monday (52) is a below-profile day (step 3) and ~0.5 % below it thereafter because the negative-binomial and
   shock mixtures are right-skewed around the mean.
3. **Observation noise and the observed Monday.** Reported weekly counts are negative-binomial around the path mean with
   `NB_SIZE_CASES = 80` (CV ≈ 0.11 at 460/week; daily counts ranged 41–76 this week and 52–81 last week) and a
   **reporting-shock mixture**: with probability `P_SHOCK = 0.18` (was 0.15) a week's reported count is multiplied by
   `exp(N(0, SHOCK_SD = 0.22))` — the 22 Jul WHO batch, the 22 Aug incomplete day, the 26 Sep Mandima dump, the unpublished
   3 Oct and 2 Nov days, the 40 / 97 pair of 17–18 Oct, the −1 seam of 12 Oct, the −10 Beni revision of 21 Oct, the 88 / 96 pair
   of 24–25 Oct, the +3 silent Yakoma entry of 28 Oct, the 30–31 Oct death harmonisation / reversion and the 41 of 7 Nov are the
   precedents, and the +1/+2 windows carry the named one-off events of §2.5 (the Butembo / Katwa / Musienene strike from 12 Nov,
   the suspended Beni / Mabalako activities, Kasenyi, Nia-Nia, Bas-Uélé, Tshopo, Djugu's access, the cut roads on the
   suppressing side; the dispersed Kelekele patients and contacts, Oicha's fugitives, the Nord-Kivu provincial ledger,
   Mandima's ledger, Mambasa's pending alerts, a catch-up of the stoppage on the other). The shock is symmetric: the
   suppressing and raising events are of similar size and neither is certain. **The +1 week is partly observed**: Monday 9 Nov
   printed 52 cases / 33 deaths (N-0179), so on every path `new_+1 = 52 + NB(λ_+1 × 0.849, 80 × 0.849)` where 0.849 is the
   Tue–Sun share of a week from the day-of-week profile of weeks 40–45 (`dow_profile`, Monday share 0.151); deaths likewise
   with the death profile (Monday 0.148). This is why the +1 median (443) is 4 % below the level: 52 is a below-profile Monday
   (the level implies ~70), and the six remaining days are simulated at the level. The +1 band is narrower than last week's
   (×0.74–1.35 against ×0.72–1.38) because one seventh of the week is data.
4. **Deaths.** (a) Organic: reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`,
   negative-binomial with `NB_SIZE_DEATHS = 50`, where `dcr` is logit-normal around `DCR_MEAN = 0.505` (the last four weeks'
   deaths divided by the same lagged mix: 0.462, 0.570, 0.493, **0.493**) with `DCR_SD_LOGIT = 0.15` and no drift
   (`DCR_DRIFT_PER_WEEK = 0`). `DCR_LAG_WEIGHT = 0.35` because roughly a third of a week's confirmed deaths are deaths in care
   of cases confirmed earlier (community deaths, 63–65 % of the total, are confirmed and counted as cases on the same day). No
   drift: the ratio repeated at 0.49; Nord-Kivu (CFR 54.7 %) at 44 % of cases and the community-death share at 65 % hold it
   near 0.5. The organic +1 death median is **224** (33 observed on the Monday plus the simulated remainder).
   (b) **Revision mixture** (`DEATH_REVISION_P_CUM = (0.07, 0.13, 0.18, 0.21)`, `DEATH_REVISION_SIZE = 314`,
   `DEATH_REVISION_SIZE_SD_LOG = 0.15`): on each path the +314 Ituri harmonisation re-enters the INSP cumulative series in at
   most one horizon week, with cumulative probability 0.07 by the end of +1, 0.13 by +2, 0.18 by +3, 0.21 by +4 (a hazard
   0.07, 0.06, 0.05, 0.03), landing in that week's reported new deaths; its size is 314 × exp(N(0, 0.15)). Cases are untouched.
   What changed since last run's 0.20 → 0.45: the +1 hazard of 0.20 did not realise; nine further reports (1–9 Nov) stayed on
   the old series with the 493 "à ventiler" untouched; INSP's own weekly SE43 product (uploaded 10 Nov) is on the reverted
   series; ECDC's 9–10 Nov updates replaced the harmonisation note with "data … under continuous review and harmonisation";
   the Council of Ministers of 6 Nov said nothing of it. What keeps it above zero: the 493 unallocated deaths are plainly meant
   to be allocated, the N-0170/171 footnote described a completed exercise, and Africa CDC / AFP / the published model adopted
   5,372. The script prints the realised share: the revision landed on 0.211 of paths (0.069 / 0.129 / 0.180 / 0.211 by
   +1…+4). The Nord-Kivu provincial ledger's +210–250 deaths is a *second* reconciliation risk of comparable size with no
   precedent in the national series; it is left inside the symmetric shock mixture and named in §11.
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution, i.e. the bounds of
the central q % interval; `median` is the 0.5 quantile. Counts are rounded to integers after quantile extraction and the
ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 | 329 | 393 | **443** | 499 | 598 |
| cases | new | +2 | 286 | 381 | **462** | 562 | 741 |
| cases | new | +3 | 246 | 358 | **464** | 601 | 876 |
| cases | new | +4 | 212 | 337 | **463** | 638 | 1,016 |
| cases | cumulative | +1 | 11,319 | 11,383 | **11,433** | 11,489 | 11,588 |
| cases | cumulative | +2 | 11,638 | 11,782 | **11,900** | 12,040 | 12,280 |
| cases | cumulative | +3 | 11,915 | 12,158 | **12,370** | 12,631 | 13,107 |
| cases | cumulative | +4 | 12,153 | 12,515 | **12,841** | 13,256 | 14,066 |
| deaths | new | +1 | 165 | 200 | **228** | 263 | 505 |
| deaths | new | +2 | 143 | 191 | **234** | 290 | 491 |
| deaths | new | +3 | 126 | 183 | **238** | 315 | 511 |
| deaths | new | +4 | 109 | 172 | **237** | 330 | 544 |
| deaths | cumulative | +1 | 5,519 | 5,554 | **5,582** | 5,617 | 5,859 |
| deaths | cumulative | +2 | 5,691 | 5,763 | **5,827** | 5,918 | 6,161 |
| deaths | cumulative | +3 | 5,847 | 5,972 | **6,091** | 6,253 | 6,516 |
| deaths | cumulative | +4 | 5,984 | 6,172 | **6,351** | 6,568 | 6,961 |

(The CSV carries all nineteen quantile columns; the five shown are the ones a reader checks first. The organic death
quantiles, printed by the script, are 164 / 224 / 305 at +1 and 108 / 233 / 500 at +4 for q05 / q50 / q95.)

**Why this path.** Eight weeks of oscillation between 383 and 508 around a mean of ~467, the last two steps −7 % and −3 %
after three +4.5 % steps, all within one noise sd of each other; a week whose trough day followed an attack that suspended the
response; positivity 9–17 % on sample volume up 30 %; Rt above 1 in Beni, Mandima and Mutwanga in INSP's own table and
1.00–1.13 (30 % CrI; 90 % 0.79–1.42, data to 6 Nov) with Nord-Kivu P(R > 1) 71 % and Ituri 44 % in the published model, with Nord-Kivu (44 %) at or over capacity and its contacts 62–77 % followed, and Ituri
(48 %) rotating from Bunia to Mandima and Mambasa; and the field reads — "un recul de la transmission dans plusieurs foyers"
(Minister, 6 Nov) and "la tendance commence à chuter" (Katwa) against "l'hôpital s'est vidé de ses malades" (Kelekele), Beni
"dépassé leurs capacités" and "Sans paix, nous ne pouvons pas arrêter Ebola" (WHO) — which this run treats as a plateau whose
engine has moved into the Beni–Mandima–Mambasa–Mutwanga axis. The four-week increment median is **1,851** cases (90 %
1,163–3,076) against the flat-at-462 null of 1,829 (with the observed Monday) and the previous run's 1,967.

**Interval width across horizons.** The 90 % band on new cases is ×0.74–1.35 of the median at +1 and ×0.46–2.19 at +4:
the growth-rate random walk compounds (the sd of the cumulative log-growth grows roughly as √k × 0.10 on top of the g₀
uncertainty of 0.13), while the observation-noise share of the width is roughly constant; the +1 band is the narrowest of
the series so far because one day of the week is observed. For cumulative counts the *relative* width narrows with the
anchor in the denominator (11,319–11,588 at +1 is ±1.2 %; 12,153–14,066 at +4 is ±7.5 %) even as the absolute width grows,
because the anchor is observed this week. **Deaths are wider and right-heavy, but less so than last week**: the organic band
is ×0.73–1.36 at +1 (smaller NB size, ratio uncertainty), and the revision mixture puts a second mode ~314 above it carrying
7 % of the mass at +1 (the hi80 → hi90 step 317 → 505 in the CSV is where the mixture's upper mode begins; last week it began
at hi50 → hi60) and 21 % by +4 (where, spread over four possible landing weeks, it widens the band rather than splitting it:
109–544 for +4 new deaths, 5,984–6,961 cumulative). The case bands are near-symmetric in log space; no skew is imposed beyond
the mixtures' own.

**Reported death-to-case relationship.** On the organic path the implied cumulative CFR drifts 48.7 % → 48.6 % (the weekly
ratio 0.505 against the cumulative 48.7 %); with the revision mass the +4 cumulative medians give 6,351 / 12,841 = **49.5 %**,
i.e. the median path carries about a third of the harmonisation's 1.5-point CFR step (last week's median carried half). The
ratio path is held flat inside the observed range 0.46–0.57 of the last four weeks.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases**: 475 → 383 → 487 → 463 → 486 → 508 → 472 → 458; log steps −0.22, +0.24, −0.05, +0.05, +0.04, −0.07, −0.03;
  eight-week OLS slope **+0.011/week** (seven-week +0.020, six-week −0.006, five-week −0.005, four-week −0.025, three-week
  −0.052); INSP's EpiEstim table for 5–25 Oct has Beni 1.16, Mandima 1.08, Bunia 1.06, Mutwanga 1.76, Oicha 1.39;
  the published model's Rt at 6 Nov is 1.00–1.13 (30 % CrI; 90 % 0.79–1.42), growth 0.000–0.009/day (30 %; 90 % −0.016 to +0.027), Nord-Kivu P(R > 1) 71 %, Ituri 44 %; WHO AFRO SitRep 25: 21-day cases +5.5 % (Nord-Kivu +31 %, Ituri −9 %), 7-day average 64.7/day on 7 Nov against 67.0 on 1 Nov. The doubling time on the eight-week slope is ~60 weeks, the halving time on the two-week end-point slope
  ~13 weeks — neither is a trend that two or three sub-noise steps establish. Positivity 9–17 % on ~580 samples/day, alerts
  3,200–4,700/day, validated suspects 440–570/day. **Current regime: plateau** — volatile, 383–640 for fifteen weeks; the last
  two steps are both small and negative, each within a noise sd, one of them carrying a stoppage day. Nord-Kivu's rise has
  moved from Beni + Oicha + Katwa to Beni + Mutwanga + Kalunguta; Ituri's from Bunia to Mandima + Mambasa.
- **New deaths**: 222 → 192 → 224 → 233 → 221 → 285 → 239 → 228; log steps −0.15, +0.15, +0.04, −0.05, +0.25, −0.18, −0.05;
  eight-week OLS slope +0.023/week (the week-43 spike reverted and the series settled at ~0.49 of cases); the death series
  lags cases by roughly a week and is noisier (daily 21–38 this week); the ratio 0.49 twice. **Current regime: plateau** —
  with a pending +314 step in the *reported* series now at 7–21 % (§4.1 step 4b) that, if it lands, is read by the classifier
  as a reacceleration of reported deaths in that week and as an excursion thereafter.

`TP_CURRENT_REGIME = "plateau"` for both metrics.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 simulated paths of the *new* reported series (never the cumulative) and
assigns the path at each horizon to exactly one regime by the **net log change at the end of +k relative to now**,
`r_k = log(new_+k / level_now)` with `level_now` = 462.2 (cases) / 231.3 (deaths):

| regime | rule (plateau regime) | reading |
|---|---|---|
| `reacceleration` | `r_k > +TP_PLATEAU_BAND` (= +0.15, i.e. > 537 cases / > 269 deaths) | net upward: the week ends materially above today's level |
| `peak_decline` | `r_k < −0.15` (< 398 cases / < 199 deaths) | net downward: the plateau breaks into a decline |
| `plateau` | `|r_k| ≤ 0.15` **and** an intermediate week left ±`TP_EXCURSION_BAND` (= ±0.30, i.e. < 342 or > 624 cases; < 171 or > 312 deaths) | up-then-down / down-then-up: a substantial excursion that nets to zero |
| `continued_trend` | `|r_k| ≤ 0.15` with no such excursion | the plateau simply persists |

`any_substantial_change = reacceleration + plateau + peak_decline`; `continued_trend = 1 − any_substantial_change`.
Components are rounded to two decimals first and the aggregates are formed from the rounded components, so the identities
hold exactly in the CSV. `TP_PLATEAU_BAND = 0.15` is tied, as in every previous run, to the reported series' own one-step
noise (sd of the weekly log step 0.121); `TP_EXCURSION_BAND = 0.30` is two noise sds. At +1 there is no intermediate week, so
`plateau` is 0 by construction and every inside-band path is `continued_trend`. Probabilities are point-in-time (the
classification is re-done at each horizon), so they need not be monotone in k.

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.59 | 0.41 | 0.00 | 0.27 | 0.14 |
| cases | +2 | 0.36 | 0.64 | 0.03 | 0.30 | 0.31 |
| cases | +3 | 0.25 | 0.75 | 0.06 | 0.34 | 0.35 |
| cases | +4 | 0.17 | 0.83 | 0.08 | 0.37 | 0.38 |
| deaths | +1 | 0.53 | 0.47 | 0.00 | 0.25 | 0.22 |
| deaths | +2 | 0.31 | 0.69 | 0.06 | 0.30 | 0.33 |
| deaths | +3 | 0.18 | 0.82 | 0.11 | 0.33 | 0.38 |
| deaths | +4 | 0.11 | 0.89 | 0.13 | 0.36 | 0.40 |

**Reading.** At +1 the median case path (443) sits 4 % below the level (462.2; r = −0.042), inside the ±15 % band (398–537),
which holds 0.59 of the paths; the tails are **asymmetric, 0.27 down against 0.14 up**, because Monday's 52 is observed: with
one seventh of the week known to be low, fewer paths can reach 537 and more can fall under 398 — the observation, not a
directional prior, is what tilts +1 (last week 0.22 / 0.22 with no observed day). From +2 the observed day no longer binds and
the tails re-balance (0.30 / 0.31, 0.34 / 0.35, 0.37 / 0.38, the small upward surplus being the +0.006 drift prior and the
right skew of the mixtures); by +4 the compounding random walk has carried 0.75 of the paths out of the band in one direction
or the other, `plateau` (excursion-and-return) reaches 0.08, and `continued_trend` falls to 0.17 — the arithmetic statement
that an eight-week-old plateau in a series with 12 % weekly noise is not expected to still look like one four weeks on. One
more week of this series is read as likelier to break the plateau downward (the Butembo strike, suspended Beni / Mabalako
activities, Tshopo and Nia-Nia dark, Bunia and Katwa easing) than upward (the dispersed Kelekele patients and contacts and
Oicha's fugitives surfacing, Beni / Mandima / Mutwanga compounding, the provincial backlog entering), and from +2 as even.
**Deaths** at +1: 0.53 / 0.25 / 0.22 — the organic distribution alone (median 224 against a level of 231.3, r = −0.03; 33
observed on the Monday) gives 0.26 `peak_decline` and 0.16 `reacceleration`; the revision mixture moves 0.07 of the paths at
+1 into `reacceleration` (a +314 step takes a 224 week to ~540, r = +0.85), taking from the inside-band and downward paths,
net 0.22 / 0.25 / 0.53. At +2…+4 the paths on which the revision has landed and passed are classified `plateau` (an
excursion beyond ±0.30 that nets back inside the band) — the death `plateau` component (0.06–0.13) exceeds the case one
(0.03–0.08) for this reason — while the paths on which it lands in that week join `reacceleration` (0.33 → 0.40 against the
cases' 0.31 → 0.38); `continued_trend` for deaths is 0.11 at +4. The regimes are defined on the reported series, so this is
the correct reading of a reporting artefact the series may still be carrying; the organic death dynamics are the same plateau
as the cases.

**Against last run**: `any_substantial_change` for cases moves 0.44/0.63/0.76/0.83 → **0.41/0.64/0.75/0.83** (the observed
Monday narrows +1; the rest unchanged within rounding); for deaths 0.60/0.78/0.88/0.92 → **0.47/0.69/0.82/0.89**, the whole
difference being the revision mixture cut from 0.20 → 0.45 to 0.07 → 0.21.

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every Numbers path, a weekly importation hazard per neighbour and integrates it:

- **Base rate** `base = (SPILL_PRIOR_EVENTS + SPILL_OBS_EVENTS) / (SPILL_PRIOR_CASES + SPILL_OBS_CASES)` = (2 + 1.9) /
  (3,470 + 8,690) = **3.21 × 10⁻⁴ export events per DRC confirmed case** (was 3.33 × 10⁻⁴) — a Gamma-Poisson posterior mean.
  Prior: the Kivu 2018–20 outbreak produced two export events to Uganda in 3,470 cases. Likelihood: this outbreak has produced
  **1.9 weighted events** (unchanged: the Kenyan index 1.0, the Nigerian case 0.5, the Mutwanga patient who died in Uganda 0.4;
  nothing new on any of them this week) over the ~8,690 confirmed cases since Uganda's last import (16 Jul; cumulative ~2,300
  then → 10,990 now). No new export event occurred 2–11 Nov: WHO DON 625 (6 Nov) "No new country has reported cases since the
  last Disease Outbreak News"; ECDC (10 Nov) and US CDC (10 Nov) list the same five countries. **The British doctor confirmed
  in DRC and medevacked to London on 5 Nov is not an export event** (confirmed before travel, a controlled evacuation, like the
  French case in August) and is not counted; Israel's two returnees, Nigeria's three suspects, South Sudan's Morobo (yellow
  fever) and Aweil samples and Burundi's three suspects all tested negative. Uganda's own May–July episode (15 imported + 5
  locally acquired confirmed cases, outbreak over 27 Aug) is *not* counted in the likelihood because it was concurrent with
  the DRC declaration; it is what defines Uganda's destination share and onward-transmission probability.
- **Current weekly hazard** `H_i,now = base × level_cases × SPILL_DEST_SHARE_i × SPILL_PROXIMITY_i`, so Uganda's is
  3.21e-4 × 462.2 × 0.55 × 1.4 = **0.114/week** (a 37 % four-week cumulative probability on a flat DRC path before the
  realised exposures; last run 0.115/week). On each path the hazard scales with the simulated national weekly cases (`new_c /
  level_cases`); the provincial mix is held at its current value (the descriptive border shares from `BORDER_PROVINCES` are
  Uganda 0.65, Rwanda 0.16, South Sudan 0.09, Tanzania 0.03, Zambia 0.02, Burundi 0.02, Angola 0.02, CAR 0.01, RoC 0.002).
- **Border-belt proximity multiplier** (`SPILL_PROXIMITY`; 1.0 unless named). The hazard is proportional to *national*
  weekly cases, so a change in *where* the cases are relative to a border is invisible to it; this factor carries what changed
  inside the national count. The script computes the border belt's share of national incidence from `BORDER_BELT_WEEKLY`:
  Uganda's belt (Mutwanga, Aru, Mahagi, Ariwara, Tchomia) rose from **4.9 % of national incidence in week 44 to 7.9 % in week
  45** (Mutwanga 22 → 35, Mahagi 0 → 1; Aru, Ariwara, Tchomia 0); South Sudan's (Aru, Dungu, Watsa) 0 → 0; CAR's (Wapinda,
  Dakwa, Yakoma, Bosobolo) 0.6 % → 0.7 % (Wapinda 0 → 2, Yakoma 3 → 1). The multipliers are **Uganda 1.4 (was 1.3), CAR 1.4
  (kept), South Sudan 1.0 (kept)**. Uganda rises because Mutwanga printed its weekly record at the Kasindi crossing, the two
  Kasindi escapees of 30 Oct are still unaccounted for, and the Beni–Oicha–Kasindi axis is where displacement from the
  Cantine attack flows; against it, the border "reste fermée aux Congolais", the Bulongo CTE and Lubiriha transit centre were
  due to open, and a joint Kasindi–Bwera coordination with Ugandan specialists is on site — flow is cut, detection of what
  crosses is raised. CAR stays at 1.4 for a second week with cases in both Ubangi-river zones and no CTE; South Sudan's belt
  is at zero for a second week.
- **Destination shares** (`SPILL_DEST_SHARE`, sum to 1 over the nine neighbours plus "other"):

| destination | share (was) | rests on |
|---|---|---|
| Uganda | 0.55 (0.55) | the only neighbour with realised precedent (2019 ×2; 2026 ×15 imports) and the staging country of both October exports; Mutwanga 35 (101 cumulative), Kasindi's two escapees unaccounted for, IOM: 95 % of the 71 mobile confirmed cases its posts detected used informal routes and Kasese has 13 informal crossings; shaded by the closed border, the measures ECDC records as new on 10 Nov, Ugandan teams at Kasindi, a Budaka returnee's first sample negative, and the fact that both October exports were *confirmed* outside the neighbour set; Aru and Tchomia quiet for a second week |
| other | 0.11 (0.10) | Kenya-type and Nigeria-type air exports and medevacs: the UK evacuation shows the overseas channel is active even though it is not an export event |
| Central African Republic | 0.09 (0.09) | Nord-Ubangi 6 → 9 (Wapinda 3 → 5, Yakoma 3 → 4) on the Ubangi facing CAR; the Wapinda escapee at large; no CTE (12 isolated at HGR Wapinda); Bas-Uélé's minister flags the Yakoma–Monga–CAR movement; CAR silent since 30 Oct ("> 1 500 km et poreuse") |
| South Sudan | 0.08 (0.09) | Morobo's two pending samples resolved as yellow fever (10 Nov) — but the patient had travelled to Ariwara (Aru territory), so the corridor is live; Aweil negative; Aru, Ariwara, Dungu, Watsa 0; Haut-Uélé 24 (Wamba 4, Pawa 10, Isiro 8); UNICEF's simulation "identified gaps"; IOM monitors 12 border locations |
| Rwanda | 0.06 (0.06) | Goma–Gisenyi very high volume but restricted (ECDC 10 Nov: screening reinforced at land borders and Kigali airport); Goma no case since 10 Oct; Kayna 0 of 141 and Lubero 0 of 301 contacts seen but no case; Alimbongo 0, Lubero 2; Sud-Kivu silent |
| Republic of the Congo | 0.04 (0.04) | Ubangi river corridor from Nord-Ubangi (two zones) and Sud-Ubangi (> 42 days); no item in November |
| Burundi | 0.03 (0.03) | Sud-Kivu silent since 29 May; COUSP: three suspects negative, six clandestine lake entry points without control |
| Tanzania | 0.02 (0.02) | Priority 2; nothing after 22 Oct |
| Zambia | 0.01 (0.01) | Priority 2; no affected province within 1,000 km; nothing since July |
| Angola | 0.01 (0.01) | Priority 2; distant; nothing since June |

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
- **Uganda's realised exposures** (`UG_EXPOSURES`, independent of the DRC path; a Uganda-confirmed secondary case counts for
  `imported_case` — any origin — as well as `local_transmission`):
  - **Nigeria case / possible Ugandan acquisition**: 0.02 → **0.01** (a further week with no Ugandan case; Nigeria's own 62
    contacts finish 13 Nov; Uganda has published nothing), timing (0.40, 0.70, 0.90, 1.00).
  - **Kasindi escapee of 12 Oct**: **retired** (0.01 → 0; four weeks of Ugandan silence after the Kasese denial).
  - **Kasindi escapees of 30 Oct**: no report of recapture or crossing in any Congolese or Ugandan outlet: import 0.03 →
    **0.02** (0.45, 0.80, 0.95, 1.00); local 0.02 → **0.015** (0.30, 0.65, 0.90, 1.00).
  - **Budaka absconder (new)**: a man who "recently returned from the Democratic Republic of Congo", isolated 31 Oct at
    Nasanga HC III (Budaka, eastern Uganda), first sample negative, fled before the second sample (Daily Monitor / KFM, 4 Nov),
    no follow-up found: P(confirmed in Uganda) **0.01**, front-loaded (0.60, 0.90, 1.00, 1.00).

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.132 / 0.247 / 0.340 / 0.418 | 0.021 / 0.065 / 0.103 / 0.135 |
| Central African Republic | 0.018 / 0.037 / 0.056 / 0.076 | 0.003 / 0.011 / 0.020 / 0.028 |
| South Sudan | 0.011 / 0.024 / 0.036 / 0.049 | 0.002 / 0.007 / 0.013 / 0.018 |
| Rwanda | 0.009 / 0.018 / 0.027 / 0.037 | 0.001 / 0.003 / 0.005 / 0.008 |
| Republic of the Congo | 0.006 / 0.012 / 0.018 / 0.025 | 0.001 / 0.003 / 0.006 / 0.008 |
| Burundi | 0.004 / 0.009 / 0.014 / 0.019 | 0.001 / 0.002 / 0.004 / 0.006 |
| Tanzania | 0.003 / 0.006 / 0.009 / 0.012 | 0.000 / 0.001 / 0.002 / 0.004 |
| Zambia | 0.001 / 0.003 / 0.005 / 0.006 | 0.000 / 0.001 / 0.001 / 0.002 |
| Angola | 0.001 / 0.003 / 0.005 / 0.006 | 0.000 / 0.001 / 0.001 / 0.002 |
| **ANY_NEIGHBOUR** | **0.178 / 0.326 / 0.442 / 0.535** | **0.029 / 0.092 / 0.149 / 0.198** |

**How the DRC trajectory enters each neighbour's number.** Every hazard is proportional to the simulated national weekly
cases on that path, so the flat central path leaves the four-week cumulative hazard at its current-level value, the observed
low Monday lowers the +1 hazard by the same 4 % it lowers the +1 case median, and the `reacceleration` tail (0.14–0.38 of
paths) is where most of the importation mass sits; the `peak_decline` tail lowers it. Uganda is driven by Nord-Kivu + Ituri
(Beni, Mabalako, Oicha; Mutwanga/Kasindi at the crossing, now 7.9 % of national incidence; Aru and Tchomia quiet), Rwanda by
southern Nord-Kivu (Kayna silent, Lubero 2, Alimbongo 0) and Sud-Kivu (silent); South Sudan by Haut-Uélé (Pawa, Isiro, Wamba)
and northern Ituri (Aru, Mahagi 1); CAR and RoC by Nord-Ubangi's two zones, Bas-Uélé and Sud-Ubangi (silent). Uganda's numbers
decompose as: base hazard 0.114/week (0.104 at +1 → 0.365 at +4 on a flat path with the observed Monday) ⊕ 30 Oct escapees
import 0.009 → 0.02 ⊕ their local 0.005 → 0.015 ⊕ Budaka 0.006 → 0.01 ⊕ Nigeria-chain residual 0.004 → 0.01.

**What moved versus last run.** Uganda's `imported_case` falls a little (0.152 → **0.132** at +1; 0.454 → **0.418** at +4): the
lower base rate (more cases, no new event), the lower level and the observed low Monday take ~8 % off the base hazard, the
retired and faded October exposures take ~0.02 off the four-week total, and the higher proximity multiplier (belt share
4.9 % → 7.9 %) and the Budaka absconder put about half of that back. `ANY_NEIGHBOUR` imported_case at +4 is 0.535 (last run
0.575); CAR 0.083 → **0.076** (base rate and level only); South Sudan 0.060 → **0.049** (share 0.09 → 0.08 after Morobo);
every other neighbour is within ±0.004 of last run. **Drivers not assessed**: whether the two Kasindi escapees, the Wapinda
escapee or the Budaka absconder have been found (no report by the cutoff); the Budaka second sample; whether the Kelekele
dispersal reached Kasindi or Ntoroko (the attack site is west of Beni, the displacement axis east); Uganda-side contact
numbers for the Nigerian case; any Ugandan alert-test count; IOM flow monitoring for the three borders in November; any
CAR, Rwandan, Congolese, Zambian or Angolan November surveillance statement (none found); whether Bulongo and Lubiriha
actually opened.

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
| epiforecasts `p_drc_national` (confirmed-pipeline ascertainment) | 0.58 (unchanged) | 0.50 | 30 % CrI 0.525–0.637, 60 % 0.468–0.709, 90 % 0.388–0.829; cumulative infections 15,981–32,304 (90 %), 30 % 20,483–24,238 against 10,879 confirmed (build 10 Nov, data cut 6 Nov) |
| epiforecasts onset-triangle ascertainment | 0.40 (was 0.39) | 0.55 | "median modelled onset ascertainment" 30 % 0.369–0.437, 90 % 0.274–0.561 (same build; the onset fit is flagged, R-hat 2.03) |
| MoH "confirmed = one third of all cases" | 0.35 | 0.60 | AP, 13 Oct; no newer statement |
| chain visibility | 0.35 (was 0.36) | 0.60 | Africa CDC / AP (31 Oct): "about 80 % of new cases are coming from outside the chain of monitored contacts" (benchmark ≥ 95 %); contact follow-up fell 83.9 % → 69.8 % (7 Nov) → 79.7 % (9 Nov); Nord-Kivu 62.3 % on 7 Nov, Beni 65–67 %, Kayna 0 of 141, Lubero 0 of 301, Vuhovi 0 of 587, Mangala 0 of 659 (4 Nov), Tshopo 46–56 %; every monitored contact of the Kelekele centre dispersed; 63 % of the week's stated deaths were swab-positive community deaths and ~31 % of stated cases post-mortem confirmations |
| alert cascade | 0.46 (was 0.48) | 0.50 | INSP SE41: 61.2 % of validated alerts tested × ~0.75 share of true cases that raise an alert; week 45: response activities suspended 6 Nov in Beni / Mabalako, three health centres burned; 262 validated suspects printed "non investigués" on 6 Nov; Tshopo EDS 0 of 10 on 9 Nov; strikes "dans les quatre provinces" (N-0178); Nia-Nia and Kasenyi dark; Bafwasende suspended; Djugu / Fataki access restricted; Nizi and Kasenyi roads cut; Mongbwalu PoC refusals 30–43 %; the one counter-signal: samples ~580/day, up 30 % |
| CFR coherence | 0.60 (unchanged) | 0.50 | observed confirmed CFR 48.7 %, delay-corrected 47.7 % (44.4–51.2) on the un-harmonised series, structural 52.3 % (40.8–63.5), vs the HCW cohort 28 % (Uganda-run units 15–18 %) and historical BDBV 30–50 %; given death reporting ~0.8, a true CFR of 35–45 % implies rr_c ≈ 0.6–0.75 |

**Deaths** (`UR_SIGNALS_DEATHS`):

| signal | implied rr | logit sd | rests on |
|---|---|---|---|
| epiforecasts `death_ascertainment` | 0.90 (was 0.89) | 0.45 | 30 % 0.881–0.917, 90 % 0.793–0.954 (build 10 Nov, data cut 6 Nov, fitted on the un-harmonised series now that `observations.toml` skips 30 Oct; the +314 are pending reports, not never-reported, so they do not move this signal) |
| community-death capture | 0.64 (was 0.66) | 0.50 | WHO DON 625: 335 of 512 deaths since 21 Oct (65 %) community deaths; 119 of the week's 190 stated deaths swab-positive community deaths; Ituri EDS 59–83 % done, 23 swab failures on 9 Nov (18 %), Bunia 13 of 28 postponed; Nord-Kivu 16–28 EDS postponed daily, EDS teams attacked at Beni; Tshopo 0 of 10 on 9 Nov; Bas-Uélé 0 (reticence); Mambasa 18 community-death alerts pending; the Nord-Kivu provincial ledger 1,649 (5 Nov) and 1,738 (10 Nov) deaths vs INSP 1,488 at 8 Nov (+210–250; CFR 60 % vs 55 %); Mandima's ledger > 300 vs INSP 299; an unswabbed or un-alerted community death is never counted (DRC reports zero probable deaths) |
| CFR coherence | 0.68 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ≈ 0.5 and true CFR 35–45 % |

Signals that could **not** be assessed: any serosurvey; health-service utilisation after June; the share of suspected cases
never tested after the SE41 window; deaths still pending among recent cases (handled by the lag mix in Numbers, not here);
the composition of the Nord-Kivu provincial surplus (+100–160 cases, +210–250 deaths: probable deaths counted provincially,
confirmed deaths awaiting national entry, or double counts) and of the 493 unallocated Ituri CTE deaths; the fate of the
~180 dispersed Kelekele patients; the Bankoko cluster's test status; Nord-Ubangi's laboratory line.

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.310 | 0.402 | **0.469** | 0.540 | 0.637 |
| cases | underreporting_rate | 0.363 | 0.460 | **0.531** | 0.598 | 0.690 |
| cases | underreporting_factor | 1.57 | 1.85 | **2.13** | 2.49 | 3.22 |
| deaths | reporting_rate | 0.637 | 0.730 | **0.786** | 0.833 | 0.886 |
| deaths | underreporting_rate | 0.114 | 0.167 | **0.214** | 0.270 | 0.363 |
| deaths | underreporting_factor | 1.13 | 1.20 | **1.27** | 1.37 | 1.57 |

Posterior logit mean/sd: cases −0.120 / 0.413; deaths +1.301 / 0.456 (computed from the signal tables above by
`reporting_rate_draws`).

**Reading and reconciliation.** The case rate moves 0.475 → **0.469**: the model's two ascertainment signals are essentially unchanged on fresh data (p_drc 0.58, onset 0.39 → 0.40) and the chain-visibility and alert-cascade
signals pull down for the follow-up collapse, the suspended activities and the strikes. Death reporting moves 0.783 →
**0.786**: the model's death ascertainment edged up (0.89 → 0.90) while the community-death channel pulls down (Tshopo's EDS
pillar collapsed, more swab failures in Ituri, the provincial ledgers further above the national one). Implied true burden at
the anchor: 10,990 / 0.469 ≈ **23,400 infections** (inside the model's 30 % CrI 20,483–24,238 at the 6 Nov cut) and 5,354 /
0.786 ≈ **6,810 deaths**, an **implied true CFR of 29.1 %** — at the low end of the historical BDBV range (30 % in 2007, 50 % in 2012)
and consistent with the health-worker cohort's 28 %. If the harmonisation is real, 314 further confirmed deaths exist and are
pending; they belong to late reporting (§8, §9.3), and on their arrival the *reported* death count rises without the true count
changing — i.e. the death reporting rate as nowcast here (ever reported ÷ true) already counts them as eventually reported.
The same holds for whichever part of the Nord-Kivu provincial surplus consists of confirmed deaths awaiting national entry.

---

## 8. Late reporting (recent-week backfill, cohort = week 45 by onset / by date of death)

### 8.1 Method

`simulate_late` draws, for each of 40,000 scenarios, a delay distribution and simulates a cohort of 400 *eventually
reported* events whose occurrence dates are uniform over the seven days of the week; it then computes the share reported
by the week's end and by 7, 14, 21, 28 days after it. `unreported_this_week` = 1 − share reported by day 0;
`late_report_fraction_+k` = share arriving during week +k; `still_unreported_+k` = share not yet reported at the end of week
+k. On every scenario `unreported_this_week = Σ late_+k + still_+4` and `still_+k = unreported_this_week − Σ_{j≤k} late_+j`
hold exactly; the CSV quantiles are taken across scenarios, so the identities hold only approximately for the medians (the
script prints the gap: +0.011 for cases, +0.007 for deaths). Never-reported cases are excluded by construction — they belong
to §7.

Delay for **cases** (onset → confirmed report), all named parameters:

- Fast component: Gamma with mean `LR_CASE_DELAY_MEAN = 7.0` days (unchanged; scenario-varied by `exp(N(0, 0.15))`) and shape
  `LR_CASE_DELAY_SHAPE = 2.2`. Rests on the published model's estimate of the **share of eventual reports within 7 days of
  onset, 30 % 0.543–0.559, 90 % 0.519–0.586 (build 10 Nov, data cut 6 Nov)**, and its report-to-laboratory-receipt delay; the mixture below reproduces a 7-day share of ~0.54.
- Backlog component: with scenario probability `LR_CASE_BACKLOG_P = 0.12` (was 0.10; varied ×`exp(N(0, 0.5))`) the delay is
  instead Gamma(2, mean `LR_CASE_BACKLOG_MEAN = 21` days): retrospective investigation of community clusters and data
  harmonisation — the response's activities suspended on 6 Nov in Beni / Mabalako and the 41-case Saturday (confirmations of
  week-45 onsets deferred, not lost), the ~180 dispersed Kelekele patients and contacts (those found later are confirmed late,
  often post mortem), Oicha's six fugitives, Mandima's escapees, the Butembo / Katwa / Musienene strike from 12 Nov (sampling
  at the transit centres stops), the Kasenyi and Nia-Nia strikes, Bafwasende's suspended response, the Nizi / Kasenyi roads
  cut, N-0172 never published, N-0178's copy-forwarded laboratory section, Mambasa's 18 pending community-death alerts, the
  Nord-Kivu provincial ledger 100–160 cases above the national table. Late confirmations enter the INSP series as *new* cases
  on the entry date, so they never revise the truncated week — the right-truncation is invisible on the report-date basis and
  must be read on the onset basis, which is what this block does.

Delay for **deaths** (death → confirmed-death report): fast Gamma mean `LR_DEATH_DELAY_MEAN = 3.3` (×`exp(N(0, 0.20))`),
shape 1.6; backlog p = **0.12** (was 0.10), mean 21 days. In-care deaths of confirmed cases (37 % of deaths this week) are
reported the next day; community deaths are confirmed by post-mortem swab in 1–4 days, with the EDS tables' postponed
burials (Nord-Kivu 16–28 every day, Ituri 6–20 postponed and 4–23 swab failures/day, Tshopo 10 of 10 failed on 9 Nov,
Mambasa 18 pending) as the visible queue. The backlog share rises because the queue lengthened and because the Ituri
harmonisation showed that confirmed deaths in CTEs can sit for weeks "en cours de ventilation" (493 still unallocated) before
entering a zone's table; those are deaths of earlier cohorts, but the channel that produced them is open to the week-45
cohort too. Deaths remain **faster** than cases (7-day share 0.85): a death is an event with a swab, an onset is a date
recalled at investigation.

Signals not assessed: INSP's onset-basis curve carries no cumulative *n*, so the level of the onset triangle cannot be
measured from the primary source; the 14/21/28-day shares are not published by the model (only the 7-day share), so the tail
shape is this run's; a Nord-Kivu stoppage inside the +1 week (the Butembo strike) would shift confirmations into +2 without
changing the cohort's eventual total; whether the Kelekele dispersal's confirmations are deferred or lost.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.680 | 0.735 | **0.770** | 0.802 | 0.845 |
| cases | late_report_fraction | +1 | 0.413 | 0.455 | **0.482** | 0.505 | 0.537 |
| cases | late_report_fraction | +2 | 0.113 | 0.152 | **0.180** | 0.208 | 0.245 |
| cases | late_report_fraction | +3 | 0.023 | 0.040 | **0.052** | 0.070 | 0.098 |
| cases | late_report_fraction | +4 | 0.007 | 0.015 | **0.020** | 0.030 | 0.047 |
| cases | still_unreported_fraction | +1 | 0.175 | 0.235 | **0.282** | 0.335 | 0.412 |
| cases | still_unreported_fraction | +2 | 0.050 | 0.078 | **0.103** | 0.132 | 0.188 |
| cases | still_unreported_fraction | +3 | 0.020 | 0.032 | **0.047** | 0.065 | 0.100 |
| cases | still_unreported_fraction | +4 | 0.007 | 0.017 | **0.025** | 0.037 | 0.060 |
| deaths | unreported_this_week | 0 | 0.392 | 0.460 | **0.510** | 0.560 | 0.635 |
| deaths | late_report_fraction | +1 | 0.300 | 0.348 | **0.383** | 0.415 | 0.457 |
| deaths | late_report_fraction | +2 | 0.023 | 0.040 | **0.055** | 0.075 | 0.108 |
| deaths | late_report_fraction | +3 | 0.007 | 0.015 | **0.025** | 0.035 | 0.055 |
| deaths | late_report_fraction | +4 | 0.003 | 0.010 | **0.015** | 0.022 | 0.037 |
| deaths | still_unreported_fraction | +1 | 0.057 | 0.090 | **0.120** | 0.160 | 0.235 |
| deaths | still_unreported_fraction | +2 | 0.025 | 0.045 | **0.062** | 0.090 | 0.142 |
| deaths | still_unreported_fraction | +3 | 0.012 | 0.027 | **0.040** | 0.057 | 0.093 |
| deaths | still_unreported_fraction | +4 | 0.007 | 0.015 | **0.025** | 0.035 | 0.057 |

**Reading.** Three-quarters of the week-45 onset cohort's eventual confirmed reports had not been made by Sunday 8 Nov —
because with a mean onset-to-confirmation delay of ~7 days an onset on the Thursday of the week has roughly a one-in-four
chance of being confirmed by Sunday and an onset on the Sunday almost none. Just under half the cohort arrives during the +1
week, another 18 % in +2; 2.5 % arrives after four weeks (the backlog component, up from 2.2 %). Deaths are far less truncated
(51 % unreported at week end, 12 % after one more week; the larger death backlog raises `unreported_this_week` 0.500 → 0.510
and the +4 tail 2.0 % → 2.5 %). The right-truncation magnitude is large in fraction terms but modest in *count* terms for the
report-date series the Numbers block forecasts, because the report-date series is by construction complete (see §9.4).

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points
Same 40,000 paths. The regime probabilities in §5 are the shares of paths whose *new* reported cases (deaths) at the end of
+k fall in each regime zone; the median is never classified alone. Check: at +1 the median case path (443) has
r = log(443 / 462.2) = −0.042, inside the ±0.15 band, and `continued_trend` (0.59) is indeed the largest component; the 0.27 /
0.14 tail split is the observed Monday's doing (one seventh of the week is known to be low); at +4 the median (463) has r =
+0.002, still inside the band, but `continued_trend` is only 0.17 because the band holds the median and little else once the
random walk has compounded — the two tails (0.37 / 0.38) are the distribution's spread, not a directional call. For deaths the
mixture median at +1 (228) has r = −0.014, inside the band, while the organic median (224) has r = −0.032; the
`reacceleration` component (0.22) is the organic upper tail (~0.16) plus the 0.07 revision mass, and the `plateau` component
at +2…+4 (0.06–0.13) is the revision's excursion netting back — both are what the Numbers distribution says about the reported
series, which is what the regimes are defined on.

### 9.2 Numbers ↔ Underreporting
The Numbers block forecasts *reported* counts under **stable ascertainment** over the four weeks for cases: no trend is
imposed on the reporting rate and none is in the data (sample volume rose 440 → 580/day without positivity falling as a
trend, alert volume is flat at 3,200–4,700/day, contact follow-up fell to 69.8 % and came back to 79.7 % within two days; the
detection-raising and detection-suppressing events of §2.5 are of the size of the shock mixture, not of a trend, and the two
that could become trends — the Butembo strike from 12 Nov and the Kelekele dispersal surfacing — point in opposite
directions). For deaths, ascertainment is stable on the organic path, and the one *change in reporting over the window*
that is known — the pending +314 — is carried explicitly by the revision mixture rather than by a trend. The organic
death-to-case ratio in Numbers (0.505) is the *reported* ratio, consistent with the ascertainment pair: true CFR × rr_d / rr_c
= 0.291 × 0.786 / 0.469 = 0.488 — the reported cumulative ratio (48.7 %) is reproduced from the underreporting pair (the two
blocks were built to agree on this identity); the weekly path ratio sits 2 points above it because the four-week window
includes the 0.57 week. If the revision lands, the reported cumulative CFR steps to ~50–51 % with no change in the true CFR:
it is a change in death *capture* (late allocation of confirmed in-care deaths), exactly the community-death / CTE channel in
§7 and §8, not in lethality.

### 9.3 Late reporting ↔ Underreporting
The two partition the cohort's missing reports: §7 covers reports that never arrive (53 % of true cases, 21 % of true
deaths at the median), §8 the delay among the 47 % / 79 % that do. Implied share of the week-45 cohort's **true** cases
reported by +k, `reporting_rate × (1 − still_unreported_+k)` at the medians (printed by the script): **0.34 / 0.42 / 0.45 /
0.46** (cases); **0.69 / 0.74 / 0.75 / 0.77** (deaths). Plausible: by a month after the week the reported count of that week's
onsets is essentially its permanent value, a little under half of the true onsets; the deaths of that week are ~three-quarters
counted within a week. The +314 harmonised deaths and whichever part of the Nord-Kivu provincial surplus is confirmed deaths
awaiting national entry are the same partition applied to earlier cohorts: confirmed deaths that exist in CTE or provincial
registers, i.e. inside the "ever reported" 79 %, whose national entry is delayed — late reporting, not underreporting.

### 9.4 Late reporting ↔ Numbers
The Numbers block is on the report-date basis, on which INSP's cumulative is complete every day (silent subtractions of
12 and 21 Oct, a silent +3 on 28 Oct, a +314 that lived for one report and a never-published 2 Nov are all inside the shock
and revision mixtures). Backfill of week-45 onsets shows up in Numbers as *new* reports in the +1 and +2 weeks: at the medians,
0.48 × (eventual week-45 onset reports) arrives in +1, i.e. roughly half of the 443 forecast for +1 is late confirmation of
week-45 onsets — which is why the +1 week's reported count is largely determined by onsets that have already happened, and
why the observed Monday (52) carries information about the whole week. The −3 % week and the low Monday are read in this
light: the suspended activities of 6 Nov and the 41-case Saturday mean some confirmations of late-week onsets are simply not
yet in the table and arrive in +1 or +2 — the level blend (0.7 / 0.3) and the symmetric shock carry that; the backlog
assumption (12 % of cases and deaths confirmed > 2 weeks after the event) is the same one that motivates the reporting-shock
mixture in Numbers (`P_SHOCK = 0.18`), and the death-backlog channel is the same one that produced the +314.

### 9.5 Spillover ↔ the rest
Same anchor (8 Nov), same paths, same hotspot read: Ituri 48 % / Nord-Kivu 44 % of the last two weeks' incidence, both inside
the plateau with the engine in the Beni–Mandima–Mambasa–Mutwanga axis (62 % of the week) and Bunia, Katwa, Butembo easing;
Mutwanga/Kasindi at the crossing (7.9 % of national incidence, two escapees unaccounted for) is what the raised proximity
multiplier carries into Uganda's hazard; Aru's and Tchomia's second silent week and Morobo's yellow-fever result lower South
Sudan; Nord-Ubangi's two zones (9 cases) and the Wapinda escapee hold CAR; Lubero (2) the nearest focus to the Rwanda corridor,
Kayna and Alimbongo silent. The flat central path leaves every neighbour's four-week hazard near its current-level value; the
observed low Monday lowers every +1 hazard by ~4 %; the `reacceleration` tail of §5 is where the importation mass
concentrates. Uganda's local_transmission (0.14 at +4) sits below its imported_case (0.42) by the factor ONWARD_P × lag
structure plus the realised exposures, and ANY local (0.20) < ANY imported (0.54). The death-revision mixture does not enter
Spillover (hazards scale with cases).

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** 16 rows; header exact; all 19 quantile columns non-decreasing within every row; non-negative integers;
  cumulative ≥ anchor at every quantile and non-decreasing across horizons; `+1` cumulative = anchor + `+1` new at every
  quantile (10,990 + 329 = 11,319 … 10,990 + 598 = 11,588; 5,354 + 165 = 5,519 … 5,354 + 505 = 5,859).
- **Turning points** 40 rows; `continued_trend + any_substantial_change = 1` and
  `any_substantial_change = plateau + peak_decline + reacceleration` exactly at every metric × horizon; regimes derived from
  the Numbers paths; non-monotone across horizons where the paths say so.
- **Spillover** 80 rows; non-decreasing in k; `local ≤ imported` everywhere; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at every
  event × horizon on the rounded values (e.g. imported +4: max 0.418 ≤ 0.535 ≤ 0.648).
- **Underreporting** 6 rows; each quantity's quantiles ordered; `underreporting_rate` = 1 − flipped `reporting_rate` and
  `underreporting_factor` = 1 / flipped `reporting_rate` within rounding; `reporting_rate` ∈ (0, 1].
- **Late reporting** 18 rows; fractions ∈ [0, 1]; `still_unreported` non-increasing in k and ≤ `unreported_this_week` at
  every quantile; identities exact on every scenario, median gaps +0.011 / +0.007.
- Shared frame: `forecast_date` 2026-11-11, `anchor_date` 2026-11-08, `days_from_anchor` 7/14/21/28, horizon dates
  identical across the four horizon-bearing CSVs; `current_week_ending` 2026-11-08; `country` = `DRC`,
  `source_countries` = `DRC`. `python3 scripts/validate_forecasts.py` (the repository's validator for the runs to
  2026-09-22) still passes for those nine runs.

---

## 11. Limitations

1. **The death series still has a pending +314 revision of uncertain status**, now carried at 7 → 21 %: if INSP re-applies
   it in +1 the realised new deaths (~540) sit at this run's hi90, if it never re-applies the death medians are ~4 high at +1
   and the 90 % upper bounds are too wide. A re-done exercise could land at a different size or touch cases (not modelled).
2. **A second reconciliation risk is not modelled as a step**: the Nord-Kivu provincial ledger runs 100–160 cases and
   210–250 deaths above the national table and the gap widened this week; a national adoption would be a one-week step of
   that size (deaths especially) with no precedent in the INSP series. It is inside the symmetric shock mixture only.
3. **Eight weeks of plateau with two small declines.** The series has reverted from every apparent trend this quarter, so
   `SHRINK_TREND = 0.5`, `G_LONGRUN = 0`, an eight-week trend window and a ±15 % band that holds 0.59 at +1; if the government's
   "recul" reading is right and the Butembo strike removes care without removing detection, the central path is ~5 % high by
   +2 and ~10 % by +4; if the Kelekele dispersal seeds Beni and Madiwe, it is low by the same amounts — both inside the 50 %
   band at +2 and at its edge by +4.
4. **The anchor week contains a stoppage day (41) and a never-published day (74 implied)**; the observed Monday (52) that
   enters +1 may itself be a low day of a lumpy week (positivity 9.3 % on 557 samples). The level blend, the symmetric shock
   and the NB noise on the remaining six days are the hedge, not a directional call.
5. **The +1 and +2 windows carry more named one-off events than any week since September** (the Butembo / Katwa / Musienene
   strike from 12 Nov, the suspended Beni / Mabalako activities, Kasenyi, Nia-Nia, Bas-Uélé and Tshopo, Djugu's access, the
   dispersed patients and contacts, the provincial ledgers) whose net sign on *reported* counts is not known; `P_SHOCK = 0.18`
   is symmetric by design.
6. **Nord-Kivu is at 91–95 % bed occupancy** with 155–233 confirmed patients outside standardised structures, its vaccine stock
   exhausted, contacts 62–77 % followed and ~180 patients and their contacts dispersed by an attack: the one province where a
   step change upward would not be an artefact.
7. **No serosurvey.** Every underreporting signal is surveillance-derived and shares blind spots; `UR_EXTRA_SD` is the
   acknowledgement, not a measurement. The published model's ascertainment is refreshed (data to 6 Nov) but is itself a model output with a flagged onset fit (R-hat 2.03).
8. **The onset triangle's level is not measurable** from INSP; the late-reporting shape beyond 7 days is this run's.
9. **Spillover rests on a base rate** from one prior outbreak and 1.9 weighted export events whose weights have not moved
   this week for lack of new evidence; the proximity multipliers are judgmental (Uganda's rises to 1.4 on a belt share of
   7.9 %); Uganda has published no alert or contact counts, so its clean sheet is attested by its ministers, WHO, ECDC and US
   CDC rather than evidenced; the Budaka absconder's second sample is unknown. Kenya and Nigeria are outside the neighbour
   set, so their clusters enter only through the base rate and the Uganda residual; the UK medevac is excluded by definition.
10. **Structural**: the late-reporting block and the underreporting block are linked only through the reconciliation in
    §9.3; the "recoverable" cohort is defined as eventually-reported, so `still_unreported_+4` is a pure delay tail (2.5 %).

---

## 12. Summary

Anchor Sunday 8 Nov 2026: **10,990 confirmed cases / 5,354 confirmed deaths** (INSP N-0178, uploaded 10 Nov, verified from the
PDF and reproduced by ECDC on 10 Nov). Week 45 printed 458 / 228, the eighth week of a volatile plateau (383–508) and its
second small decline, in a week in which N-0172 was never published, an ADF attack on Cantine / Kelekele (5–6 Nov) emptied an
observation centre of ~180 patients and every monitored contact, three Mabalako health centres burned, the response's
activities of 6 Nov were suspended and Saturday printed 41; Beni (103), Mandima (79), Mutwanga (35) and Mambasa (30) rose
while Bunia, Katwa and Butembo eased, and the Minister declared Nord-Kivu the main focus of new notifications. The +314 Ituri
death harmonisation was not re-applied in nine further reports and INSP's own weekly product ignores it, so its re-entry risk
is cut to 7–21 %; Monday 9 Nov (+52 / +33) is observed and enters the +1 week as data. INSP's own zone Rt's (Beni 1.16, Mandima
1.08, Mutwanga 1.76) and the published model (Rt 1.00–1.13 on data to 6 Nov, Nord-Kivu P(R > 1) 71 %, but a case stream whose last one-week forecast missed high) sit against two sub-noise declines and an official "recul"
reading, so the central path is flat: +1 median 443 new cases (90 % 329–598), four-week cumulative median 12,841
(12,153–14,066); deaths 228 at +1 (organic 224 plus a 7 % chance of the +314 step; 90 % 165–505) and 6,351 cumulative at +4
(5,984–6,961). The turning-point block, read off the same 40,000 paths, gives the case plateau 0.59 at +1 with a 0.27 / 0.14
tail split that is the observed low Monday's doing, and by +4 a three-way split (0.17 persists, 0.37 breaks down, 0.38 breaks
up); for deaths 0.53 / 0.25 / 0.22 at +1. Spillover raises Uganda's proximity multiplier on a border-belt share that rose to
7.9 % (Mutwanga's record 35, two Kasindi escapees unaccounted for), retires and fades the October exposures, adds a Budaka
absconder and lowers South Sudan after Morobo's samples resolved as yellow fever: ANY_NEIGHBOUR imported case 0.18 → 0.54
across the four weeks, Uganda 0.13 → 0.42, CAR 0.08 and South Sudan 0.05 at +4, every other neighbour ≤ 0.04; no neighbour
reported a confirmed case this week (the only new country, the UK, received a medevacked doctor). Case reporting is nowcast at
0.47 and death reporting at 0.79 (implied true CFR 29.1 %), and 77 % of week 45's eventually-reported cases (51 % of deaths)
were still unreported at the anchor, almost all arriving within two weeks. The five deliverables share one anchor, one path
set and one ascertainment pair, and every identity between them is checked in code.
