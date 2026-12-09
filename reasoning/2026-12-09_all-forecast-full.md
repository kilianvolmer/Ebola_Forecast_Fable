# BDBV 2026 DRC outbreak — full forecast, run 2026-12-09

**`forecast_date` 2026-12-09 (Wednesday, ISO week 50) · `anchor_date` 2026-12-06 (Sunday, end of epi week 49) ·
`current_week_ending` 2026-12-06 · horizons +1…+4 = 2026-12-13, 12-20, 12-27, 2027-01-03 (`days_from_anchor` 7, 14, 21, 28) ·
`country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central African
Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Twentieth weekly run of this series (previous runs are indexed in `forecasts/all/METHODS.md`). All five CSVs are produced
by **`reasoning/code/forecast_2026-12-09.py`** (numpy only, fixed seed 20261209, 40,000 Monte-Carlo paths);
`python3 reasoning/code/forecast_2026-12-09.py --check` rebuilds them byte for byte and runs the structural self-checks.
Every number in the CSVs is traceable to a `DATA` row or a named parameter in the `P = dict(...)` block of that script; this
document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-09_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-09_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-09_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-09_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-09_full.csv` | 18 |

---

## 0. Headline

**Twelfth week of the plateau in cases; a record week of deaths; an official data-reconciliation exercise announced.**
Weekly-new confirmed cases: 475 (wk38) → 383 → 487 → 463 → 486 → 508 → 472 → 458 → 442 → 454 → 480 → **474** (wk49,
−1.3 %); confirmed deaths 222 → 192 → 224 → 233 → 221 → 285 → 239 → 228 → 239 → 239 → 250 → **302** (+21 %, the
outbreak's highest week; 52 on Sunday 6 Dec is the highest day of the series). The anchor Sunday is an observed SitRep:
**12,840 confirmed cases / 6,384 confirmed deaths at 6 Dec** (INSP N-0206, uploaded 8 Dec 15:59 UTC). Every SitRep of the
week was published (N-0200…N-0206; N-0172 of 2 Nov is still the only gap in the series), the seven stated 24-hour case
counts (60, 58, 66, 67, 51, 90, 82) sum exactly to the Sunday-to-Sunday difference, the stated deaths (40, 40, 47, 49, 31,
43, 52 = 302) equal the cumulative step, and every daily step reconciles nationally, per province and per health zone.
**No day of the +1 week is observed**: N-0207 (Mon 7 Dec) was not uploaded at the cutoff. The +314 Ituri death
harmonisation was not re-applied in thirty-seven reports and the 493 "à ventiler" deaths are unchanged — **but N-0206
announces that "un travail sur l'harmonisation et la conciliation des données est en cours … entre le pilier Gestion des
Données et les provinces de l'Ituri et de Tshopo", with a validation meeting to be held**: the first official notice of a
reconciliation since the reverted +314.

**Nord-Kivu now carries the epidemic.** Nord-Kivu 255 → **271** (57 % of the week, 59.8 % on 6 Dec; Beni 113 → **133** at
20–25 a day and a 65.8 % cumulative CFR, Mutwanga 22 → **36**, Oicha 26 → 30, Musienene 14 → 17, Katwa 16 → 15, Mabalako
27 → 11, Masereka 4 → 8), Ituri 185 → **187** (Bunia 53 → 37, Mandima 43 → 37, Rwampara 24 → 34, Mangala 3 → 20 with 14
in one day, Mambasa 10 → 18, Nizi 11 → 12, Mongbwalu 9 → 12, Lita 17 → 7), Haut-Uélé 30 → **15** (Watsa 8), Tshopo 10 →
**1**. No new zone (69/178). Contact follow-up ended the week at **75.0 %** (Nord-Kivu 66.4 %) after an Ituri list
clean-up from 17,568 to 9,530 contacts. Outside the SitReps: WHO (6 and 8 Dec) says fighting along RN27 has "almost
completely cut off seven health zones" of Ituri for ~2 weeks — in Nizi 80 % of the population displaced, 18 of 20
facilities closed, no samples reaching the lab, safe burials suspended, > 1,000 contacts lost — evacuated 31 staff, and
"expects a surge in these areas that had previously come under control"; two WHO-contracted drivers were among ≥ 17
civilians killed by the ADF at Lukaya (Mambasa) on 5 Dec; the CRP attacked Likida north of Bunia on 7 Dec; **the US State
Department stopped funding risk allowances for ~2,000 DRC government-employed responders for work after 6 Dec** (Reuters,
8 Dec) on top of two months of bonus arrears, a pay protest that paralysed the Beni health-zone office on 30 Nov and a
strike at the Masereka treatment centre; Africa CDC (3–4 Dec) counts only ~27 % of expected contacts identified and 89 % of
new cases off contact lists; the published model (build 8 Dec, data to 4 Dec) moved its Rt up to 0.98–1.12 (30 % CrI) and
forecasts 556 (410–750) for the week to 11 Dec, after over-predicting last week by 50 %. No neighbour reported a confirmed
or suspected case; Nigeria declared its outbreak over on 7 Dec; Kenya's countdown runs to 23 Dec.

**The previous run (2026-12-02) called the cases on the nose and under-called the deaths by 18 %**: +1 median 470 new
cases against **474** realised (ratio 1.009; 50 % band 411–536), deaths 247 against **302** (ratio 1.22; outside the 50 %
band 212–287, inside the 80 % band 186–334); cumulative 12,836 vs 12,840 and 6,329 vs 6,384; the case turning-point call
realised (`continued_trend`, given 0.56; r = +0.004) but the death call did not (r = +0.20 → `reacceleration`, given
0.25); the revision did not land (given 0.03); no neighbour reported a confirmed case (ANY_NEIGHBOUR imported 0.15 at +1).
§3 scores it and §4.1 states what changes: the trend window grows with the plateau (`TREND_WEEKS` 11 → 12), the long-run
attractor **stays at 0** (the two rises ended with a −1.3 % step), the reporting-shock mixture is **widened** (0.20 →
0.25, sd 0.22 → 0.25) for the funding halt / strike risk and the cut-off Ituri belt, the death-to-case ratio is now a
**recency-weighted** mean (0.583 against the plain four-week 0.558) with a wider sd, and the death-revision mixture is
**raised** (0.03 → **0.10** at +1; 0.10 → 0.28 at +4) for the announced reconciliation; Spillover raises Uganda's
proximity multiplier 1.3 → 1.4 on a border-belt share that rose 5.4 % → 7.8 % (Mutwanga 36) and lowers CAR's 1.2 → 1.1;
Underreporting reads the model's updated `p_drc_national` (0.56) and moves the chain-visibility, alert-cascade and
community-death signals down a notch; Late reporting raises the backlog shares 0.14 → 0.17 for the Ituri analysis backlog
and the cut-off zones.

**Central path**: +1 median **474** new cases (90 % 329–674; the whole week simulated), then 475, 475, 473; deaths **282**
at +1 (organic median 273, the mixture adding the 10 % revision mass; 90 % 191–595), four-week cumulative median
**14,763** cases (14,031–16,045) and **7,593** deaths (7,133–8,326). Turning points (plateau regime, ±15 % band):
continued plateau 0.54 at +1 falling to 0.15 at +4, `peak_decline` 0.24 → 0.38, `reacceleration` 0.22 → 0.38; for deaths
0.44 / 0.29 / 0.27 at +1. Spillover: `ANY_NEIGHBOUR` imported case 0.15 → 0.47 across +1…+4, Uganda 0.10 → 0.35, South
Sudan 0.06 and CAR 0.05 at +4, every other neighbour ≤ 0.04. Case reporting is nowcast at **0.45** (90 % 0.29–0.61), death
reporting at **0.73** (0.56–0.85); 78 % of week 49's eventually-reported cases (54 % of deaths) were still unreported at
the anchor, almost all arriving within two weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (retrieved 2026-12-09 00:06–01:35 UTC, i.e. at or before the information cutoff).

### 1.1 Primary: INSP daily situation reports (national MoH / Institut National de Santé Publique)

| SitRep | reporting date | uploaded (UTC, WordPress media API `date_gmt`) | URL |
|---|---|---|---|
| N-0199 (previous anchor) | 2026-11-29 | 2026-11-30 18:53 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N199_29-11-2026_corrige_VF.pdf |
| N-0200 | 2026-11-30 | 2026-12-02 08:12 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N200_30-11-2026_corrige_VF.pdf |
| N-0201 | 2026-12-01 | 2026-12-03 06:47 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N201_01-12-2026_PEC_corrigee_VF.pdf |
| N-0202 | 2026-12-02 | 2026-12-04 10:51 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N202_02-12-2026_corrige_sources-1.pdf |
| N-0203 | 2026-12-03 | 2026-12-05 10:32 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N203_03-12-2026_corrige.pdf |
| N-0204 | 2026-12-04 | 2026-12-05 19:34 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N204_04-12-2026_corrige_VF.pdf |
| N-0205 | 2026-12-05 | 2026-12-07 08:56 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N205_05-12-2026_corrige_VF.pdf |
| **N-0206** | **2026-12-06** | **2026-12-08 15:59** (newest asset on insp.cd at the cutoff; md5 fac64df57cad2faee04a6068ae9e75b3; new 11-page template with a "défi majeur" per pillar) | https://insp.cd/wp-content/uploads/2026/12/SitRep_N206_06-12-2026_VF-1.pdf |
| N-0207 | 2026-12-07 | **not uploaded** at the cutoff (seven file-name variants under /2026/12/ 404; the post page 404; the media and posts APIs list N-0206 as the newest item; the ebola-tracker mirror's `SITREP_MVE_207.pdf` 404) | — |
| N-0208 | 2026-12-08 | **not uploaded** (same probes) | — |
| INSP weekly table SE47 (CNC meeting 2 Dec; week 22–28 Nov) | 2026-11-28 | 2026-12-07 08:52 | https://insp.cd/wp-content/uploads/2026/12/Repartition_hebdomadaire_des_cas_deces_letalite_SE47_2026.pdf |
| INSP weekly tables SE48 / SE49 | — | **not published** (404 under /2026/11/ and /2026/12/) | — |

The media API (`https://insp.cd/wp-json/wp/v2/media?per_page=40&orderby=date&order=desc&media_type=application`, queried
9 Dec 00:12 UTC) and the posts API list N-0206 as the newest item (post https://insp.cd/sitrep-n206-mve-bdbv-06-12-2026/,
2026-12-08T16:01). Publication lag this week was 1.5–2.5 days after the reporting date. Each PDF was downloaded and
text-extracted (`pdftotext -layout`); the headline box, Tableau 1 (province), Tableau 2 (province × health zone), Tableau 3
(alerts), Tableau 4 (contacts), the laboratory, EDS, case-management, PoE / PoC and vaccination sections and the
"Défis" boxes were read, and every daily delta reconciles with the SitRep's own stated 24-hour count nationally, per
province and per zone (§2.1). Headline box = Tableau 1 total = Tableau 2 total on every day.

Earlier days in the `DATA` block (30 Aug – 29 Nov, N-0108…N-0199) are carried from the previous runs' primary-sourced
tables. 29 Nov – 4 Dec are reproduced identically, day by day, by the epiforecasts `observations.toml` (`as_of_date`
2026-12-04; its national streams are sourced from the INRB-UMIE `BDBV2026-Data` transcription of the INSP SitReps) and
29 Nov – 5 Dec by the INRB-UMIE build of 8 Dec 18:07 UTC; 30 Nov by UKHSA (week 48 page, 3 Dec: 12,426 / 6,122); 1 Dec by
ECDC's 3 Dec update (12,484 / 6,162); 2 Dec by WHO DON 632 (12,550 / 6,209); 4 Dec by US CDC (12,668 / 6,289); 6 Dec by US
CDC's 8 Dec summary (12,840 / 6,384). A second, independent download of N-0205 and N-0206 from the ebola-tracker.org
mirror (https://ebola-tracker.org/reports/SITREP_MVE_206.pdf) was byte-identical (md5).

### 1.2 Cross-validation, modelling inputs and context

| source | published | data cut | URL |
|---|---|---|---|
| **WHO Disease Outbreak News 632** (DRC **12,550 / 6,209 at 2 Dec**, CFR 49.5 %, 3,512 recovered, 1,194 in isolation; 937 cases / 531 deaths since DON 630 of 20 Nov; active transmission in 44 of 69 zones; one new zone, Kibirizi; last 21 days: Nord-Kivu 671 cases and "57.4 % of newly reported deaths", Ituri 576, Haut-Uélé 85, Tshopo 21; Beni + Bunia 33 % of 21-day cases; contacts "between 79 and 84 % in the last eight weeks … lowest in Nord Kivu", 21-day average 81 %; Tumaini > 350 enrolled, ChAdOx1 BDBV entered 30 Nov, PARTNERS > 1,100 enrolled; constraints "delayed payment of field workers, insufficient mobility, poor network connectivity, insecurity and community resistance"; risk very high DRC, high Kenya / Nigeria; "no evidence of sustained transmission beyond the country") | 2026-12-04 | 12-02 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON632 |
| **WHO AFRO Weekly External Situation Report 29** (data to 29 Nov; DRC 480 / 250 in week 48 "compared with 454 cases and 241 deaths in week 47"; 7-day average 69/day on 29 Nov, "no downward trend over the last eight weeks"; 21-day cases 1,376 vs 1,445 (−4.8 %), "confined to Ituri (−12 %) and Tshopo", Nord-Kivu 651 > Ituri 611 for the first 21-day period; by onset week 295–430 since mid-September, weeks 46–48 "still incomplete" (onset-to-report **median 5 d, 90th percentile 14 d**); 44 of 69 zones active, 25 silent; weekly deaths 220–290 since mid-October; **community deaths 63 % (157 / 250)** after 66 %; "about one confirmed case in three is still identified only after death"; outcome-based CFR 64.0 %; 411 HCW cases / 66 deaths (DHIS2); alerts 4,138/day, 10.9 % validated, **49.5 % of suspects isolated within 24 h**; contacts seen **79.1 %** (NK 73.2 %); 75 + 11 confirmed cases ever detected at PoE / PoC; lab 4,167 samples / 17.7 % positive, **post-mortem swabs 21.9 %**; safe burials 90.0 % (target 94.6 %), refusals 63 → 83; ≈ 35,000 Ervebo doses; ≥ 94 attacks on health care; "Transmission remains at a high level and edged up during the week … The response is still not reaching the performance required to interrupt transmission") | 2026-12-07 (ReliefWeb) | 11-29 | https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-virus-disease-outbreak-drc-kenya-nigeria-weekly-external-situation-report-29-data-29-november · PDF https://iris.who.int/bitstreams/724b2c0a-50d7-4d1c-99cc-51f2fb5c43e2/download |
| **WHO Director-General (6 Dec)** via UN News and Al Jazeera / AFP: two drivers of a WHO supply contractor killed; WHO "had to evacuate or reposition 31 personnel cut off from seven health zones in Ituri"; Cantine attack "killed 94 people and forced 34,000 to flee … five confirmed Ebola patients and more than 1,000 high-risk contacts"; "fresh clashes … uprooted another 74,000 people in North Kivu and 40,000 in Ituri"; "If this violence does not stop now, containing the Ebola Bundibugyo virus will become nearly impossible" · **WHO (Dr Catherine Smallwood, Beni, 8 Dec)** via UN News and Al Jazeera: "450 to 480 new cases recorded each week, 96 % in North Kivu and Ituri"; Mabalako "9 to 10 new cases weekly in the first two weeks of November … 38 new cases over the past two weeks", deaths tripled; **Nizi: 80 % of the population displaced, 2 of 20 facilities operational, burials "sometimes under gunfire", no samples reaching the lab, > 1,000 contacts lost**; fighting along RN27 "almost completely cut off seven health zones" (~2 weeks); WHO "expects a surge in these areas that had previously come under control"; Bafwasende "silent … But we don't believe there to be none"; WHO calls for an "immediate ceasefire" · **WHO AFRO (8 Dec)**: Nigeria ends its outbreak (one imported case, no secondary transmission) · **UN News / ONU Info (8 Dec)** on Mabalako | 2026-12-06 · 12-08 · 12-08 · 12-08 | — | https://news.un.org/en/story/2026/12/1168941 · https://aljazeera.com/news/2026/12/6/who-warns-violence-in-drc-making-it-nearly-impossible-to-contain-ebola · https://news.un.org/en/story/2026/12/1168959 · https://www.aljazeera.com/news/2026/12/8/ebola-outbreak-set-to-worsen-in-drc-amid-ongoing-clashes-who-warns · https://www.afro.who.int/countries/nigeria/news/nigeria-ends-ebola-outbreak-after-stopping-further-transmission · https://news.un.org/fr/story/2026/12/1159971 |
| **ECDC epidemiological update** of 3 Dec (DRC **12,484 / 6,162 at 1 Dec**; "463 confirmed cases and 258 deaths" since the 26 Nov update; Ituri 8,320 / 3,932 (28/36 zones), Nord-Kivu 3,431 / 1,941 (18/34), Haut-Uélé 586 / 245, Tshopo 119 / 37, Sud-Kivu 3 / 1, Bas-Uélé 13 / 4, Sud-Ubangi 2 / 1, Nord-Ubangi 10 / 1; 69 of 178 zones; 1,244 in isolation, 3,474 recovered, 81.2 % of contacts followed; "it is likely that the outbreak in DRC is larger than currently reported"; "data … under continuous review and harmonisation"; outside DRC Uganda 20, Kenya 9, Nigeria 1) | 2026-12-03 (page updated 12-04) | 12-01 | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-03 |
| **US CDC situation summary** (updated 8 Dec: DRC **12,840 / 6,384 at 6 Dec**, 0 probable; all countries 12,871 / 6,388; Kenya 9 / 2, Nigeria 1 / 0, Uganda 20 / 2 + 1 probable, France 1 / 0; "Suspected cases and suspected deaths in DRC have been temporarily excluded from the count pending ongoing investigations and data standardization"; "second-largest Ebola outbreak on record"; the 7 Dec version carried 12,758 / 6,332 at 5 Dec and the 6 Dec version 12,668 / 6,289 at 4 Dec per Contagion Live) · **CDC CFA scenario assessment** still dated 2 Nov (no December update) | 2026-12-08 · — | 12-06 · 10-31 | https://www.cdc.gov/ebola/situation-summary/index.html · https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html · https://www.contagionlive.com/view/ebola-outbreak-nears-12-700-cases-as-drc-confirmed-deaths-reach-6289 |
| **UKHSA Outbreaks under monitoring, week 48** (data to 30 Nov: 12,426 / 6,122; "+664 confirmed cases and +347 deaths since the week 47 report"; Kibirizi the latest zone; week-49 page not yet published) | 2026-12-03 | 11-30 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-48-week-ending-29-november-2026 |
| **Africa CDC weekly briefing (3–4 Dec, Dr Wessam Mankoula)** via Xinhua / China Daily / KT Press / SocialNews: continental 12,515 / 6,166 (= DRC 1 Dec + 31 / 4 outside DRC), CFR 49.3 %, 3,501 recovered; 45 of 69 zones active, 24 silent > 21 days; **"only about 200,000 actual contacts" of ~750,000 expected (27 %); 11 % of new cases were listed contacts; > 1,000 contacts lost in November; 15 security incidents in November, 3 checkpoints closed, 2 Ituri labs stopped**; "We cannot control this Ebola outbreak without peace and stability"; Nigeria to be declared free by 7 Dec (done), Kenya countdown to 23 Dec · **Africa CDC (7 Dec)**: Nigeria declared Ebola-free | 2026-12-04 / 12-05 / 12-06 · 12-07 | 12-01 | https://english.news.cn/africa/20261205/a08d032d82d74263863a15cc3a9c3c45/c.html · https://www.chinadailyasia.com/hk/article/643774 · https://www.ktpress.rw/2026/12/dr-congo-has-traced-only-27-of-750000-suspected-ebola-contacts/ · https://www.socialnews.xyz/2026/12/04/ebola-outbreak-tops-12500-cases-as-response-sees-mixed-progress-africa-cdc/ · https://africacdc.org/news-item/nigeria-declared-ebola-free-a-victory-for-preparedness-and-continental-solidarity/ |
| **epiforecasts *BVDOutbreakSize* real-time joint model, results build of 8 Dec** (summary "last updated 8 December 2026, data as of 4 December 2026", 12,668 confirmed; **latest Rt 30 % 0.98–1.12, 60 % 0.90–1.23, 90 % 0.77–1.48** (last build 0.90–1.05); growth −0.002 to +0.009/day (30 %; 90 % −0.019 to +0.031); cumulative infections 30 % 24,565–29,106, 60 % 22,120–32,170, 90 % 18,602–38,353 ("1.5–3.0×"); **`p_drc_national` 30 % 0.509–0.615, 60 % 0.458–0.687, 90 % 0.374–0.83**; median modelled onset ascertainment 30 % 0.367–0.434, 90 % 0.272–0.559; death ascertainment 30 % 0.877–0.912, 90 % 0.793–0.953; 7-day reporting share 30 % 0.541–0.558, 90 % 0.515–0.585; onset-to-report gamma shape 0.88, scale 2.41 d; structural CFR 30 % 0.49–0.54 (90 % 0.41–0.62), delay-corrected confirmed CFR 48.3 % (45.2–51.4); ~300 (187–443) reports of pre-cut-off onsets expected next week; **one-week forecast for the week to 11 Dec: 556 cases (90 % 410–750; 30 % 521–596) and 272 deaths (214–342)**, Rt on 11 Dec 1.04 (0.73–1.57); provincial R (90 %): Ituri 0.62–1.26, Nord-Kivu 0.76–1.68, Haut-Uélé 0.55–1.51, Tshopo 0.53–1.29; **zone P(R > 1): Beni 66 %, Musienene 65 %, Katwa 63 %, Oicha 55 %, Mabalako 52 %, Mutwanga 49 %, Rwampara 33 %, Lita 28 %, Mandima 23 %, Bunia 19 %**; zone forecasts for the week to 11 Dec: Beni ~147 (80–240), Bunia ~43 (16–92), Mandima 9–79; joint fit "passes the convergence checks with warnings" (R-hat 1.02, lowest bulk ESS 58); **evaluation: the frozen 27 Nov fit's forecast for the week to 4 Dec (median 623, 90 % 416–793) saw 414 — outside the 90 % band**, deaths 264 vs 193–319 (inside, median ≈ 250); cross-release relative CRPS skill vs persistence: cases **5.0 (bias +0.44)**, deaths 5.97 (bias +0.12); frozen fit cases 2.4 (bias +0.29), deaths 0.93) | 2026-12-08 | 2026-12-04 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary.html (also `estimates/national.html`, `forecasts/national.html`, `evaluation/forecast/national.html`); https://raw.githubusercontent.com/epiforecasts/BVDOutbreakSize/main/data/observations.toml (`as_of_date = "2026-12-04"`) |
| **INRB-UMIE BDBV2026-Data** (README: "Last successful build: 8 December 2026, 18:07:28 UTC", release note "sitRep 205 correct error" of 7 Dec; `build/long/insp_sitrep__national_cumulative_confirmed_cases.csv` / `_deaths.csv`: 12,366 / 6,082 (29 Nov) … 12,758 / 6,332 (5 Dec), identical to the SitReps day by day; the GitHub API / HTML listing returned 403 through this session's proxy, so the raw build files were used) | 2026-12-08 | 2026-12-05 | https://github.com/INRB-UMIE/BDBV2026-Data · https://raw.githubusercontent.com/INRB-UMIE/BDBV2026-Data/main/build/long/insp_sitrep__national_cumulative_confirmed_cases.csv |
| **INSP weekly table SE47** (CNC of 2 Dec, uploaded 7 Dec): week 22–28 Nov = **497 cases / 246 deaths** (= the stated 24-h counts of N-0192…N-0198): Nord-Kivu 253 / 145 (50.9 % of cases, ratio 57.3 %), Ituri 197 / 91 (46.2 %), Haut-Uélé 38 / 10, Tshopo 9 / 0; contacts seen 28 Nov 74.4 %; snapshot at 28 Nov = N-0198 with "493 décès non ventilés par province exclus du tableau"; **EpiEstim Rt table (line list at 30 Nov; cases last 7 d [delay-corrected]; Rt median / latest week): Mandima 13 [58] 1.05 / 0.83 (2/3 weeks > 1, r +0.002), Katwa 7 [25] 1.35 / 0.90, Rwampara 5 [24] 1.17 / 0.71, Bunia 5 [21] 0.80 / 0.56, Beni 4 [56] 0.88 / 0.65** — computed on a line list whose 7-day counts (4–13) are a fraction of the SitRep counts (Beni 15–25/day), with an explicit truncation note (recent deaths −19 %, community deaths −31 % vs the prior 21 days), so the "latest-week" values are not read as evidence of decline; new health areas Kambala (25 Nov) and Mbau (Nizi, 23 Nov); 24 zones silent ≥ 21 d (Lolwa and Mahagi, listed silent at 30 and 25 d, were reactivated this week); under-5 share of confirmed deaths 22.7 % (41 / 181), 87.8 % of them community deaths; top community-death zones last 21 d: Beni 68 (50 %), Oicha 15, Mabalako 11 | 2026-12-07 | 2026-11-30 | https://insp.cd/wp-content/uploads/2026/12/Repartition_hebdomadaire_des_cas_deces_letalite_SE47_2026.pdf |
| **Ministry of Health (post on X, 7 Dec; Radio Okapi)**: four provinces (Sud-Kivu, Sud-Ubangi, Bas-Uélé, Nord-Ubangi) > 42 days without a case (28 cases / 7 deaths); of 69 zones, 46 still notifying, 17 ≥ 42 days silent, 6 at 21–42 days; Ituri + Nord-Kivu = 94.1 % of the last 21 days' cases; the response being "réorientée" | 2026-12-07 | — | https://www.radiookapi.net/2026/12/07/actualite/sante/ebola-en-rdc-quatre-provinces-sans-nouveau-cas-depuis-plus-de-42-jours |
| **Provincial / local ledgers**: Lubero-territory civil society (press conference 3 Dec; Radio Okapi 4 Dec): "403 cas confirmés … 209 décès" across seven zones at 30 Nov, **Musienene 200 / 123** — vs INSP's Musienene 193 / 101 and ~376 / ~169 for the same zones (**+27 cases / ~+40 deaths**) · Mutwanga MCZ (Radio Moto 1 Dec): 175 confirmed / ~70 deaths, 17 of 22 health areas, Kasindi 96 / 52 — vs INSP 168 / 63 (+7 / +7) · Oicha (Radio Okapi 5 Dec): 200 / 86 / 58 recovered vs INSP 207 / 90 · Kasindi's two private facilities still suspended (Congo Quotidien 3 Dec) · no Nord-Kivu DPS or Beni-zone ledger found for December (the +97 / +182 and +21 / +53 gaps of 26 Nov could not be re-measured) · no Ituri or Tshopo provincial count statement found | 2026-12-04 · 12-01 · 12-05 · 12-03 | 11-30 · 11-30 · 12-04 | https://www.radiookapi.net/2026/12/04/actualite/sante/la-societe-civile-alerte-sur-la-progression-debola-dans-la-zone-de-sante · https://www.radiomoto.net/2026/12/01/beni-17-aires-de-sante-sur-les-22-que-compte-la-zone-de-sante-de-mutwanga-touchees-par-ebola/ · https://www.radiookapi.net/2026/12/05/actualite/sante/beni-huit-nouveaux-patients-gueris-debola-oicha-le-bilan-passe-58 · https://www.congoquotidien.com/2026/12/03/ebola-kasindi-suspension-soins/ |
| **Security (Ituri)**: OCHA (2 Dec, via Actualité.cd 4 Dec): "près de 50 000 personnes … déplacées par les combats dans le territoire de Djugu depuis le 19 novembre"; CRP attack on the FARDC position at **Likida (~25 km north of Bunia) on Mon 7 Dec**, "la circulation et certaines activités humanitaires et de riposte" suspended around Nizi, MONUSCO escorts on the Likida–Nizi axis, > 60,000 displaced on the Savo plain (Mediacongo / Radio Okapi 8 Dec); ~10 presumed CRP / FRN-M23 militiamen arrested near Bunia (Radio Okapi 7 Dec) · **ADF attack at Lukaya (Mambasa), evening of 5 Dec: ≥ 17 civilians killed incl. two WHO-contracted drivers carrying supplies to the Biakato CTE** (Radio Moto 7 Dec; Al Jazeera 8 Dec); two traders killed in Mambasa (Radio Okapi 8 Dec) · **Nord-Kivu**: pay protest paralysed the Beni BCZ (N-0200); attempted armed sabotage at CS Ngongolio contained (N-0201); "menaces persistantes … notamment dans la zone de Butembo" and "accès parfois restreints ou refusés par certains services de sécurité" (N-0204–206); police escorts for burials at Bundji; Kyondo's zone epidemiologist died at CTE Matanda on 7 Dec (Radio Moto 8 Dec) · **Haut-Uélé**: population of Mambunga / Vube (Rungu) fled an armed incursion (N-0201); access to the Isiro military camp refused to the response team (N-0205) · **Tshopo**: two treating physicians arrested in Lubunga (N-0203–205); Bafwasende still silent · **Bas-Uélé**: armed incursion in Sasa (Ango) 1–2 Dec, no casualties | 2026-12-04 · 12-08 · 12-07 · 12-07 · 12-08 · 12-08 | — | https://actualite.cd/2026/12/04/est-de-la-rdc-une-avancee-vaccinale-bunia-sur-fond-de-violences-de-deplacements-de · https://www.radiookapi.net/2026/12/07/actualite/sante/ebola-en-rdc-quatre-provinces-sans-nouveau-cas-depuis-plus-de-42-jours · https://www.radiomoto.net/2026/12/07/ituri-ladf-tue-17-civils-dont-2-agents-de-loms/ · https://www.radiomoto.net/2026/12/08/ (Kyondo) |
| **Workforce / funding**: **Reuters exclusive (8 Dec)**: the US State Department stopped using US funds for risk allowances to DRC government-employed Ebola responders for work after **6 December**; "nearly 2,000 health workers" eligible at $150–1,800/month; "in Ituri province, workers in 10 of 28 Ebola-affected health zones had received no payment as of November 30"; the US has given $887 m; spokesperson: the DRC "has repeatedly failed to pay government health workers" · INSP "Défis" every day: "retards … dans le paiement des primes des prestataires (mois de septembre / octobre)", "démotivation globale", "régularisation urgente des arriérés" · **strike at CT Masereka** (N-0205, N-0206) with NK case-management data completeness 63 % (missing Oicha, Katwa, Kalunguta, Musienene, Masereka); Kasenyi CTE "injoignable" (N-0205); no December settlement of the Butembo / Katwa / Musienene, Isiro, Tchomia or Sud-Ubangi strikes found · MSF: 29 staff infected, 3 died (Congo Quotidien 2 Dec); Mongbwalu CTE now Ministry-run · WHO: 80 EIR workers for Mahagi / Aru (Radio Okapi 2 Dec); 100 motorcycles + 5 ambulances to Nord-Kivu (N-0202), 5 ambulances to Haut-Uélé (6 Dec) | 2026-12-08 · 12-02 · 12-02 | — | https://www.yahoo.com/news/us/articles/exclusive-us-halts-contributions-ebola-163338152.html · https://beninwebtv.com/rdc-ebola-etats-unis-suspension-primes-risque-agents-publics/ · https://www.congoquotidien.com/2026/12/02/ebola-msf-29-infections-ituri/ · https://www.radiookapi.net/2026/12/02/actualite/sante/ebola-en-rdc-la-barre-des-6-000-morts-ete-franchie |
| **Community / burials**: youths forced open a coffin and removed the body bag at Munoli-Kasinga (Musienene; Radio Okapi 4 Dec); 7 bodies intercepted at Ituri PoCs on 3 Dec (Ariwara / Ombayi, Mandima / Bela), some linked to presumed ADF attacks, moved without swab (N-0203); Nord-Kivu funeral / wake ban in force with police-escorted burials; WHO (Actualité.cd 8 Dec): rumours fell from ~70 % to 35–40 % of feedback, CTE reluctance persists; Kabondo (Tshopo) resistance around the deceased pastor's church (N-0203, N-0206); 14 unauthorised exits of suspects in Dakwa (N-0206); AP (8 Dec): Bunia schools run daily checks | 2026-12-04 · 12-08 · 12-08 | — | https://actualite.cd/2026/12/08/rdc-ebola-les-rumeurs-reculent-mais-les-resistances-communautaires-persistent-apres-six · https://www.cp24.com/news/world/2026/12/08/congo-schools-conduct-ebola-checks-and-awareness-programs-to-keep-children-safe-during-outbreak/ |
| **Vaccines / therapeutics**: ChAdOx1 BDBV first doses in the Tumaini trial 30 Nov; **Moderna mRNA-1469 first participants dosed in Bunia on 7 Dec** (Xinhua FR 8 Dec; CEPI); > 350 enrolled; efficacy results "early 2027"; MSF statement on ChAdOx1 (30 Nov); UNICEF emergency tender (8 Dec: "> 12,750 cases, > 6,300 deaths"; children under 18 ~3,800 cases / ~2,300 deaths; under-5 CFR 71 %); Ervebo Nord-Kivu 7,499 (6 Dec; stock down to 4 doses on 3 Dec), Haut-Uélé 6,099 + 4,000 new doses at Durba (4 Dec), Ituri (MSF) Bunia 4,892 / Mongbwalu 683, Tshopo ~15.6–16.4 k (INSP); **PARTNERS (> 1,100 enrolled; 21 % mortality in the trial vs ~50 %) and EBO-PEP (> 800) results expected "in three weeks … before Christmas"** (Reuters 30 Nov / 1 Dec); Uganda's mRNA trial (27 Nov) · Ituri free care in Bunia from 30 Nov (Afreeque) | 2026-12-08 · 12-08 · 11-30 · 12-01 · 12-02 | — | https://french.news.cn/20261208/973f6ea100d34cad980dfdaadc02c4ce/c.html · https://cepi.net/bundibugyo-ebolavirus-vaccine-trial-drc-expands-include-modernas-investigational-candidate · https://www.unicef.org/press-releases/unicef-issues-emergency-tender-secure-bundibugyo-virus-vaccines-amid-deadly-ebola · https://reliefweb.int/report/democratic-republic-congo/msf-ebola-msfs-response-introduction-chadox1-bdbv-vaccine-tumaini-trial · https://www.businessday.co.za/news/2026-12-01-ebola-bundibugyo-treatment-and-prevention-trials-could-deliver-results-in-three-weeks/ · https://afreeque.com/fr/news/la-gratuite-des-soins-en-ituri-doit-favoriser-le-depistage-precoce-d-ebola |
| **Modelling / academic**: Tamuzi & Luyindula, gravity-kernel metapopulation model (medRxiv, 30 Nov; data to 17 Nov): "Incidence has plateaued at roughly 440–510 cases per week; the latest Cori Rt was 1.06 (95 % CrI 0.97–1.15)"; 70 % of newly affected zones adjacent to an affected zone; **1.4 newly affected zones expected within 4 weeks (0.4–3.0), candidates Kamango, Jiba, Linga, Karisimbi, Rethy**; hindcast medians under-predicted the plateau by 30–57 % · Verheyden & Mudogo, health-zone Rt (medRxiv v3, 2 Dec; data to 15 Nov): six contiguous Ituri–Nord-Kivu border zones had Rt > 1 every week Aug–1 Nov, "The core's Rt reached 0.99 (0.78–1.27) in mid-November", periphery < 1 · Flowminder (ReliefWeb, 7 Dec; CDR data, Oct): in 39 of 63 affected zones ≥ 90 % of time spent outside the home zone is in other *affected* zones — "Movement out of an affected health zone therefore leads mostly to health zones where cases have already been reported" · Oostvogels et al. (EBO-BOOST, v2 30 Nov): Ervebo booster → BDBV seropositivity 8 % → 67 % at D21 | 2026-11-30 · 12-02 · 12-07 · 11-30 | 11-17 · 11-15 · 10 | https://www.medrxiv.org/content/10.64898/2026.11.27.26369138v1 · https://www.medrxiv.org/content/10.64898/2026.08.19.26360792v3 · https://reliefweb.int/report/democratic-republic-congo/mobility-and-around-health-zones-affected-2026-bundibugyo-ebola-outbreak-democratic-republic-congo-cohort-time-shares-origin-and-destination-health-zone-based-privacy-secure · https://www.medrxiv.org/content/10.64898/2026.11.23.26368389v2 |
| **IOM multi-country SitRep 29** (23–29 Nov; posted 4 Dec): DRC 12,366 / 6,082; 3,834,404 IOM-supported screenings in the week (DRC 3,262,807; South Sudan 215,391; Ethiopia 180,522; Kenya 92,338; Burundi 42,969; Uganda 40,377); DRC 40 alerts, 20 verified, **0 confirmed**, 7 deceased intercepted; South Sudan 70 alerts, 0 confirmed; Uganda 3 alerts, 2 deceased intercepted; Kenya 1 alert; cumulative 1,179 alerts, 291 deceased intercepted, **74 confirmed cases detected at IOM-supported PoE / PoC**; "activities at PoCs and PoEs were disrupted along the Bunia–Nizi and Mongbwalu axes"; insecurity limiting PoE access on the South Sudan side | 2026-12-04 | 11-29 | https://reliefweb.int/report/democratic-republic-congo/multi-country-bundibugyo-ebola-virus-disease-response-situation-report-no-29-23-29-november-2026 |
| **Press counts (cross-check)**: AP / Al Jazeera (29–30 Nov) 12,254 / 6,025 (= N-0197); Afreeque (3 Dec) 12,426 / 6,122 (= N-0200); Actualité.cd (7 Dec) "au moins 12 617 cas et 6 258 décès" (= N-0203); Bénin Web TV (6 Dec) 12,668 / 6,289 (= N-0204); Xinhua / UN News (8 Dec) 12,758 / 6,332 (= N-0205); riposterdc.org (8 Dec) 12,840 / 6,384 (= N-0206), 7-day average 67.7/day; no press item dated 7–9 Dec with a newer national count than N-0206 | — | — | listed in the collection reports |
| Previous run's sources carried forward (WHO statement 27 Nov and RRA v5; DON 630; WHO AFRO External SitRep 27 — onset-to-report median 5 d, 90th percentile 14 d; Africa CDC six-month report of 20 Nov — 11 % of confirmed cases from contact lists; MoH "confirmed = a third of all cases", AP 13 Oct; INSP SE41 61.2 % of validated alerts tested; MMWR 75(35) alert testing 72 %; Kivu 2018–20 export precedent; Uganda outbreak-end statement 27 Aug; the Kasindi escapees of 30 Oct; Reuters' 23 Nov grave analysis; the Nord-Kivu provincial ledger of 26 Nov; Mandima civil society 15 Nov; the Kenyan and Nigerian export chains) | — | — | listed in `reasoning/2026-12-02_all-forecast-full.md` §1 |

Searched and **not found** at the cutoff: INSP SitRep N-0207 / N-0208 and the SE48 / SE49 weekly tables; any INSP,
Ministry or Council-of-Ministers explanation, re-application or withdrawal of the +314 Ituri deaths, or the *result* of the
announced Ituri / Tshopo harmonisation (only its announcement); a Council of Ministers communiqué on Ebola in December; any
WHO DON after 632 (DON 633–640 probed, 404); WHO RRA v6; WHO AFRO External SitRep 28 or 30; the ECDC CDTR of week 48
(429) or 49 (404); UKHSA week 49; an Africa CDC epidemic-intelligence weekly report for December; a CDC CFA update after 2
Nov; any new peer-reviewed or preprint estimate of Rt, CFR, ascertainment or delays beyond those listed; a Nord-Kivu DPS
or Beni-zone ledger for December; a settlement of the Butembo / Katwa / Musienene, Isiro, Tchomia / Kasenyi or Sud-Ubangi
strikes; the fate of the two Kasindi escapees, the Budaka absconder, the Bujumbura body's test result, the Yei alert's
result or Haut-Uélé's four escapees; a December follow-up to the Reuters grave analysis; PARTNERS / EBO-PEP results; the
outcome of the Nord-Ubangi "Radi-one" positive (never mentioned again; N-0204's PEC paragraph counts 11 / 2 against the
table's 10 / 1); any confirmed, probable or published suspected BDBV case in any of the nine neighbours; any new country
with a case. The Wayback Machine and the INRB-UMIE GitHub API were unreachable through this session's proxy; the raw
INRB build files and the live CDC page were used instead.

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| date | SitRep | cum cases | cum deaths | 24 h cases (by province) | 24 h deaths (community swab+ / CTE) | samples / positives | contacts seen | Δ check |
|---|---|---|---|---|---|---|---|---|
| Sun 29 Nov | N-0199 | 12,366 | 6,082 | 48 (NK 31, It 16, Tsh 1) | 26 = 14 + 12 | 419 / 48 (11.4 %) | 77.8 % | previous anchor |
| Mon 30 Nov | N-0200 | 12,426 | 6,122 | 60 (NK 30, It 28, HU 2) | 40 = 26 + 14 | 514 / 60 (12.4 %) | 81.3 % | ✓; pay protest paralyses the Beni BCZ; NU 5 samples pending |
| Tue 1 Dec | N-0201 | 12,484 | 6,162 | 58 (NK 30 [Beni 20], It 27, HU 1) | 40 = 25 + 15 | 543 / 58 (10.7 %) | 81.2 % | ✓; armed sabotage attempt at CS Ngongolio contained; Rungu population flight |
| Wed 2 Dec | N-0202 | 12,550 | 6,209 | 66 (NK 42 [Beni 13, Mutwanga 6, Masereka 5], It 21, HU 3) | 47 = 27 + 20 | 567 / 66 (11.6 %) | 80.3 % | ✓; **NK lab 86 samples pending**; NK EDS 65 alerts carried over |
| Thu 3 Dec | N-0203 | 12,617 | 6,258 | 67 (NK 45 [Beni 20, Mabalako 5], It 21, HU 1) | 49 = 30 + 19 | 491 / 67 (13.6 %) | 82.6 % | ✓; **NK lab 102 pending**; 7 bodies moved without swab at Ituri PoCs; HU 3 of 13 labs |
| Fri 4 Dec | N-0204 | 12,668 | 6,289 | 51 (NK 33 [Beni 21], It 15, HU 3) | 31 = 20 + 11 | 631 / 51 (8.1 %) | 82.4 % | ✓; NK backlog cleared (6 pending); Ituri contacts 15,231 → 9,252 (list clean-up); Tshopo 2 of 19 suspects sampled, 0 of 12 EDS |
| Sat 5 Dec | N-0205 | 12,758 | 6,332 | **90** (It 43 [Mangala **14**, Bunia 8, Mandima 8, Rwampara 7], NK 42 [Beni 20, Mutwanga 10], HU 4, Tsh 1) | 43 = 30 + 13 | 443 / 90 (**20.3 %**; Ituri 26.9 % on new samples) | 81.0 % | ✓; the highest day since 17 Nov; NK EDS 86 carried in + 88 new, 80 done, **87 carried over**; Masereka strike; NK data completeness 63 % |
| **Sun 6 Dec** | **N-0206** | **12,840** | **6,384** | 82 (NK 49 [Beni 25, Mutwanga 9], It 32 [Rwampara 8, Mandima 7, Bunia 6, Mambasa 5], HU 1) | **52** = 36 + 16 (the series' record day) | NK 253 / 48, It 237 / 32 | 75.0 % (NK 66.4, It 91.1, HU 74.0) | ✓ — **anchor**; "Aucune nouvelle zone" (69/178); À ventiler 493 unchanged; **harmonisation exercise announced**; Ituri analysis backlog named |
| Mon 7 Dec | N-0207 | not published at the cutoff | | | | | | |

"Δ check" = the change in the cumulative equals the SitRep's stated 24-hour count, nationally and per province and zone
(the collection step's `parse_sitrep.py`; zone deltas sum to 474 for the week: Nord-Kivu 271 / 182, Ituri 187 / 110,
Haut-Uélé 15 / 7, Tshopo 1 / 3). Week 49 = 12,840 − 12,366 = **474** / 6,384 − 6,082 = **302**, the difference of two
*observed* Sundays and exactly the sum of the seven stated daily case counts (60 + 58 + 66 + 67 + 51 + 90 + 82) and death
counts (40 + 40 + 47 + 49 + 31 + 43 + 52). No seam, no silent revision, no harmonisation, no new zone on any day. On the
seven days, 194 of the 302 stated deaths (**64 %**) were swab-positive community deaths (63 % in week 48). Samples 3,689
over the six days with a stated total (443–631/day, mean 532), positivity 8.1–20.3 %, with the 90-case Saturday on the
week's second-smallest sample count and highest positivity after two days of 86–102 pending Nord-Kivu samples. The
day-of-week profile over weeks 44–49 (printed by the script) is Mon 0.147, Tue 0.151, Wed 0.158, Thu 0.141, Fri 0.133,
Sat 0.132, Sun 0.139 for cases; week 49 itself was weekend-heavy (90 / 82) after a flat Monday–Friday (51–67).
Publication lag was 1.5–2.5 days (N-0206 uploaded on the afternoon of 8 Dec).

**The harmonisation.** Ituri cumulative deaths by SitRep: 3,904 (29 Nov) → 3,919 → 3,932 → 3,946 → 3,963 → 3,974 → 3,994
→ 4,014 (6 Dec); increments 15, 13, 14, 17, 11, 20, 20 — each equal to the stated Ituri 24-hour deaths (community + CTE).
The "À ventiler" row prints **493 in every Tableau 2 from N-0199 to N-0206**; zone deaths + 493 = province deaths each
day. National CFR 49.3–49.7 %, Ituri 47.5 % at the anchor. Thirty-seven reports (N-0170…N-0206) are now on the reverted
series. **New this week**: N-0206's "Faits saillants" state that "un travail sur l'harmonisation et la conciliation des
données est en cours de réalisation entre l'équipe du pilier Gestion des Données et les provinces de l'Ituri et de Tshopo.
Une réunion d'harmonisation avec les parties prenantes sera tenue pour validation"; its data-management section lists
the verification of "la cohérence des données relatives aux cas confirmés, aux décès et aux guéris entre les bases
provinciales, la base nationale et les SitRep", the identification of "discordances et … données manquantes nécessitant
une correction", and "la poursuite du processus de ventilation des décès non attribués aux zones de santé,
particulièrement en Ituri"; its "défi majeur" is to "accélérer la réconciliation des bases provinciales et nationales, la
correction des discordances et la ventilation des décès non attribués". Ventilating the 493 by zone would not change the
national total; a correction of "discordances" between the provincial and national bases would, in either direction
(§4.1 step 4b). The one other open data item is Nord-Ubangi: N-0204's case-management paragraph counts "cumul 11 cas
confirmés (9 vivants, 2 décès)" while Tableaux 1–2 print 10 / 1 all week — the 28 Nov "Radi-one" positive appears to
live in the provincial tally but not in the national table, and the Ministry's 7 Dec post lists Nord-Ubangi among the
provinces > 42 days without a case.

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
| 2026-11-22 (wk47) | 454 | 239 | 1.027 | 11,886 | 5,832 |
| 2026-11-29 (wk48) | 480 | 250 | 1.057 | 12,366 | 6,082 |
| **2026-12-06 (wk49)** | **474** | **302** | **0.988** | **12,840** | **6,384** |

Weeks 30–37 are the corrected series from the previous runs' corrections registers; weeks 38–48 from the daily tables of
the earlier runs; week 49 is computed from the daily table above. The sd of the weekly log step over weeks 31–49 is
**0.108**; the last four steps are −0.04, +0.03, +0.06, −0.01. WHO AFRO's SitRep 29 prints the same week-48 figures (480 /
250) and the INSP SE47 table's Monday–Sunday week of 22–28 Nov (497 / 246) is the exact sum of N-0192…N-0198's stated
counts. The published model's one-week forecast for the Friday week to 4 Dec (frozen 27 Nov fit; median 623, 90 % 416–793)
saw 414 (28 Nov – 4 Dec: 64 + 48 + 60 + 58 + 66 + 67 + 51) — **outside its 90 % band on the high side**, the pattern of a
model whose case stream carries a cross-release bias of +0.44; its deaths (264 vs 193–319) were on target.

### 2.3 Provincial structure

| province | cum 6 Dec (cases / deaths) | wk46 | wk47 | wk48 | **wk49** (daily 30 Nov – 6 Dec) | wk49 deaths | CFR |
|---|---|---|---|---|---|---|---|
| Ituri | 8,452 / 4,014 (28/36 HZ) | 227 | 199 | 185 | **187** (28, 27, 21, 21, 15, 43, 32) | 110 | 47.5 % |
| Nord-Kivu | 3,642 / 2,073 (18/34) | 169 | 227 | 255 | **271** (30, 30, 42, 45, 33, 42, 49) | 182 | 56.9 % |
| Haut-Uélé | 598 / 252 (8/13) | 35 | 27 | 30 | **15** (2, 1, 3, 1, 3, 4, 1) | 7 | 42.1 % |
| Tshopo | 120 / 38 (7/23) | 10 | 1 | 10 | **1** (0, 0, 0, 0, 0, 1, 0) | 3 | 31.7 % |
| Bas-Uélé | 13 / 4 (4/11) | 0 | 0 | 0 | 0 | 0 | last case 9 Oct |
| Sud-Kivu | 3 / 1 | 0 | 0 | 0 | 0 | 0 | no case since 29 May (184 d) |
| Sud-Ubangi | 2 / 1 | 0 | 0 | 0 | 0 | 0 | 64 days without a case |
| Nord-Ubangi | 10 / 1 (2/11) | 1 | 0 | 0 | **0** | 0 | provincial tally 11 / 2 (N-0204) |

69 of 178 health zones affected ("Aucune nouvelle zone" on every day of the week; Kibirizi, 22 Nov, is still the newest).
Week-49 zone deltas on the cumulative basis (wk48 in brackets): **Beni 133** (113), **Bunia 37** (53), **Mandima 37** (43),
**Mutwanga 36** (22), **Rwampara 34** (24), **Oicha 30** (26), Mangala 20 (3; 14 on 5 Dec), Mambasa 18 (10), Musienene 17
(14), Katwa 15 (16), Nizi 12 (11), Mongbwalu 12 (9), Mabalako 11 (27), Masereka 8 (4), Watsa 8 (8), Lita 7 (17), Kalunguta
6 (10), Butembo 5 (7), Kyondo 4 (8), Lubero 3 (4), Nia-Nia 3 (0), Biena 2, Boma Mangbetu 2 (4), Drodro 2, Lolwa 2 (0, after
30 silent days), Pawa 2 (10), Wamba 2 (7), Fataki 1 (7), Isiro 1 (0), Kabondo 1 (2), Mahagi 1 (0, after 25 silent days),
Rimba 1, Vuhovi 1 (3); **Komanda 0 (0), Aru 0 (1), Ariwara 0 (3), Tchomia 0, Makiso-Kisangani 0 (8), Bafwasende 0, Kibirizi
0, Kayna 0, Alimbongo 0, Goma 0, Wapinda 0, Yakoma 0**, and every Bas-Uélé, Sud-Kivu and Sud-Ubangi zone 0. Beni + Bunia +
Mandima = 44 % of the week (44 %); the Nord-Kivu–Ituri border belt (Beni, Oicha, Mabalako, Mutwanga, Mandima, Mambasa,
Komanda, Lita) = 272 = **57 %** (54 %). The last two weeks' provincial mix (the descriptive hotspot read used in §6) is
**Nord-Kivu 55 %, Ituri 39 %**, Haut-Uélé 5 %, Tshopo 1 %, Nord-Ubangi 0. The Lubero-territory civil-society ledger (403 /
209 at 30 Nov; Musienene 200 / 123) runs ~+27 cases / ~+40 deaths above INSP's same zones (Musienene 193 / 101); the
Mutwanga MCZ's 175 / ~70 runs +7 / +7 above INSP's 168 / 63; Oicha's own 200 / 86 sits *below* INSP's 207 / 90 — the
national series is the one forecast.

### 2.4 Operational indicators, week 49 (INSP N-0200…N-0206)

- **Laboratory**: 3,689 samples over the six days with a stated national total (443–631/day), positivity 8.1–20.3 %;
  Nord-Kivu 245–291 analysed a day with **86 pending on 2 Dec and 102 on 3 Dec** (6 by 4 Dec), new-sample positivity
  10–20 % and death-sample positivity **28–42 %**; Ituri 217–292 tested, new-sample positivity 8.4–26.9 % (the 26.9 % on 5
  Dec with Mangala's 14), with N-0206 naming an analysis backlog ("résorber le retard dans l'analyse des échantillons …
  particulièrement en Ituri"); Haut-Uélé **3 of 13 labs** (23 %); Tshopo **2 of 19 validated suspects sampled** on 4 Dec;
  Nord-Ubangi 5 → 0 pending, a GeneXpert installed at Yakoma; Bas-Uélé 22 pending on 6 Dec. WHO AFRO (week 48): 4,167
  samples, 17.7 % positive, post-mortem swabs 21.9 %.
- **Alerts**: 4,249–5,728 notified a day, 361–567 validated suspects, 150–287 transferred to CT/CTE; on 6 Dec 361 validated
  against 150 transferred. WHO AFRO: 49.5 % of suspects isolated within 24 h.
- **Contacts**: 81.3 % (30 Nov) → 81.2 → 80.3 → 82.6 → 82.4 → 81.0 → **75.0 % (6 Dec; 23,316 of 31,078)**; Nord-Kivu
  **66.4–78.1 %** (66.4 % at the anchor), Ituri 84.4–93.3 % on a denominator that collapsed 17,568 (1 Dec) → 6,756 (5 Dec)
  → 9,530 (6 Dec), Haut-Uélé 74.0–82.5 %; "toujours inférieur au seuil de 95 %" every day. Africa CDC: ~27 % of expected
  contacts identified, 89 % of new cases off-list, > 1,000 lost in November; WHO: > 1,000 lost in Nizi.
- **Community deaths**: swab-positive community deaths 26, 25, 27, 30, 20, 30, 36 (30 Nov – 6 Dec) = 194 of 302 (64 %);
  Nord-Kivu EDS 74 / 77 alerts (30 Nov), 66 / 68 (1 Dec), 78 / 80 with **65 carried over** (2 Dec), 74 / 80 (3 Dec), 67 /
  88 with 2 bodies neither swabbed nor secured (4 Dec), **80 done of 86 carried in + 88 new, 87 carried over** (5 Dec); Ituri
  EDS 60–74 % of alerts with 11–19 swab failures a day (19–23 %); Tshopo 0 of 12 EDS (4 Dec), 2 of 13 (5 Dec); 7 bodies
  intercepted at Ituri PoCs on 3 Dec moved without swab; a coffin forced open at Munoli-Kasinga (Musienene) on 4 Dec. WHO
  AFRO (week 48): safe burials 90.0 % of 1,374, refusals 63 → 83.
- **Beds / isolation**: "in isolation / CTE" 1,197 (30 Nov) → 1,244 → 1,194 → 1,117 → 1,074 → 1,019 → **970 (6 Dec)**, down
  22 % in five days with cases flat; recoveries 3,421 → 3,612 (+191 in the week); Nord-Kivu 587 in beds (160 confirmed, 19
  critical at Beni / Katwa), Ituri 305 (109 confirmed, 26 critical); Kasenyi CTE unreachable (5 Dec).
- **Security / access**: WHO (6 and 8 Dec): seven Ituri zones "almost completely cut off" for ~2 weeks by fighting along
  RN27 (Nizi 80 % displaced, 2 of 20 facilities open, no samples to the lab, burials suspended, > 1,000 contacts lost;
  Mongbwalu, Lita and Bunia also hit), 31 WHO staff evacuated or repositioned, 74,000 newly displaced in Nord-Kivu and
  40,000 in Ituri; OCHA ~50,000 displaced in Djugu since 19 Nov; the CRP attack at Likida (7 Dec) suspending traffic and
  response around Nizi again; the ADF killing of ≥ 17 civilians incl. two WHO-contracted drivers at Lukaya (Mambasa) on 5
  Dec; PoC **Avakubi, Iga-Barrière and Butuhe** non-functional; "menaces persistantes" on the Butembo axis and access
  "parfois restreints ou refusés par certains services de sécurité"; the Rungu population flight (Haut-Uélé); two
  physicians arrested in Lubunga (Tshopo); Bafwasende still silent. WHO: ≥ 94 attacks on health care since the PHEIC.
- **Workforce**: "retards … dans le paiement des primes (septembre / octobre)" in every Défis box; the 30 Nov pay protest
  paralysing the Beni BCZ; the **Masereka strike** (5–6 Dec) with Nord-Kivu case-management completeness 63 %; Kasenyi
  CTE unreachable; **the US halt of risk-allowance funding for ~2,000 government responders for work after 6 Dec**
  (Reuters, 8 Dec; Ituri: 10 of 28 zones unpaid at 30 Nov); no December settlement of the Butembo / Katwa / Musienene,
  Isiro, Tchomia or Sud-Ubangi strikes found.
- **Vaccination / trials**: Ervebo Nord-Kivu 6,901 (30 Nov) → **7,499** (6 Dec; stock down to 4 doses on 3 Dec), Haut-Uélé
  6,099 + 4,000 new doses at Durba (80 vaccinated 5 Dec), Ituri (MSF) Bunia 4,892 / Mongbwalu 683, Tshopo ~15.6–16.4 k;
  ChAdOx1 BDBV in the Tumaini trial since 30 Nov and **mRNA-1469 from 7 Dec** (> 350 enrolled); PARTNERS / EBO-PEP results
  expected "before Christmas". **Nothing here bends a four-week forecast of reported counts**: a few hundred trial doses in
  a 475-a-week epidemic, with unknown efficacy and a ~10-day immunity lag; a positive PARTNERS readout could raise
  care-seeking at the margin (detection up, not down).

### 2.5 Response context, 30 Nov – 9 Dec (what could move *reported* counts in the window)

- **Detection-suppressing** (argue for an artefact share in any dip and for lumpy catch-up later): the US risk-allowance
  halt after 6 Dec on top of two months of arrears (a strike wave is the single largest reporting risk of the window —
  the 41 of 7 Nov and the 7 of 13 Nov show what a stoppage day prints); the Masereka strike and NK data completeness at
  63 %; the seven cut-off Ituri zones (no samples, no burials, > 1,000 contacts lost) and the Likida attack of 7 Dec;
  Lukaya; Haut-Uélé's 3 of 13 labs; Tshopo's 2 of 19 suspects sampled; PoCs Avakubi / Iga-Barrière / Butuhe down; Kasenyi
  unreachable; Bafwasende silent; Nord-Kivu contacts at 66 %; the Christmas fortnight at +3 / +4 (fewer samples on
  holidays in every previous Ebola response). These widen `P_SHOCK` to 0.25.
- **Detection-raising**: the announced Ituri / Tshopo harmonisation (a case-side correction of "discordances" of unknown
  sign; the death-side step is carried by the revision mixture); WHO's expected "surge" in the cut-off zones when access
  returns (deferred confirmations arrive in a lump); the Ituri analysis backlog being cleared (the 90 of 5 Dec); the
  Nord-Kivu EDS backlog (87 alerts carried over on 5 Dec) and the funeral ban putting more swabbed bodies into the count
  (death-sample positivity 28–42 %); Ituri's free care from 30 Nov; the Lubero-territory and Mutwanga ledgers above INSP;
  the Nord-Ubangi 11 / 2 tally; 80 EIR workers for Aru / Mahagi; the Tumaini rings listing contacts in Bunia.
- **Transmission-raising**: Nord-Kivu 169 → 227 → 255 → 271 (Beni 133 at 20–25 a day, Mutwanga 36, Oicha 30, Musienene
  17, Masereka 8; Mabalako at "record levels" a month after Cantine per WHO); Nord-Kivu now 57 % of the week; the published
  model's P(R > 1) Beni 66 %, Musienene 65 %, Katwa 63 %, Oicha 55 %, Mabalako 52 %; 74,000 + 40,000 newly displaced into
  host families; 89 % of new cases off contact lists; one confirmed case in three identified only after death; Rwampara 24
  → 34, Mangala 3 → 20, Mambasa 10 → 18; Lolwa and Mahagi reactivated; patients in isolation down 22 % (later
  presentation); a quarter of cases under five with a 71 % CFR (UNICEF).
- **Transmission-lowering / neutral**: Ituri 227 → 199 → 185 → 187 (Bunia 53 → 37, Mandima 43 → 37, Lita 17 → 7; WHO
  AFRO: Ituri −12 % over 21 days, Mandima 233 → 158) with the model's Ituri R centred under 1 (0.62–1.26) and P(R > 1)
  Bunia 19 %, Mandima 23 %; Haut-Uélé 30 → 15 and Tshopo 10 → 1; Nord-Ubangi, Sud-Ubangi, Bas-Uélé, Sud-Kivu all > 42
  days clean; Mabalako 27 → 11 and Katwa 16 → 15 in the week; the funeral ban and 7,499 Ervebo doses in Nord-Kivu;
  SE47's EpiEstim latest-week Rt under 1 in all five top zones (right-truncated, so weak); the Flowminder finding that
  movement out of affected zones goes mostly to already-affected zones.

---

## 3. Corrections register and evaluation of the previous run (2026-12-02)

**No publication gap, no seam.** Every SitRep N-0200…N-0206 exists. The previous anchor (12,366 / 6,082) is confirmed
unchanged by the N-0200 arithmetic (12,366 + 60 = 12,426), by UKHSA's 30 Nov figure (12,426 / 6,122 = N-0200), ECDC's 1
Dec (12,484 / 6,162 = N-0201), WHO DON 632's 2 Dec (12,550 / 6,209 = N-0202) and US CDC's 4 and 6 Dec (N-0204, N-0206).
Every published daily delta 200 → 206 reconciles nationally, per province and per zone; there is no step / stated mismatch
anywhere in the week. The +314 harmonisation was not re-applied (§2.1). The open data items are (i) the announced Ituri /
Tshopo reconciliation (carried by `DEATH_REVISION_*` and the shock mixture), and (ii) the Nord-Ubangi 11 / 2 provincial
tally against the national 10 / 1 (inside the NB noise if it enters).

**Scoring the 2026-12-02 forecast against week 49 (realised 474 / 302; anchor 12,840 / 6,384):**

| | forecast median | realised | ratio | 50 % band | 80 % band | 90 % band |
|---|---|---|---|---|---|---|
| +1 new cases | 470 | 474 | **1.009** | 411–536 (inside) | 363–605 | 335–653 (inside) |
| +1 new deaths | 247 | 302 | **1.223** | 212–287 (**outside**) | 186–334 (inside) | 171–379 (inside) |
| +1 cumulative cases | 12,836 | 12,840 | — | 12,777–12,902 (inside) | | 12,701–13,019 (inside) |
| +1 cumulative deaths | 6,329 | 6,384 | — | 6,294–6,369 (**outside**) | 6,268–6,416 (inside) | 6,253–6,461 (inside) |
| turning point, cases +1 | continued 0.56 / peak 0.23 / reacc 0.21 | r = log(474 / 472.2) = +0.004 → `continued_trend` (plateau persists; inside ±0.15) | | | | |
| turning point, deaths +1 | continued 0.50 / peak 0.25 / reacc 0.25 | r = log(302 / 246.7) = **+0.202 → `reacceleration`** (given 0.25; the band's upper edge was 287) | | | | |
| death revision | P(landed by +1) 0.03 | did not land (announced instead) | | | | |
| spillover +1 | ANY imported 0.145, Uganda 0.097 | no neighbour reported a confirmed case by the cutoff (§6) | | | | |

The case call — a flat plateau around 470 with no observed day — was realised at ratio 1.009, the most accurate +1 of the
series after week 46 (1.00), inside the 50 % band for the ninth week running; the no-change null (480) erred by 6 against
the forecast's 4. **The death call under-called the week by 18 %**: the organic path assumed the 0.52 ratio of the previous
four weeks; the week printed 0.64 (302 on 474), with the record 52 of Sunday 6 Dec, Nord-Kivu's 182 deaths on 271 cases
(Beni 105 on 133), death-sample positivity of 28–42 % in Nord-Kivu and an EDS backlog being worked through under the
funeral ban. The realised 302 sat at the 80 % upper bound (334) side of the band, inside the 80 % and 90 % intervals, and
the reported-series death regime read `reacceleration` while the organic case regime stayed `continued_trend` — the
reported death series moved for reasons of capture (more swabbed bodies) and mix (Nord-Kivu's CFR) as much as lethality.
The published model's one-week-ahead for the Friday week to 4 Dec (623) saw 414, outside its 90 % band on the high side;
its deaths (264 vs a ~250 median) were on target, so on deaths it beat this run on the week. The 90 % bands have now
contained 18/19 at +1 for cases and 19/19 for deaths; the 50 % bands 15/19 for cases.

**What changes as a result** (§4.1): (i) the plateau regime and the level blend are kept — the twelve-week range is still
383–508 and 474 sits at its centre; (ii) the growth-prior window grows with the plateau (`TREND_WEEKS` 11 → 12: 475 … 474 →
+0.005/week, the shrunk prior +0.002); (iii) the long-run attractor **stays at 0** (the two rises ended with −1.3 %; the
three-step rule is not met in either direction, and the evidence splits — §4.1 step 2); (iv) there is **no observed day
inside +1** (N-0207 not published), so the +1 band is a full-week band; (v) `P_SHOCK` **rises 0.20 → 0.25 and `SHOCK_SD`
0.22 → 0.25** for the risk-allowance halt / strike risk, the cut-off Ituri belt and the announced reconciliation's
case-side; (vi) the death-to-case ratio becomes a **recency-weighted** mean (`DCR_WEIGHTS` (0.5, 0.25, 0.15, 0.10) → 0.583
against the equal-weight 0.558 and the latest week's 0.634) with `DCR_SD_LOGIT` 0.15 → 0.18; (vii) the death-revision
mixture is **raised** (0.03 → **0.10** at +1; 0.10 → **0.28** at +4; size sd 0.30 → 0.35) because the reconciliation is now
announced; (viii) Spillover raises Uganda's proximity multiplier 1.3 → 1.4 on a belt share that rose 5.4 % → 7.8 %
(Mutwanga 36), lowers CAR's 1.2 → 1.1 (Nord-Ubangi's positive not validated, 64 days clean), keeps South Sudan's 1.2, and
fades the escapee exposures; (ix) Underreporting reads the model's updated ascertainment (0.56) and nudges the
chain-visibility (0.32 → 0.30), alert-cascade (0.43 → 0.41) and community-death (0.59 → 0.58) signals down; (x) Late
reporting raises the backlog shares 0.14 → 0.17 for both metrics.

### Track record at +1, weekly-new cases, now nineteen runs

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
| **wk49** | **474** | **470** | **1.01** |

Geometric-mean realised/forecast **0.980**, log-sd **0.160** (was 0.978 / 0.164; printed by the script from
`TRACK_RECORD`). The empirical log-sd implies a 90 % half-width of 1.645 × 0.160 = 0.26 in log space; this run's
model-based +1 band is ×0.69–1.42 of the median (log half-width ≈ 0.36; no day of the week is observed and the shock
mixture is wider), deliberately wider than the empirical error of the flat-plateau runs because the window carries a
named reporting-disruption risk (the funding halt) that the previous nine weeks did not. Directionally, the no-change null
has beaten eight of nineteen calls; the nine flat forecasts of the series (runs 10-07 to 12-02) are its nine most
accurate.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = 0.7 × 474 + 0.3 × 480 = **475.8** (`LEVEL_WEIGHTS = (0.7, 0.3)`); `level_deaths` = 0.7 × 302 +
   0.3 × 250 = 286.4. Judgment call: "now" is a blend rather than the latest week because the series' one-step noise (11 %)
   is larger than its drift; week 49 is complete and reconciles everywhere, and its step (−1.3 %) is a tenth of a noise sd.
   The last three weeks' mean (469) and the twelve-week mean (465) sit just below the blend, the seven-day run-rate
   (67.7/day = 474) on it. The same weights apply to deaths.
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × OLS slope of log(weekly cases) over the last TREND_WEEKS = 12
   weeks` = 0.5 × (+0.0046) = **+0.002**. The script prints the slope for every window: 3-week +0.022, 4-week +0.027,
   5-week +0.015, 6-week +0.005, 7-week −0.007, 8-week −0.007, 9-week −0.004, 10-week −0.005, **12-week +0.005**; the
   two-week end-point slope is +0.022. The rule written into the script: the trend window is the current regime, never
   shorter than the regime's lowest point plus its rebound — the regime began when the series left the 570–590 level in
   week 38, so the window is twelve weeks and contains the week-39 trough, which is why the long window reads +0.5 %/week
   while the three- and four-week windows (which still carry the +2.7 % / +5.7 % steps of weeks 47–48) read +2–3 %/week
   and the seven-to-ten-week windows −0.5 %/week.
   - `SHRINK_TREND = 0.5`: the no-change null has beaten eight of nineteen directional calls.
   - `G0_SD = 0.13`: the sd of the weekly log step over weeks 31–49 is 0.108; the OLS slope averages twelve weeks.
   - `PHI = 0.70`, **`G_LONGRUN = 0.0`** (unchanged). The rule that moved the attractor to −0.01 after three consecutive
     declines (run 11-18) and back to 0 when the run ended (11-25) is applied symmetrically: the two rises of weeks 47–48
     ended with week 49's −1.3 %, so no lean is earned. What would argue for a lean up: Nord-Kivu 169 → 227 → 255 → 271
     (four rises; Beni 105 → 113 → 133 at a 65.8 % CFR, Mutwanga 22 → 36, Oicha 26 → 30, Musienene 14 → 17; WHO on
     Mabalako: "record levels"), Nord-Kivu at 57 % of the week and 59.8 % on 6 Dec, the published model's Rt up to
     0.98–1.12 (30 %) with its one-week forecast at 556 and zone P(R > 1) Beni 66 % / Musienene 65 % / Katwa 63 % / Oicha
     55 % / Mabalako 52 %, WHO's expected "surge" in the seven cut-off Ituri zones once reached again (a detection
     rebound of onsets already happened), 89 % of new cases off contact lists with contacts at 75 % (NK 66 %), 74,000 +
     40,000 newly displaced into host families, Ituri's free care, the Tumaini rings. What would argue for a lean down:
     Ituri 227 → 199 → 185 → 187 with seven zones cut off (Nizi 12, Mongbwalu 12, Lita 7 in the week — the cut-off
     suppresses *reported* counts while it lasts and WHO's "surge" is conditional on access returning), the US halt of
     risk-allowance funding after 6 Dec on top of arrears, the Beni BCZ protest and the Masereka strike (a strike wave
     cuts reported counts: 41 on 7 Nov, 7 in Nord-Kivu on 13 Nov), Haut-Uélé 30 → 15 and Tshopo 10 → 1, the four silent
     provinces, SE47's latest-week zone Rt under 1 (truncated), the funeral ban and 7,499 Ervebo doses in Nord-Kivu,
     patients in isolation 1,244 → 970, the model's own +0.44 case bias (its 623 for last week saw 414) and the
     Christmas fortnight at +3 / +4. The two sides balance; with the attractor at 0 and PHI 0.7, the central path is flat
     and its lean is entirely the shrunk +0.002 prior; the opposing one-off forces are carried by the widened shock
     mixture, not by a drift.
   - `G_INNOV_SD = 0.10`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic median path is g = +0.002, +0.001, +0.001, +0.001 → cumulative factors 1.002, 1.003, 1.004, 1.005 →
   477, 477, 478, 478 expected cases on a full week; the simulated medians (474, 475, 475, 473) sit ~0.7 % below it because
   the negative-binomial and shock mixtures are right-skewed around the mean.
3. **Observation noise and the unobserved +1 week.** Reported weekly counts are negative-binomial around the path mean
   with `NB_SIZE_CASES = 80` (CV ≈ 0.11 at 475/week; daily counts ranged 51–90 this week and 48–87 last week, but the weekly
   aggregate's log steps stay at ±0.01–0.06) and a **reporting-shock mixture**: with probability `P_SHOCK = 0.25` (was
   0.20) a week's reported count is multiplied by `exp(N(0, SHOCK_SD = 0.25))` (was 0.22) — the 22 Jul WHO batch, the 22
   Aug incomplete day, the 26 Sep Mandima dump, the unpublished 3 Oct and 2 Nov days, the 40 / 97 pair of 17–18 Oct, the
   −1 seam of 12 Oct, the −10 Beni revision of 21 Oct, the 88 / 96 pair of 24–25 Oct, the +3 silent Yakoma entry of 28
   Oct, the 30–31 Oct death harmonisation / reversion, the 41 of 7 Nov, the Nord-Kivu 7 of 13 Nov, the Lubunga +2 / −2 of
   15–16 Nov, the 109 / 43 / 39 of 17–20 Nov, the 87 / 48 pair of 26–29 Nov and this week's 51 / 90 pair after 86–102
   pending Nord-Kivu samples are the precedents, and the +1/+2 windows carry named one-off events *larger* than last
   week's (§2.5): the risk-allowance halt and strike risk, the seven cut-off Ituri zones and the Likida attack, Lukaya,
   Haut-Uélé's 3 of 13 labs, Tshopo's 2 of 19 sampled, the Ituri analysis backlog on the suppressing side; the announced
   harmonisation's case-side, the backlog clearing, WHO's expected surge, the EDS backlog and funeral ban, free care, the
   provincial ledgers on the other. The shock is symmetric: the suppressing and raising events are of similar size and
   neither is certain. **No day of the +1 week is observed** (`OBSERVED_IN_WINDOW = []`): N-0207 was not uploaded at the
   cutoff, so every path simulates all seven days and the +1 band (×0.69–1.42 of the median) is wider than last week's
   (×0.71–1.39) by the widened mixture.
4. **Deaths.** (a) Organic: reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`,
   negative-binomial with `NB_SIZE_DEATHS = 50`, where `dcr` is logit-normal around `DCR_MEAN = 0.583` with
   `DCR_SD_LOGIT = 0.18` (was 0.15) and no drift (`DCR_DRIFT_PER_WEEK = 0`). **New this run**: `DCR_MEAN` is the
   recency-weighted mean of the last four weekly ratios (0.534, 0.531, 0.531, **0.634**) with `DCR_WEIGHTS = (0.5, 0.25,
   0.15, 0.10)` (most recent first) = 0.583, against the equal-weight 0.558 of the previous runs' rule and the latest week
   alone at 0.634. Judgment call: week 49's +0.10 step in the ratio is read as partly structural — Nord-Kivu (CFR 56.9 %,
   Beni 65.8 %, Katwa 64.9 %) at 57 % of new cases with 182 deaths on 271 cases; the governor's funeral / wake ban (EDS-only
   burials → more swabbed bodies, death-sample positivity 28–42 %); community deaths 64 % of the total; patients in
   isolation down 22 % (later presentation, more post-mortem confirmations); the 87 Nord-Kivu EDS alerts still carried over
   on 5 Dec that feed +1 — and partly a one-week spike (the 52 of 6 Dec is the record day; Ituri's own ratio stayed at
   0.59 = 110 / 187). `DCR_LAG_WEIGHT = 0.35` because roughly a third of a week's confirmed deaths are deaths in care of
   cases confirmed earlier (community deaths, 64 % of the total, are confirmed and counted as cases on the same day). The
   organic +1 death median is **273** (0.583 × (0.65 × 474 + 0.35 × 474) ≈ 276, less the mixtures' skew) against a level of
   286.4.
   (b) **Revision mixture** (`DEATH_REVISION_P_CUM = (0.10, 0.20, 0.25, 0.28)`, `DEATH_REVISION_SIZE = 314`,
   `DEATH_REVISION_SIZE_SD_LOG = 0.35`): on each path a reconciliation step enters the INSP cumulative death series in at
   most one horizon week, with cumulative probability 0.10 by the end of +1, 0.20 by +2, 0.25 by +3, 0.28 by +4 (a hazard
   0.10, 0.10, 0.05, 0.03), landing in that week's reported new deaths; its size is 314 × exp(N(0, 0.35)), i.e. a central
   90 % range of ~175–560 that covers the Lubero-type (+40), Mandima-type (+95), Nord-Kivu-type (+182) and Ituri (314)
   gaps. Cases are untouched (N-0169 left the Ituri case total unchanged; case-side corrections of "discordances" have
   been small in this outbreak — −10, +3, −1, −2 — and are inside the shock mixture). What changed since last run's 0.03 →
   0.10: N-0206 is the **first official notice** of a reconciliation since the reverted +314, naming Ituri and Tshopo,
   listing "la correction des discordances et la ventilation des décès non attribués" as the data pillar's main
   challenge, with a validation meeting "to be held". What keeps it well under one half: the meeting is announced but not
   dated and INSP's upload lag is ~2 days (the +1 week's SitReps are N-0207…N-0213); N-0169's step was applied and
   withdrawn within a day, so a landing may not stick to the horizon date; ventilating the 493 by zone leaves the national
   total unchanged; a correction could also be downward (duplicates), which the symmetric shock carries; thirty-seven
   reports and every international agency print the reverted series. The script prints the realised share: the revision
   landed on 0.278 of paths (0.100 / 0.198 / 0.248 / 0.278 by +1…+4).
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution, i.e. the bounds of
the central q % interval; `median` is the 0.5 quantile. Counts are rounded to integers after quantile extraction and the
ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 | 329 | 412 | **474** | 543 | 674 |
| cases | new | +2 | 287 | 388 | **475** | 581 | 775 |
| cases | new | +3 | 246 | 364 | **475** | 619 | 902 |
| cases | new | +4 | 215 | 343 | **473** | 658 | 1,045 |
| cases | cumulative | +1 | 13,169 | 13,252 | **13,314** | 13,383 | 13,514 |
| cases | cumulative | +2 | 13,499 | 13,660 | **13,795** | 13,951 | 14,227 |
| cases | cumulative | +3 | 13,782 | 14,048 | **14,280** | 14,559 | 15,067 |
| cases | cumulative | +4 | 14,031 | 14,411 | **14,763** | 15,207 | 16,045 |
| deaths | new | +1 | 191 | 240 | **282** | 338 | 595 |
| deaths | new | +2 | 169 | 230 | **285** | 363 | 611 |
| deaths | new | +3 | 147 | 216 | **283** | 372 | 580 |
| deaths | new | +4 | 128 | 203 | **279** | 388 | 627 |
| deaths | cumulative | +1 | 6,575 | 6,624 | **6,666** | 6,722 | 6,979 |
| deaths | cumulative | +2 | 6,782 | 6,881 | **6,975** | 7,111 | 7,394 |
| deaths | cumulative | +3 | 6,968 | 7,133 | **7,288** | 7,484 | 7,817 |
| deaths | cumulative | +4 | 7,133 | 7,372 | **7,593** | 7,858 | 8,326 |

(The CSV carries all nineteen quantile columns; the five shown are the ones a reader checks first. The organic death
quantiles, printed by the script, are 188 / 273 / 393 at +1 and 127 / 274 / 586 at +4 for q05 / q50 / q95.)

**Why this path.** Twelve weeks of oscillation between 383 and 508 around a mean of ~465, the last four steps −4 %, +3 %,
+6 % and −1 %, all within one noise sd; a complete and clean data week; positivity 8–20 % on ~530 samples/day; a published
Rt of 0.98–1.12 with Beni, Musienene and Katwa the zones most likely growing against a model that over-called last week
by 50 %; WHO's "continued transmission … edged up" and "450 to 480 new cases each week"; Nord-Kivu's fourth rise (Beni
133, Mutwanga 36) against Ituri's flat 187 with seven zones cut off and Haut-Uélé / Tshopo falling; the response visibly
weaker (contacts 75 %, the funding halt, Masereka, Lukaya, Likida) — which this run treats as a plateau whose engine has
moved to Nord-Kivu and whose *reporting* is now at risk from both sides (a strike wave would print a dip; the cut-off belt
and the reconciliation would print a lump), and which, by the series' own rule, has not earned a lean. The four-week
increment median is **1,923** cases (90 % 1,191–3,205) against the flat-at-476 null of 1,903 and the previous run's 1,905.

**Interval width across horizons.** The 90 % band on new cases is ×0.69–1.42 of the median at +1 and ×0.45–2.21 at +4:
the growth-rate random walk compounds (the sd of the cumulative log-growth grows roughly as √k × 0.10 on top of the g₀
uncertainty of 0.13), while the observation-noise share of the width is roughly constant; the +1 band is a full-week band
because no day is observed, and a touch wider than last run's because the shock mixture is wider. For cumulative counts
the *relative* width narrows with the anchor in the denominator (13,169–13,514 at +1 is ±1.3 %; 14,031–16,045 at +4 is
±6.8 %) even as the absolute width grows, because the anchor is observed. **Deaths are wider and right-heavy**: the organic
band is ×0.69–1.44 at +1 (smaller NB size, a wider ratio sd), and the revision mixture puts a second, broad mode ~175–560
above it carrying 10 % of the mass at +1 (the hi80 → hi90 step 455 → 595 in the CSV is where the mixture's upper mode
begins; last week 334 → 379 at 3 %) and 28 % by +4 (where, spread over four landing weeks, it widens the band rather than
splitting it: 128–627 for +4 new deaths, 7,133–8,326 cumulative). The case bands are near-symmetric in log space; no skew
is imposed beyond the mixtures' own.

**Reported death-to-case relationship.** On the organic path the implied cumulative CFR drifts from 49.7 % to 50.5 % at +4
(weekly ratio 0.583 against the cumulative 49.7 %); with the revision mass the +4 cumulative medians give 7,593 / 14,763 =
**51.4 %**, i.e. the median path carries about a third of a 314-sized step's 1.2-point CFR effect plus the higher weekly
ratio. The ratio path is held inside the observed range 0.53–0.63 of the last four weeks, leaning to its recent end.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases**: 475 → 383 → 487 → 463 → 486 → 508 → 472 → 458 → 442 → 454 → 480 → 474; log steps −0.22, +0.24, −0.05,
  +0.05, +0.04, −0.07, −0.03, −0.04, +0.03, +0.06, −0.01; twelve-week OLS slope **+0.005/week** (six-week +0.005,
  eight-week −0.007, four-week +0.027, three-week +0.022); the published model's Rt at 4 Dec is 0.98–1.12 (30 % CrI; 90 %
  0.77–1.48), growth −0.002 to +0.009/day (30 %), doubling-time intervals spanning zero; zone P(R > 1) Beni 66 %,
  Musienene 65 %, Katwa 63 %, Oicha 55 %, Mabalako 52 %, Mutwanga 49 %, Bunia 19 %; the gravity-model preprint's Cori Rt
  1.06 (0.97–1.15) at 17 Nov; the core-zone Rt paper's 0.99 (0.78–1.27) in mid-November; SE47's EpiEstim (line list to
  30 Nov, right-truncated): Mandima 1.05 / 0.83, Katwa 1.35 / 0.90, Rwampara 1.17 / 0.71, Bunia 0.80 / 0.56, Beni 0.88 /
  0.65; WHO AFRO: "high plateau since early October … no downward trend over the last eight weeks"; WHO (8 Dec): "450 to
  480 new cases each week". The doubling time on the twelve-week slope is ~150 weeks, on the three-week slope ~32 weeks —
  neither is a trend. Positivity 8–20 % on ~530 samples/day, alerts ~4,200–5,700/day, validated suspects ~360–570/day.
  **Current regime: plateau** — volatile, 383–640 for nineteen weeks and 383–508 for twelve; the last four steps are each
  within a noise sd and net to +4 % over four weeks. Nord-Kivu's engine is Beni + Mutwanga + Oicha + Musienene (+ Katwa,
  Mabalako, Masereka, Kalunguta), Ituri's Bunia + Mandima + Rwampara + Mangala + Mambasa; Haut-Uélé's focus is Watsa;
  Tshopo went quiet.
- **New deaths**: 222 → 192 → 224 → 233 → 221 → 285 → 239 → 228 → 239 → 239 → 250 → 302; log steps −0.15, +0.15, +0.04,
  −0.05, +0.25, −0.18, −0.05, +0.05, 0.00, +0.05, **+0.19**; twelve-week OLS slope +0.022/week (the week-43 spike reverted,
  the series settled at ~0.52 of cases for nine weeks and stepped to 0.64 in week 49); the death series lags cases by
  roughly a week and is noisier (daily 31–52 this week); WHO AFRO: weekly deaths "between 220 and 290 since mid-October"
  — week 49 is the first above that range. **Current regime: plateau with an upward step in the ratio** — the week-49
  level (302) is 0.19 above the previous four weeks' mean on a series whose noise sd is ~0.13, i.e. one step of one and a
  half sds, read as a capture / mix shift (funeral ban, EDS backlog, Nord-Kivu's share) rather than a new regime; with a
  pending reconciliation step in the *reported* series now at 10–28 % (§4.1 step 4b) that, if it lands, is read by the
  classifier as a reacceleration of reported deaths in that week and as an excursion thereafter.

`TP_CURRENT_REGIME = "plateau"` for both metrics.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 simulated paths of the *new* reported series (never the cumulative) and
assigns the path at each horizon to exactly one regime by the **net log change at the end of +k relative to now**,
`r_k = log(new_+k / level_now)` with `level_now` = 475.8 (cases) / 286.4 (deaths):

| regime | rule (plateau regime) | reading |
|---|---|---|
| `reacceleration` | `r_k > +TP_PLATEAU_BAND` (= +0.15, i.e. > 553 cases / > 333 deaths) | net upward: the week ends materially above today's level |
| `peak_decline` | `r_k < −0.15` (< 410 cases / < 247 deaths) | net downward: the plateau breaks into a decline |
| `plateau` | `|r_k| ≤ 0.15` **and** an intermediate week left ±`TP_EXCURSION_BAND` (= ±0.30, i.e. < 353 or > 642 cases; < 212 or > 387 deaths) | up-then-down / down-then-up: a substantial excursion that nets to zero |
| `continued_trend` | `|r_k| ≤ 0.15` with no such excursion | the plateau simply persists |

`any_substantial_change = reacceleration + plateau + peak_decline`; `continued_trend = 1 − any_substantial_change`.
Components are rounded to two decimals first and the aggregates are formed from the rounded components, so the identities
hold exactly in the CSV. `TP_PLATEAU_BAND = 0.15` is tied, as in every previous run, to the reported series' own one-step
noise (sd of the weekly log step 0.108); `TP_EXCURSION_BAND = 0.30` is two noise sds. At +1 there is no intermediate week,
so `plateau` is 0 by construction and every inside-band path is `continued_trend`. Probabilities are point-in-time (the
classification is re-done at each horizon), so they need not be monotone in k.

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.54 | 0.46 | 0.00 | 0.24 | 0.22 |
| cases | +2 | 0.34 | 0.66 | 0.04 | 0.31 | 0.31 |
| cases | +3 | 0.23 | 0.77 | 0.07 | 0.35 | 0.35 |
| cases | +4 | 0.15 | 0.85 | 0.09 | 0.38 | 0.38 |
| deaths | +1 | 0.44 | 0.56 | 0.00 | 0.29 | 0.27 |
| deaths | +2 | 0.26 | 0.74 | 0.08 | 0.33 | 0.33 |
| deaths | +3 | 0.15 | 0.85 | 0.14 | 0.37 | 0.34 |
| deaths | +4 | 0.09 | 0.91 | 0.15 | 0.40 | 0.36 |

**Reading.** At +1 the median case path (474) sits just under the level (475.8; r = −0.004), inside the ±15 % band
(410–553), which holds 0.54 of the paths (0.56 last week: the wider shock mixture moves 0.02 of the paths out of the
band); the tails are near-symmetric, **0.24 down against 0.22 up**: the attractor is 0, and the 0.02 surplus on the
downward side is the right skew of the mixtures in count space (more paths below 410 than above 553 when the median is a
touch under the level). From +2 the split is even at every horizon (0.31 / 0.31, 0.35 / 0.35, 0.38 / 0.38); by +4 the
compounding random walk has carried 0.76 of the paths out of the band in one direction or the other, `plateau`
(excursion-and-return) reaches 0.09, and `continued_trend` falls to 0.15 — the arithmetic statement that a twelve-week-old
plateau in a series with 11 % weekly noise is not expected to still look like one four weeks on. One more week of this
series is read as even between breaking down (a strike wave after the funding halt, the cut-off Ituri belt staying dark,
Ituri easing, Haut-Uélé and Tshopo quiet, the model's own high bias) and breaking up (Nord-Kivu's fourth rise with Beni at
25 a day, the backlog and cut-off zones reporting in a lump, the harmonisation's case-side, 89 % of cases off-list with
contacts at 75 %), and from +2 as even. **Deaths** at +1: 0.44 / 0.29 / 0.27 — the organic distribution alone (median 273
against a level of 286.4, r = −0.048) gives 0.50 `continued_trend`, 0.32 `peak_decline` and 0.19 `reacceleration` (printed
by the script: the organic path sits 5 % under the week-49 level because the recency-weighted ratio of 0.583 is below the
week's 0.634, so more organic paths fall under 247 than rise above 333); the revision mixture moves 0.10 of the paths at +1
into `reacceleration` (a +314 step takes a 273 week to ~590, r = +0.72), taking 0.06 from `continued_trend` and 0.03 from
`peak_decline`, net 0.44 / 0.29 / 0.27. At +2…+4 the paths on which the revision has landed and passed are classified
`plateau` (an excursion beyond ±0.30 that nets back inside the band) — the death `plateau` component (0.08–0.15) exceeds the
case one (0.04–0.09) for this reason — while the paths on which it lands in that week join `reacceleration` (0.33 → 0.36
against the cases' 0.31 → 0.38); `continued_trend` for deaths is 0.09 at +4. The regimes are defined on the reported
series, so this is the correct reading of a reporting artefact the series may now be about to carry; the organic death
dynamics are the same plateau as the cases, with the ratio leaning the organic path a few points under the record week.

**Against last run**: `any_substantial_change` for cases moves 0.44/0.63/0.76/0.84 → **0.46/0.66/0.77/0.85** (the wider
shock mixture; the tails balanced at every horizon); for deaths 0.50/0.68/0.81/0.87 → **0.56/0.74/0.85/0.91**, the +1
tails now 0.29 / 0.27 as the organic median moved to 5 % under the level and the revision share rose 0.03 → 0.10.

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every Numbers path, a weekly importation hazard per neighbour and integrates it:

- **Base rate** `base = (SPILL_PRIOR_EVENTS + SPILL_OBS_EVENTS) / (SPILL_PRIOR_CASES + SPILL_OBS_CASES)` = (2 + 1.9) /
  (3,470 + 10,540) = **2.78 × 10⁻⁴ export events per DRC confirmed case** (was 2.88 × 10⁻⁴) — a Gamma-Poisson posterior
  mean. Prior: the Kivu 2018–20 outbreak produced two export events to Uganda in 3,470 cases. Likelihood: this outbreak has
  produced **1.9 weighted events** (unchanged: the Kenyan index 1.0, the Nigerian case 0.5, the Mutwanga patient who died in
  Uganda 0.4; nothing new on any of them this week) over the ~10,540 confirmed cases since Uganda's last import (16 Jul;
  cumulative ~2,300 then → 12,840 now). No new export event occurred 30 Nov – 9 Dec: WHO DON 632 (4 Dec), ECDC (3 Dec),
  UKHSA (3 Dec), US CDC (8 Dec) and IOM (SitRep 29: 0 confirmed via screening in DRC, South Sudan, Uganda, Kenya, Burundi
  or Ethiopia) list the same countries; Nigeria's chain closed on 7 Dec; Kenya's countdown runs to 23 Dec; the one
  suspected import of the previous window (JKIA, 29 Nov) tested negative; no neighbour reported a suspect (§6.3). Uganda's
  own May–July episode (15 imported + 5 locally acquired confirmed cases, outbreak over 27 Aug) is *not* counted in the
  likelihood because it was concurrent with the DRC declaration; it is what defines Uganda's destination share and
  onward-transmission probability.
- **Current weekly hazard** `H_i,now = base × level_cases × SPILL_DEST_SHARE_i × SPILL_PROXIMITY_i`, so Uganda's is
  2.78e-4 × 475.8 × 0.55 × 1.4 = **0.102/week** (a 33 % four-week cumulative probability on a flat DRC path before the
  realised exposures; last run 0.097/week). On each path the hazard scales with the simulated national weekly cases (`new_c /
  level_cases`); the provincial mix is held at its current value (the descriptive border shares from `BORDER_PROVINCES` are
  Uganda 0.68, Rwanda 0.19, South Sudan 0.07, Tanzania 0.04, Burundi 0.03, Zambia 0.03, Angola 0.02, CAR 0.005, RoC 0.001 —
  Rwanda's and Uganda's rose with Nord-Kivu's share).
- **Border-belt proximity multiplier** (`SPILL_PROXIMITY`; 1.0 unless named). The hazard is proportional to *national*
  weekly cases, so a change in *where* the cases are relative to a border is invisible to it; this factor carries what changed
  inside the national count. The script computes the border belt's share of national incidence from `BORDER_BELT_WEEKLY`:
  Uganda's belt (Mutwanga, Aru, Mahagi, Ariwara, Tchomia) rose from **5.4 % of national incidence in week 48 to 7.8 % in
  week 49** (Mutwanga 22 → 36 with 10 and 9 on the weekend, Mahagi 0 → 1 after 25 silent days, Aru 1 → 0, Ariwara 3 → 0;
  Tchomia 0); South Sudan's (Aru, Dungu, Watsa) eased 1.9 % → **1.7 %** (Watsa 8 → 8, Aru 1 → 0); CAR's (Wapinda, Dakwa,
  Yakoma, Bosobolo) stayed at 0 for a fourth week. The multipliers are **Uganda 1.4 (was 1.3), South Sudan 1.2 (unchanged),
  CAR 1.1 (was 1.2)**. Uganda's 7.8 % is back at the 7.9 % of week 45 that carried 1.4; what else keeps it there: Kasindi
  commune at 96 confirmed with 17 of 22 Mutwanga health areas affected and two private facilities only suspended on 27 Nov,
  Beni at 133 a week, the gravity-model preprint naming Kamango (the Nord-Kivu zone on the Bundibugyo-district border)
  among the zones most likely to be newly affected, the two Kasindi escapees still unaccounted for; against it the closed
  Bunagana / Kisoro crossings, Uganda's 25 Oct rules (non-essential DRC nationals returned, 21-day quarantine for
  returnees, no transit) and IOM's 40,377 Uganda screenings with 3 alerts and 0 confirmed. South Sudan stays at 1.2 for
  Watsa's persistence ("la transmission persiste notamment à Watsa"; PoC alerts at Aungba and Pont Kibali), the Rungu
  population flight after an armed incursion, the un-swabbed corpses at Ariwara / Ombayi, the four Haut-Uélé escapees, and
  the OCHA snapshot (4 Dec) that armed groups "damaged EVD screening facilities" in Morobo and an INGO suspended health
  services in Yei. CAR eases to 1.1: Nord-Ubangi has 0 contacts under follow-up and 64 days without a table entry, the
  Ministry lists it among the provinces > 42 days clean, the 28 Nov Radi-one positive was not validated (all later samples
  negative, a GeneXpert installed at Yakoma), and CAR's only 2026 suspect was dengue; the unresolved 11 / 2 provincial
  tally and Wapinda's unserved cluster are what keep it above 1.
- **Destination shares** (`SPILL_DEST_SHARE`, sum to 1 over the nine neighbours plus "other"; all unchanged this run):

| destination | share | rests on |
|---|---|---|
| Uganda | 0.55 | the only neighbour with realised precedent (2019 ×2; 2026 ×15 imports) and the staging country of both October exports; Mutwanga 36 (10 / 9 on 5–6 Dec), Kasindi 96 confirmed, 17 of 22 Mutwanga health areas affected, Beni 133, Oicha 30, Mahagi +1, Kamango named by the gravity model; shaded by the closed crossings, the 25 Oct and 19 Nov measures, IOM's 0 confirmed at Uganda PoEs and the fact that both October exports were *confirmed* outside the neighbour set |
| other | 0.10 | Kenya-type and Nigeria-type air exports and medevacs; both chains closed (Nigeria over 7 Dec); the JKIA negative shows the channel is watched |
| South Sudan | 0.09 | Watsa 20 → 28 (Durba / Doko) with PoC alerts, Pawa 2, Wamba 2, Rungu's flight, the Ariwara / Ombayi corpses, four escapees; Morobo's screening facilities damaged and surveillance points closed (OCHA 4 Dec), Yei's INGO health services suspended; readiness 72.5 %, "can detect but cannot yet contain"; the Nature Health importation model ranks South Sudan first of 46 countries; IOM 215,391 screenings, 70 alerts, 0 confirmed |
| Central African Republic | 0.08 | Nord-Ubangi 0 for a fourth week on the national table, 0 contacts, the 11 / 2 provincial tally unresolved, Wapinda's cluster unserved; CAR's ministry "maintient sa vigilance" (8 Dec); IOM mobility mapping at Gbadolite 3–6 Dec |
| Rwanda | 0.07 | Kibirizi / Kanyabayonga at one case; Kayna, Alimbongo and Goma silent (Goma 119 d); the Graben's displaced moving toward Kirumba / Kayna; Karisimbi named by the gravity model; Rwanda's five equipped PoEs with mini-PHEOCs at Gatuna / La Corniche, the 30-day DRC-travel entry bar; 540 Rwandans returned from DRC (KT Press 3 Dec, screening content unknown) |
| Republic of the Congo | 0.04 | Ubangi river corridor from Nord-Ubangi (0) and Sud-Ubangi (64 days clean); health-worker vaccination since 16 Nov; the Nature Health model's low-risk quartile |
| Burundi | 0.03 | Sud-Kivu silent since 29 May (184 d); the Gatumba influx (≥ 6,000 by 30 Nov, 1,725 in 72 h per IRC) comes from Uvira (never a case), Gatumba closed to Congolese 30 Nov – 2 Dec then reopened with no Ebola screening reported; IOM 42,969 screenings, 0 alerts; the JKIA traveller was Burundian and negative; the Bujumbura death of 5 Nov has no trace anywhere (unresolved rumour) |
| Tanzania | 0.02 | Priority 2; "no Ebola in Tanzania" (MoH 21 Oct), nothing since |
| Zambia | 0.01 | Priority 2; nothing since May |
| Angola | 0.01 | Priority 2; nothing since September |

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
  - **Kasindi escapees of 30 Oct**: a sixth week without any report of recapture or crossing; only an onward chain could
    still surface: import 0.0025 → **0.0015** (0.70, 1.00, 1.00, 1.00); local 0.0025 → **0.0015** (0.55, 0.90, 1.00, 1.00).
  - **Haut-Uélé's four escapees of 22 Nov** (South Sudan; confirmed by N-0192's wording — Pawa, Wamba and a Watsa
    community-CTE suspect): no follow-up in N-0193…N-0206; the incubation window for the escape date runs to ~13 Dec:
    0.003 → **0.002**, timing (0.70, 1.00, 1.00, 1.00).

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.101 / 0.192 / 0.274 / 0.349 | 0.013 / 0.047 / 0.078 / 0.105 |
| South Sudan | 0.016 / 0.031 / 0.046 / 0.061 | 0.002 / 0.009 / 0.015 / 0.022 |
| Central African Republic | 0.012 / 0.024 / 0.036 / 0.048 | 0.002 / 0.007 / 0.013 / 0.018 |
| Rwanda | 0.009 / 0.019 / 0.029 / 0.039 | 0.001 / 0.003 / 0.006 / 0.008 |
| Republic of the Congo | 0.005 / 0.011 / 0.016 / 0.022 | 0.001 / 0.003 / 0.005 / 0.007 |
| Burundi | 0.004 / 0.008 / 0.012 / 0.017 | 0.001 / 0.002 / 0.004 / 0.006 |
| Tanzania | 0.003 / 0.005 / 0.008 / 0.011 | 0.000 / 0.001 / 0.002 / 0.003 |
| Zambia | 0.001 / 0.003 / 0.004 / 0.006 | 0.000 / 0.001 / 0.001 / 0.002 |
| Angola | 0.001 / 0.003 / 0.004 / 0.006 | 0.000 / 0.001 / 0.001 / 0.002 |
| **ANY_NEIGHBOUR** | **0.146 / 0.271 / 0.378 / 0.469** | **0.020 / 0.072 / 0.120 / 0.164** |

**How the DRC trajectory enters each neighbour's number.** Every hazard is proportional to the simulated national weekly
cases on that path, so the flat central path leaves the four-week cumulative hazard at its current-level value, and the
`reacceleration` tail (0.22–0.38 of paths) is where most of the importation mass sits; the `peak_decline` tail lowers it.
Uganda is driven by Nord-Kivu + Ituri (Beni 133, Oicha 30, Musienene 17; Mutwanga / Kasindi at the crossing, 7.8 % of
national incidence this week after 5.4 %; Mahagi 1, Aru, Ariwara and Tchomia 0), Rwanda by southern Nord-Kivu (Kibirizi 1
and silent, Lubero 3, Kayna and Alimbongo silent, the Graben's displaced) and Sud-Kivu (silent), South Sudan by
Haut-Uélé (Watsa 8, Pawa 2, Wamba 2, Isiro 1) and northern Ituri (Aru, Ariwara 0), CAR and RoC by Nord-Ubangi's two zones
(0; the 11 / 2 tally), Bas-Uélé and Sud-Ubangi (silent). Uganda's numbers decompose as: base hazard 0.102/week (0.10 at +1
→ 0.33 at +4 on the central path) ⊕ 30 Oct escapees import 0.001 → 0.0015 ⊕ their local 0.0008 → 0.0015.

**What moved versus last run.** Uganda's `imported_case` edges up (0.097 → **0.101** at +1; 0.338 → **0.349** at +4): the
higher proximity multiplier (belt 5.4 % → 7.8 %) and the 0.8 % higher level outweigh the lower base rate (more cases, no
new event) and the faded exposure. `ANY_NEIGHBOUR` imported_case at +4 is 0.469 (last run 0.466); South Sudan 0.063 →
**0.061** (base rate, faded exposure; multiplier kept); CAR 0.054 → **0.048** (multiplier 1.2 → 1.1); Rwanda 0.040 → 0.039;
every other neighbour is within ±0.001 of last run. **Drivers not assessed**: whether the two Kasindi escapees or
Haut-Uélé's four have been found (no report by the cutoff); the Yei alert's result (still none; WHO's recommendation to
test greater-Yei BVD-negative alerts for yellow fever suggests it was negative, but that is inference); whether Morobo's
screening centre reopened; the Nord-Ubangi 11 / 2 tally's provenance; whether Kibirizi's case has links across the
Bunagana / Rutshuru axis; where the Graben's displaced go; Uganda-side alert or contact counts (the ministry posted nothing
on Ebola in November or December); IOM flow monitoring for 30 Nov – 6 Dec (SitRep 30 not out); any CAR, Rwandan,
Congolese, Zambian or Angolan December surveillance count (none found); Ebola screening of the Gatumba influx (none
reported).

### 6.3 Neighbour-by-neighbour evidence, 2–9 Dec (sources with publication dates)

| country | confirmed / suspected case? | evidence |
|---|---|---|
| Uganda | **No** | US CDC (8 Dec): 20 confirmed / 2 deaths + 1 probable, "no reported active cases", last confirmed case released 16 Jul; UKHSA case-locations page (3 Dec): outbreak over 27 Aug, 15 of 20 imported; IOM SitRep 29 (4 Dec): 40,377 screenings, 3 alerts, 2 bodies intercepted, 0 confirmed; Uganda MoH press-statements page (checked 9 Dec): newest Ebola statement 25 Oct (border restricted to essential travellers, DRC nationals returned, 21-day quarantine, no transit; three Ugandan-run CTEs in DRC + Bulongo); Bunagana still closed; no Nov/Dec suspected case report in New Vision, Nile Post, Daily Monitor or the Observer. https://www.cdc.gov/ebola/situation-summary/index.html · https://www.gov.uk/guidance/ebola-and-marburg-haemorrhagic-fevers-outbreaks-and-case-locations · https://health.go.ug/press-statements/ · https://health.go.ug/download/statement-by-minister-of-health?download=1 |
| South Sudan | **No** (no confirmed case ever; Yei alert unresolved) | IOM SitRep 29: 215,391 screenings, 70 alerts, 0 confirmed; OCHA access snapshot for November (4 Dec): "In Morobo County, armed groups damaged EVD screening facilities … closing surveillance points"; an INGO suspended health services in Yei; Eye Radio (25 Nov): the Morobo centre attacked 22/23 Nov, three abducted; Eye Radio (4 Dec): the minister seeks support to send staff to DRC for experience; WHO AFRO (12 and 20 Nov): readiness 72.5 %, 76 alerts by 30 Oct all investigated, "can detect BVD but cannot yet contain it safely"; the Morobo fatal case was yellow fever (Radio Tamazuj, 10 Nov). https://www.unocha.org/publications/report/south-sudan/south-sudan-humanitarian-access-snapshot-november-2026 · https://eyeradio.org/three-civilians-abducted-in-attack-on-ebola-screening-centre-in-morobo/ · https://eyeradio.org/govt-seeks-support-to-send-health-workers-to-dr-congo-for-ebola-experience/ · https://afro.who.int/countries/south-sudan/news/south-sudan-strengthens-readiness-bundibugyo-virus-disease |
| Central African Republic | **No** | Oubangui Médias (8 Dec): "la Centrafrique maintient sa vigilance"; (23 Nov) ministry calls for vigilance at PoEs; the only 2026 suspect (30 Sep) was dengue; AFP (29 Oct): screening of Oubangui-river crossers at Bangui; Nord-Ubangi (DRC side) 10 / 1 unchanged, Radi-one positive never validated, GeneXpert at Yakoma. https://oubanguimedias.com/2026/12/08/ · https://www.boursorama.com/actualite-economique/actualites/ebola-la-centrafrique-renforce-les-controles-a-sa-frontiere-avec-la-rdc-36a9723ed8a38f234d1346af236585ed |
| Rwanda | **No** | IOM SitRep 29: five PoEs equipped, mini-PHEOCs at Gatuna and La Corniche functional; Uganda–Rwanda Katuna simulation 10–12 Nov; the 30-day DRC-travel entry bar (MoH notice, 22 May) still in force; KT Press (3 Dec): 540 Rwandans returned from DRC; no New Times / IGIHE Ebola item in Nov–Dec. https://www.moh.gov.rw/news-detail/notice-on-enhanced-ebola-prevention-measures · https://www.ktpress.rw/2026/12/dr-congo-has-traced-only-27-of-750000-suspected-ebola-contacts/ |
| Republic of the Congo | **No** | nothing dated Nov–Dec; Beach / Maya-Maya screening (WHO, July); the Nature Health importation model's low-risk quartile. |
| Burundi | **No** | IOM SitRep 29: 42,969 screenings, 0 alerts; Iwacu (9 Nov): three suspects tested negative nationally, six clandestine lake entry points at Rumonge; SOS Médias (2–3 Dec): ≥ 6,000 received near Gatumba / Buganda by 30 Nov after the FRN took Luvungi, Gatumba closed to Congolese 30 Nov – 2 Dec then reopened, no Ebola screening mentioned; IRC (3 Dec): 1,725 crossed in 72 h, refugee population 153,000; Kenya MoH (30 Nov – 1 Dec): the JKIA traveller, a Burundian, tested negative; INSP: Sud-Kivu PoEs 0 alerts, UNHCR repatriated 1,008 Congolese from Burundi on 26 Nov; the 5 Nov Bujumbura death: nothing found in any Burundian or international source. https://www.iwacu-burundi.org/region-sud-rumonge-la-menace-de-la-maladie-a-virus-ebola-est-bien-reelle/ · https://www.sosmediasburundi.org/2026/12/03/burundi-rdc-gatumba-rouvre-aux-congolais-apres-sa-fermeture-temporaire-sur-fond-de-tensions-autour-duvira/ · https://www.sosmediasburundi.org/en/2026/12/02/burundi-fighting-between-the-frn-the-fardc-and-their-allies-forces-more-congolese-families-to-flee-to-bukinanyana/ · https://www.rescue.org/press-release/burundi-sees-largest-influx-refugees-year-1725-people-mostly-children-flee-conflict · https://allafrica.com/stories/202612010079.html |
| Tanzania | **No** | MoH (21 Oct): "no Ebola disease in Tanzania", Travel Advisory 18 in force; the "Mwanza case" page (early Oct) unreachable and contradicted by every official list — treated as false; no Nov–Dec item in The Citizen / Daily News / Mwananchi. https://thechanzo.com/2026/10/22/tanzanias-ebola-alert-stays-in-place-as-kenyas-case-total-rises-to-nine/ |
| Zambia | **No** | nothing since the MoH statement of 29–30 May (two negatives); screening at five formal crossings (ZNPHI). https://poe-screening.znphi.co.zm/welcome/points-of-entry.html |
| Angola | **No** | nothing Angola-specific in Nov–Dec; Lunda Norte: "any case is ruled out" (ANGOP, Sep). https://allafrica.com/stories/202609090718.html |
| Kenya (precedent) | No new case since 19 Oct | countdown day 28 on 9 Dec, end expected 23 Dec; > 810,000 screened at 26 PoEs; the JKIA scare negative; IOM 92,338 screenings, 1 alert. https://nairobileo.co.ke/news/article/31782/govt-issues-update-on-suspected-ebola-case-at-jkia |
| Nigeria (precedent) | **Outbreak declared over 7 Dec** | 62 contacts, 13 symptomatic all negative, ~775,000 screened since June; WHO AFRO release 8 Dec. https://www.afro.who.int/countries/nigeria/news/nigeria-ends-ebola-outbreak-after-stopping-further-transmission |
| New countries | **None** | WHO DON 632 (4 Dec), US CDC (8 Dec), ECDC (3–4 Dec), UKHSA (3 Dec), IOM (4 Dec), Africa CDC (3–7 Dec), WHO Geneva briefing (8 Dec: Smallwood warns the outbreak could expand "within and beyond the borders of DRC", names no neighbour). https://transcripts.un.org/en/briefing/geneva/2026-12-08 |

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
| epiforecasts confirmed / modelled infections | 0.56 (was 0.55) | 0.50 | 8 Dec build (data cut 4 Dec): `p_drc_national` 30 % 0.509–0.615, 60 % 0.458–0.687, 90 % 0.374–0.83; cumulative infections 30 % 24,565–29,106 against 12,668 confirmed (ratio 0.44–0.52, which includes the ~5 % still pending at the cut) |
| epiforecasts onset-triangle ascertainment | 0.40 (unchanged) | 0.50 | "median modelled ascertainment" 30 % 0.367–0.434, 60 % 0.328–0.48, 90 % 0.272–0.559 (8 Dec build) |
| MoH "confirmed = one third of all cases" | 0.35 | 0.60 | AP, 13 Oct; no newer statement; ECDC (3 Dec): "likely … larger than currently reported"; WHO (8 Dec) on Bafwasende: "silent … but we don't believe there to be none"; US CDC: suspected cases and deaths "temporarily excluded from the count" |
| chain visibility | 0.30 (was 0.32) | 0.60 | Africa CDC (3–4 Dec): ~200,000 of ~750,000 expected contacts identified (27 %), 11 % of new cases were listed contacts, > 1,000 lost in November; WHO (8 Dec): > 1,000 contacts lost in Nizi, seven Ituri zones cut off; WHO AFRO SR29: one confirmed case in three identified only after death (33 %, "not improved since October"), contacts seen 79.1 % (NK 73.2 %), "more than one in five contacts not reached each day"; national 75.0 % at the anchor (NK 66.4 %) after the Ituri list clean-up; 64 % of the week's deaths swab-positive community deaths |
| alert cascade | 0.41 (was 0.43) | 0.50 | INSP SE41: 61.2 % of validated alerts tested × ~0.75 share of true cases that raise an alert; week 49: seven Ituri zones "presque totalement coupées" (Nizi 18 of 20 facilities closed, no samples to the lab), Likida (7 Dec) suspending response around Nizi again, Tshopo 2 of 19 suspects sampled and 0 of 12 EDS, Haut-Uélé 3 of 13 labs, the Ituri analysis backlog, Kasenyi unreachable, WHO AFRO 49.5 % of suspects isolated within 24 h, 361 validated vs 150 transferred on 6 Dec, Bafwasende silent, PoCs down, 7 bodies moved without swab, the Masereka strike and the risk-allowance halt; counter-signals: samples 443–631/day, alerts 4,200–5,700/day, positivity 8–20 %, free care in Ituri from 30 Nov, the funeral ban, 80 EIR workers for Aru / Mahagi, new labs planned |
| CFR coherence | 0.60 (unchanged) | 0.50 | observed confirmed CFR 49.7 %, delay-corrected 48.3 % (45.2–51.4), structural 30 % 0.49–0.54 (90 % 0.41–0.62), vs the PARTNERS arms' 21 % mortality, the HCW cohort 28 % and historical BDBV 30–50 %; given death reporting ~0.73, a true CFR of 35–45 % implies rr_c ≈ 0.6–0.7 |

**Deaths** (`UR_SIGNALS_DEATHS`):

| signal | implied rr | logit sd | rests on |
|---|---|---|---|
| epiforecasts `death_ascertainment` | 0.89 (unchanged) | 0.45 | 30 % 0.877–0.912, 60 % 0.849–0.93, 90 % 0.793–0.953 (8 Dec build, data cut 4 Dec, fitted on the un-harmonised series) |
| community-death capture | 0.58 (was 0.59) | 0.50 | 194 of the week's 302 stated deaths (64 %) swab-positive community deaths; WHO AFRO SR29: safe burials 90.0 % of 1,374 (target 94.6 %), refusals 63 → 83, post-mortem positivity 21.9 %; Nizi: burials suspended, staff "burying patients behind the hospital, sometimes under gunfire" (WHO 8 Dec); 7 bodies moved without swab (3 Dec); a coffin forced open at Munoli-Kasinga (4 Dec); Ituri EDS failures 11–19 a day (19–23 %); NK EDS alerts carried over 65 and 87; Tshopo 0 of 12 EDS; Haut-Uélé's un-swabbed corpses; the Lubero ledger +40 and Musienene +22 deaths above INSP; counter: the funeral ban with EDS-only burials and police-escorted burials at Bundji, NK 92.5 % EDS on 3 Dec, the record 52 of 6 Dec (more bodies swabbed, not fewer); an unswabbed or un-alerted community death is never counted (DRC reports zero probable deaths) |
| excess-grave satellite analysis | 0.55 (unchanged) | 0.60 | Reuters (23 Nov, restated 29 Nov): Bunia 1,077 excess deaths vs 707 official by early November (> 50 % above), ~7× in June, ~2× in September; Mongbwalu's main cemetery 25 % above the official toll by August; WHO: "evidence that a proportion of cases and deaths were never detected"; Muyembe: the early gap "logical". Excess all-cause deaths include indirect and non-Ebola deaths and Bunia is the worst-hit town, so the implied confirmed-death capture (~0.5–0.7 in Bunia) is read as 0.55 nationally with a wide sd; no December follow-up found |
| CFR coherence | 0.68 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ≈ 0.45 and true CFR 35–45 % |

Signals that could **not** be assessed: any serosurvey; health-service utilisation after October (WHO AFRO's DHIS2
analysis of a 33 % utilisation drop covers Jan–Oct); the share of suspected cases never tested after the SE41 window;
deaths still pending among recent cases (handled by the lag mix in Numbers, not here); the composition of the Lubero
(+27 / +40), Mutwanga (+7 / +7) and Nord-Kivu (+97 / +182 at 26 Nov) provincial surpluses and of the 493 unallocated Ituri
CTE deaths (probable deaths counted locally, confirmed deaths awaiting national entry, or double counts); what the
announced Ituri / Tshopo reconciliation will find; how much of Bunia's excess mortality is indirect; the fate of the
dispersed Djugu / Nizi contacts (> 1,000 lost) and the > 1,000 lost after Cantine-Aloya; whether the seven cut-off zones'
onsets are being counted at all (the SitRep still prints Nizi 12 / Mongbwalu 12 / Lita 7 for the week).

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.290 | 0.381 | **0.447** | 0.517 | 0.614 |
| cases | underreporting_rate | 0.386 | 0.483 | **0.553** | 0.619 | 0.710 |
| cases | underreporting_factor | 1.63 | 1.94 | **2.24** | 2.63 | 3.45 |
| deaths | reporting_rate | 0.563 | 0.665 | **0.728** | 0.782 | 0.846 |
| deaths | underreporting_rate | 0.154 | 0.218 | **0.272** | 0.335 | 0.437 |
| deaths | underreporting_factor | 1.18 | 1.28 | **1.37** | 1.50 | 1.78 |

Posterior logit mean/sd: cases −0.212 / 0.411; deaths +0.984 / 0.438 (computed from the signal tables above by
`reporting_rate_draws`).

**Reading and reconciliation.** The case rate moves 0.452 → **0.447**: the model's `p_drc_national` is read one notch higher
(0.56) while the chain-visibility and alert-cascade signals pull down for Africa CDC's 27 % contact-identification figure,
the cut-off Ituri belt and Tshopo's untested suspects — the net is a small move down. Death reporting moves 0.730 →
**0.728**: the community-death signal eases to 0.58 for the suspended burials in Nizi, the un-swabbed bodies and the
lengthening EDS queue, against the model's 0.89 and the funeral ban's extra swabs. Implied true burden at the anchor: 12,840
/ 0.447 ≈ **28,700 infections** (inside the model's 30 % CrI 24,565–29,106 at the 4 Dec cut, which is two days and ~170
confirmed cases earlier) and 6,384 / 0.728 ≈ **8,770 deaths**, an **implied true CFR of 30.5 %** — at the low end of the
historical BDBV range (30 % in 2007, 50 % in 2012), above the PARTNERS arms' 21 % and consistent with the health-worker
cohort's 28 %. If the announced reconciliation adds confirmed deaths, they are deaths that exist in a provincial or CTE
register — pending reports, which belong to late reporting (§8, §9.3); on their arrival the *reported* death count rises
without the true count changing, i.e. the death reporting rate as nowcast here (ever reported ÷ true) already counts them
as eventually reported; the graves that no one swabbed in Nizi this fortnight are the part that never arrives.

---

## 8. Late reporting (recent-week backfill, cohort = week 49 by onset / by date of death)

### 8.1 Method

`simulate_late` draws, for each of 40,000 scenarios, a delay distribution and simulates a cohort of 400 *eventually
reported* events whose occurrence dates are uniform over the seven days of the week; it then computes the share reported
by the week's end and by 7, 14, 21, 28 days after it. `unreported_this_week` = 1 − share reported by day 0;
`late_report_fraction_+k` = share arriving during week +k; `still_unreported_+k` = share not yet reported at the end of week
+k. On every scenario `unreported_this_week = Σ late_+k + still_+4` and `still_+k = unreported_this_week − Σ_{j≤k} late_+j`
hold exactly; the CSV quantiles are taken across scenarios, so the identities hold only approximately for the medians (the
script prints the gap: +0.009 for cases, +0.012 for deaths). Never-reported cases are excluded by construction — they belong
to §7.

Delay for **cases** (onset → confirmed report), all named parameters:

- Fast component: Gamma with mean `LR_CASE_DELAY_MEAN = 7.0` days (unchanged; scenario-varied by `exp(N(0, 0.15))`) and shape
  `LR_CASE_DELAY_SHAPE = 2.2`. Rests on the published model's estimate of the **share of eventual reports within 7 days of
  onset, 30 % 0.541–0.558, 90 % 0.515–0.585 (build 8 Dec, data cut 4 Dec; unchanged for the fifth week)**, WHO AFRO
  SitRep 29's DHIS2 extract (onset-to-report median 5 days, 90th percentile 14 days; weeks 46–48 "still incomplete"), the
  model's expectation of ~300 (187–443) reports of pre-cut-off onsets in the coming week, and SE47's EpiEstim table whose
  7-day delay correction multiplies the latest week's zone counts by ~4–14; the mixture below reproduces a 7-day share of
  ~0.52.
- Backlog component: with scenario probability `LR_CASE_BACKLOG_P = 0.17` (was 0.14; varied ×`exp(N(0, 0.5))`) the delay is
  instead Gamma(2, mean `LR_CASE_BACKLOG_MEAN = 21` days): retrospective investigation of community clusters, sample
  backlogs and data harmonisation — N-0206 names an Ituri analysis backlog ("résorber le retard dans l'analyse des
  échantillons") after Nord-Kivu's 86–102 pending samples of 2–3 Dec and the Mangala +14 batch of 5 Dec; seven Ituri
  zones have been cut off for ~2 weeks with no samples reaching the lab and WHO expects "a surge" when access returns —
  week-49 onsets there will be confirmed late, not never, if the patients survive to be found; Haut-Uélé's 3 of 13 labs,
  Tshopo's 2 of 19 suspects sampled, Bas-Uélé's 22 pending samples, the Masereka strike and the risk-allowance halt
  (strikes defer confirmations); against it Ituri's labs at 15/15, new labs planned at Fataki / Bambu / Mangala, free care
  in Ituri. Late confirmations enter the INSP series as *new* cases on the entry date, so they never revise the truncated
  week — the right-truncation is invisible on the report-date basis and must be read on the onset basis, which is what
  this block does.

Delay for **deaths** (death → confirmed-death report): fast Gamma mean `LR_DEATH_DELAY_MEAN = 3.3` (×`exp(N(0, 0.20))`),
shape 1.6; backlog p = **0.17** (was 0.14), mean 21 days. In-care deaths of confirmed cases (36 % of deaths this week) are
reported the next day; community deaths are confirmed by post-mortem swab in 1–4 days, with the EDS tables' queue
*lengthening* this week (Nord-Kivu 65 alerts carried over on 2 Dec and 87 on 5 Dec, Ituri 7–14 carried over with 11–19
failures a day, Tshopo 0 of 12 EDS on 4 Dec, Nizi's burials suspended, 7 bodies moved without swab, Haut-Uélé's un-swabbed
corpses) as the visible queue. The backlog share rises because that queue is longer than last week's, the Lubero ledger
runs +40 and the Nord-Kivu ledger +182 above INSP, and the 493 CTE deaths are still "en cours de ventilation" with the
exercise now officially under way; those are deaths of earlier cohorts, but the channel that produced them is open to the
week-49 cohort too. The Reuters grave analysis says part of the gap is never recovered — that part is §7's, not this
block's. Deaths remain **faster** than cases (7-day share 0.85): a death is an event with a swab, an onset is a date
recalled at investigation.

Signals not assessed: INSP's onset-basis curve carries no cumulative *n*, so the level of the onset triangle cannot be
measured from the primary source; the 14/21/28-day shares are not published by the model (only the 7-day share), so the
tail shape is this run's; how long the Ituri cut-off and a possible strike wave last inside the window (access or a
settlement in +1 shifts confirmations back into +1); whether the Ituri backlog samples are week-49 onsets; whether the
reconciliation changes the CTEs' reporting line.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.693 | 0.748 | **0.780** | 0.812 | 0.855 |
| cases | late_report_fraction | +1 | 0.387 | 0.438 | **0.465** | 0.492 | 0.525 |
| cases | late_report_fraction | +2 | 0.118 | 0.155 | **0.182** | 0.210 | 0.245 |
| cases | late_report_fraction | +3 | 0.030 | 0.047 | **0.062** | 0.080 | 0.108 |
| cases | late_report_fraction | +4 | 0.010 | 0.020 | **0.027** | 0.037 | 0.057 |
| cases | still_unreported_fraction | +1 | 0.195 | 0.262 | **0.312** | 0.365 | 0.453 |
| cases | still_unreported_fraction | +2 | 0.062 | 0.095 | **0.125** | 0.162 | 0.235 |
| cases | still_unreported_fraction | +3 | 0.027 | 0.045 | **0.062** | 0.088 | 0.135 |
| cases | still_unreported_fraction | +4 | 0.012 | 0.025 | **0.035** | 0.050 | 0.083 |
| deaths | unreported_this_week | 0 | 0.412 | 0.485 | **0.537** | 0.593 | 0.672 |
| deaths | late_report_fraction | +1 | 0.290 | 0.338 | **0.370** | 0.403 | 0.447 |
| deaths | late_report_fraction | +2 | 0.030 | 0.050 | **0.068** | 0.088 | 0.123 |
| deaths | late_report_fraction | +3 | 0.012 | 0.022 | **0.032** | 0.047 | 0.075 |
| deaths | late_report_fraction | +4 | 0.005 | 0.013 | **0.020** | 0.032 | 0.052 |
| deaths | still_unreported_fraction | +1 | 0.075 | 0.118 | **0.155** | 0.208 | 0.315 |
| deaths | still_unreported_fraction | +2 | 0.037 | 0.062 | **0.088** | 0.125 | 0.203 |
| deaths | still_unreported_fraction | +3 | 0.022 | 0.037 | **0.055** | 0.080 | 0.130 |
| deaths | still_unreported_fraction | +4 | 0.012 | 0.022 | **0.035** | 0.050 | 0.083 |

**Reading.** Just over three-quarters of the week-49 onset cohort's eventual confirmed reports had not been made by Sunday
6 Dec — because with a mean onset-to-confirmation delay of ~7 days an onset on the Thursday of the week has roughly a
one-in-four chance of being confirmed by Sunday and an onset on the Sunday almost none. Just under half the cohort arrives
during the +1 week, another 18 % in +2; 3.5 % arrives after four weeks (the backlog component, up from 3.0 % last week).
Deaths are less truncated (54 % unreported at week end, 15.5 % after one more week). The values are within ±0.01 of last
run's at the medians except where the backlog share moved them (still_unreported +2…+4 up 0.01–0.02; the deaths'
`unreported_this_week` up 0.015). The right-truncation magnitude is large in fraction terms but modest in *count* terms
for the report-date series the Numbers block forecasts, because the report-date series is by construction complete (see
§9.4).

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points
Same 40,000 paths. The regime probabilities in §5 are the shares of paths whose *new* reported cases (deaths) at the end of
+k fall in each regime zone; the median is never classified alone. Check: at +1 the median case path (474) has
r = log(474 / 475.8) = −0.004, inside the ±0.15 band, and `continued_trend` (0.54) is indeed the largest component; the
near-even 0.24 / 0.22 tail split is the zero attractor with a full simulated week (no day known) and the count-space skew;
at +4 the median (473) has r = −0.006, still inside the band, but `continued_trend` is only 0.15 because the band holds the
median and little else once the random walk has compounded — the two tails (0.38 / 0.38) are the distribution's spread,
not a directional call. For deaths the mixture median at +1 (282) has r = −0.015, inside the band, while the organic median
(273) has r = −0.048; the `peak_decline` component (0.29) is the organic lower tail (0.32) less the paths the revision lifts
out of it, the `reacceleration` component (0.27) the organic upper tail (0.19) plus the 0.10 revision mass less rounding,
and the `plateau` component at +2…+4 (0.08–0.15) is the revision's excursion netting back — all are what the Numbers
distribution says about the reported series, which is what the regimes are defined on.

### 9.2 Numbers ↔ Underreporting
The Numbers block forecasts *reported* counts under **stable ascertainment** over the four weeks for cases: no trend is
imposed on the reporting rate and none is in the data (sample volume ~530/day with positivity 8–20 % and no trend, alert
volume ~4,200–5,700/day, contact follow-up 75–83 % in the week; the detection-raising and detection-suppressing events of
§2.5 are of the size of the widened shock mixture, 0.25, not of a trend, and the two that could become trends — the
funding halt and the cut-off Ituri belt — both suppress reporting while they last and rebound when they end, which is a
shock pair, not a drift). For deaths, ascertainment is *not* assumed stable at the week-48 value: the week-49 ratio step
(0.53 → 0.63) is read as partly a capture shift (the funeral ban's swabs, the EDS backlog) and is carried by the
recency-weighted ratio, and the one further *change in reporting over the window* that is known — the announced
reconciliation — is carried explicitly by the revision mixture rather than by a trend. The organic death-to-case ratio in
Numbers (0.583) is the *reported* ratio, consistent with the ascertainment pair: true CFR × rr_d / rr_c = 0.305 × 0.728 /
0.447 = 0.497 — the reported cumulative ratio (49.7 %) is reproduced from the underreporting pair (the two blocks were
built to agree on this identity); the weekly path ratio sits nine points above it because it leans on the record week. If
a reconciliation lands, the reported cumulative CFR steps to ~51–52 % with no change in the true CFR: it is a change in
death *capture* (late allocation of confirmed in-care deaths or of swabbed community deaths held in a provincial ledger),
exactly the community-death / CTE channel in §7 and §8, not in lethality.

### 9.3 Late reporting ↔ Underreporting
The two partition the cohort's missing reports: §7 covers reports that never arrive (55.3 % of true cases, 27.2 % of true
deaths at the median), §8 the delay among the 44.7 % / 72.8 % that do. Implied share of the week-49 cohort's **true** cases
reported by +k, `reporting_rate × (1 − still_unreported_+k)` at the medians (printed by the script): **0.31 / 0.39 / 0.42 /
0.43** (cases); **0.62 / 0.66 / 0.69 / 0.70** (deaths). Plausible: by a month after the week the reported count of that week's
onsets is essentially its permanent value, a little under half of the true onsets; the deaths of that week are ~seven in ten
counted within a week. The 493 "en cours de ventilation" deaths, whatever the Ituri / Tshopo reconciliation adds, and
whichever part of the Lubero (+40), Mutwanga (+7) and Nord-Kivu (+182) surpluses is confirmed deaths awaiting national
entry are the same partition applied to earlier cohorts: confirmed deaths that exist in CTE or provincial registers, i.e.
inside the "ever reported" 73 %, whose national entry is delayed — late reporting, not underreporting; Nizi's unswabbed
burials of this fortnight are the complement.

### 9.4 Late reporting ↔ Numbers
The Numbers block is on the report-date basis, on which INSP's cumulative is complete every day (silent subtractions of
12 and 21 Oct, a silent +3 on 28 Oct, a +314 that lived for one report, a never-published 2 Nov and a +2 / −2 Lubunga pair
are all inside the shock and revision mixtures). Backfill of week-49 onsets shows up in Numbers as *new* reports in the +1
and +2 weeks: at the medians, 0.465 × (eventual week-49 onset reports) arrives in +1, i.e. roughly half of the 474 forecast
for +1 is late confirmation of week-49 onsets — which is why the +1 week's reported count is largely determined by onsets
that have already happened, and why the absence of an observed Monday costs real information. The 51 of Friday 4 Dec and
the 90 of Saturday 5 Dec are read in this light: the Friday came on the week's largest sample count (631) at the week's
lowest positivity (8.1 %) after Nord-Kivu cleared 102 pending samples, the Saturday on 443 samples at 20.3 % with Ituri's
26.9 % and Mangala's 14 — a batch pair, not a turn; the level blend (0.7 / 0.3), the zero attractor and the symmetric shock
carry that; the backlog assumption (17 % of cases and deaths confirmed > 2 weeks after the event) is the same one that
motivates the wider reporting-shock mixture in Numbers (`P_SHOCK = 0.25`), and the death-backlog channel is the same one
that produced the +314 and is now the subject of the announced reconciliation. The cut-off Ituri belt and a possible
strike wave inside +1 are carried in both blocks the same way: as deferred, not lost, confirmations (backlog p) and as a
symmetric shock on the +1 count (P_SHOCK).

### 9.5 Spillover ↔ the rest
Same anchor (6 Dec), same paths, same hotspot read: Nord-Kivu 55 % / Ituri 39 % / Haut-Uélé 5 % of the last two weeks'
incidence, all inside the plateau with the engine moved to Beni–Mutwanga–Oicha–Musienene and Bunia–Mandima–Rwampara–
Mangala, and the border belt at 57 % of the week; Mutwanga / Kasindi at the crossing (7.8 % of national incidence after
5.4 %, 10 / 9 on the weekend, two escapees unaccounted for, Kasindi 96 cumulative, Kamango named as a likely next zone) is
what the raised proximity multiplier carries into Uganda's hazard; Watsa's persistence, Rungu's flight and the Ariwara
corpses hold South Sudan's; Nord-Ubangi's unvalidated positive and 64 clean days ease CAR's; Kibirizi's single case and the
Graben's displaced hold Rwanda's share; Kayna, Alimbongo and Goma silent; the Gatumba influx comes from an area without
known transmission. The flat central path leaves every neighbour's four-week hazard at its current-level value; the
`reacceleration` tail of §5 is where the importation mass concentrates. Uganda's local_transmission (0.11 at +4) sits
below its imported_case (0.35) by the factor ONWARD_P × lag structure plus the realised exposures, and ANY local (0.16) <
ANY imported (0.47). The death-revision mixture does not enter Spillover (hazards scale with cases).

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** 16 rows; header exact; all 19 quantile columns non-decreasing within every row; non-negative integers;
  cumulative ≥ anchor at every quantile and non-decreasing across horizons; `+1` cumulative = anchor + `+1` new at every
  quantile (12,840 + 329 = 13,169 … 12,840 + 674 = 13,514; 6,384 + 191 = 6,575 … 6,384 + 595 = 6,979).
- **Turning points** 40 rows; `continued_trend + any_substantial_change = 1` and
  `any_substantial_change = plateau + peak_decline + reacceleration` exactly at every metric × horizon; regimes derived from
  the Numbers paths; non-monotone across horizons where the paths say so.
- **Spillover** 80 rows; non-decreasing in k; `local ≤ imported` everywhere; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at every
  event × horizon on the rounded values (e.g. imported +4: max 0.349 ≤ 0.469 ≤ 0.559).
- **Underreporting** 6 rows; each quantity's quantiles ordered; `underreporting_rate` = 1 − flipped `reporting_rate` and
  `underreporting_factor` = 1 / flipped `reporting_rate` within rounding; `reporting_rate` ∈ (0, 1].
- **Late reporting** 18 rows; fractions ∈ [0, 1]; `still_unreported` non-increasing in k and ≤ `unreported_this_week` at
  every quantile; identities exact on every scenario, median gaps +0.009 / +0.012.
- Shared frame: `forecast_date` 2026-12-09, `anchor_date` 2026-12-06, `days_from_anchor` 7/14/21/28, horizon dates
  identical across the four horizon-bearing CSVs; `current_week_ending` 2026-12-06; `country` = `DRC`,
  `source_countries` = `DRC`. `python3 scripts/validate_forecasts.py` (the repository's validator for the runs to
  2026-09-22) still passes for those nine runs. Re-running the script reproduces the five committed CSVs byte for byte
  (md5 checked after the final comment edits).

---

## 11. Limitations

1. **The death series now carries an announced but undated reconciliation** of uncertain size and sign, carried at 10 →
   28 % with a size range of ~175–560 upward: if INSP applies a +314-type step in +1 the realised new deaths (~590) sit at
   this run's hi90; if a Lubero-type +40 lands it is invisible inside the organic band; if a *downward* duplicate removal
   lands it is inside the shock mixture only; if nothing lands the death medians are ~9 high at +1 and the upper bounds
   too wide.
2. **The death-to-case ratio rests on one record week.** The recency-weighted 0.583 sits between the plain mean (0.558) and
   the latest week (0.634); if the 302 was a one-week EDS-backlog spike the +1 death median is ~5 % high, if the ratio has
   stepped to the 0.63 of week 49 for good it is ~8 % low — both inside the 50 % band.
3. **No day of the +1 week is observed.** The +1 median rests entirely on the level blend; the +1 band is a full-week band.
4. **The zero attractor** now rests on a rule applied against Nord-Kivu's fourth consecutive rise, the model's upward Rt
   revision and a response that weakened inside the window; if Nord-Kivu's rise compounds and the cut-off Ituri zones
   report in a lump, the central path is ~5 % low by +2 and ~10 % by +4; if a strike wave follows the funding halt, it is
   high by the same or more — both inside the 50 % band at +2 and at its edge by +4. The shock mixture, not the drift,
   carries these.
5. **The +1/+2 windows carry a reporting-disruption risk of a kind the series has not yet priced**: the US halt of
   risk-allowance funding for ~2,000 government responders after 6 Dec, on top of arrears, a BCZ protest and a CTE strike.
   `P_SHOCK = 0.25` is symmetric by design; a national strike would print a dip larger than one shock draw.
6. **Nord-Kivu is at 57 % of the week with contacts at 66 %**, Beni's CFR at 66 % and 25 cases a day, Mutwanga doubling
   at the Uganda crossing: the province where a step change upward would not be an artefact.
7. **No serosurvey.** Every underreporting signal is surveillance-derived and shares blind spots; `UR_EXTRA_SD` is the
   acknowledgement, not a measurement. The grave-count signal is the only non-surveillance evidence and is used with a wide
   sd because excess mortality is not Ebola mortality.
8. **The onset triangle's level is not measurable** from INSP; the late-reporting shape beyond 7 days is this run's.
9. **Spillover rests on a base rate** from one prior outbreak and 1.9 weighted export events whose weights have not moved
   for lack of new evidence; the proximity multipliers are judgmental (Uganda's rises to 1.4 on a belt share of 7.8 %);
   Uganda has published no alert or contact counts since October, so its clean sheet is attested by its ministry's silence,
   ECDC, US CDC, WHO and IOM rather than evidenced; the Yei alert, the Nord-Ubangi tally and the escapees are unknowns.
   Kenya and Nigeria are outside the neighbour set and both chains are closed.
10. **Structural**: the late-reporting block and the underreporting block are linked only through the reconciliation in
    §9.3; the "recoverable" cohort is defined as eventually-reported, so `still_unreported_+4` is a pure delay tail (3.5 %).

---

## 12. Summary

Anchor Sunday 6 Dec 2026: **12,840 confirmed cases / 6,384 confirmed deaths** (INSP N-0206, uploaded 8 Dec, verified from
the PDF; 29 Nov – 4 Dec reproduced day by day by the epiforecasts observation file sourced from INRB-UMIE and to 5 Dec by
the INRB-UMIE build, 30 Nov by UKHSA, 1 Dec by ECDC, 2 Dec by WHO DON 632, 4 and 6 Dec by US CDC). Week 49 printed 474 /
302 — the twelfth week of a volatile case plateau (383–508) and the outbreak's highest week of deaths — in a complete and
clean data week (every SitRep published, every delta reconciling nationally, per province and per zone, no new zone, no
revision; no day of the +1 week observed because N-0207 was not out). Nord-Kivu rose for a fourth week (271; Beni 133,
Mutwanga 36) and now carries 57 % of the epidemic, while Ituri held at 187 with seven zones cut off by fighting along RN27
(WHO: no samples, no burials, > 1,000 contacts lost, "a surge" expected when access returns), Haut-Uélé and Tshopo fell,
two WHO-contracted drivers were killed at Lukaya, the US stopped funding responders' risk allowances after 6 Dec on top of
two months of arrears and a CTE strike, contacts fell to 75 % (Nord-Kivu 66 %), and INSP announced an Ituri / Tshopo data
reconciliation with a validation meeting pending. The published model's Rt (0.98–1.12 on data to 4 Dec, Beni / Musienene /
Katwa the zones most likely growing, a 556 forecast for the week to 11 Dec after over-calling last week by 50 %) and WHO's
"450 to 480 new cases each week" leave the central path flat with no lean (the attractor stays at 0 by the series' own
three-step rule): +1 median 474 new cases (90 % 329–674), four-week cumulative median 14,763 (14,031–16,045); deaths 282 at
+1 (organic 273 on a recency-weighted ratio of 0.583, plus a 10 % chance of a reconciliation step; 90 % 191–595) and 7,593
cumulative at +4 (7,133–8,326). The turning-point block, read off the same 40,000 paths, gives the case plateau 0.54 at +1
with an even 0.24 / 0.22 tail split, and by +4 a three-way split (0.15 persists, 0.38 breaks down, 0.38 breaks up); for
deaths 0.44 / 0.29 / 0.27 at +1. Spillover raises Uganda's proximity multiplier on a border-belt share that rose to 7.8 %
(Mutwanga 36), lowers CAR's for an unvalidated Nord-Ubangi positive and 64 clean days, keeps South Sudan's for Watsa and the
Morobo / Yei disruptions, and fades the escapee exposures: ANY_NEIGHBOUR imported case 0.15 → 0.47 across the four weeks,
Uganda 0.10 → 0.35, South Sudan 0.06 and CAR 0.05 at +4, every other neighbour ≤ 0.04; no neighbour reported a confirmed or
suspected case, Nigeria declared its outbreak over on 7 Dec and Kenya's countdown runs to 23 Dec. Case reporting is nowcast
at 0.45 and death reporting at 0.73 (implied true CFR 30.5 %), and 78 % of week 49's eventually-reported cases (54 % of
deaths) were still unreported at the anchor, almost all arriving within two weeks. The five deliverables share one anchor,
one path set and one ascertainment pair, and every identity between them is checked in code.
