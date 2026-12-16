# BDBV 2026 DRC outbreak — full forecast, run 2026-12-16

**`forecast_date` 2026-12-16 (Wednesday, ISO week 51) · `anchor_date` 2026-12-13 (Sunday, end of epi week 50) ·
`current_week_ending` 2026-12-13 · horizons +1…+4 = 2026-12-20, 12-27, 2027-01-03, 2027-01-10 (`days_from_anchor` 7, 14,
21, 28) · `country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central
African Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Twentieth run of this series (previous runs are indexed in `forecasts/all/METHODS.md`). **No run was made on 2026-12-09**, so
this run covers a two-week data window (weeks 49 and 50) and scores the 2026-12-02 forecast at both +1 and +2. All five CSVs
are produced by **`reasoning/code/forecast_2026-12-16.py`** (numpy only, fixed seed 20261216, 40,000 Monte-Carlo paths);
`python3 reasoning/code/forecast_2026-12-16.py --check` rebuilds them byte for byte (md5 verified after the final edits) and
runs the structural self-checks. Every number in the CSVs is traceable to a `DATA` row or a named parameter in the
`P = dict(...)` block of that script; this document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-16_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-16_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-16_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-16_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-16_full.csv` | 18 |

---

## 0. Headline

**Thirteenth week of the plateau; the deadliest week since October followed by the quietest case week since mid-November;
the data-harmonisation exercise is now announced in print.** Weekly-new confirmed cases: 475 (wk38) → 383 → 487 → 463 → 486
→ 508 → 472 → 458 → 442 → 454 → 480 → **474** (wk49, −1.3 %) → **438** (wk50, −7.6 %); confirmed deaths 222 → 192 → 224 → 233
→ 221 → 285 → 239 → 228 → 239 → 239 → 250 → **302** → **251**. The anchor Sunday is an observed SitRep: **13,278 confirmed
cases / 6,635 confirmed deaths at 13 Dec** (INSP N-0213, uploaded 15 Dec 09:52 UTC). All fourteen SitReps of the fortnight
were published (N-0200…N-0213; N-0172 of 2 Nov is still the only gap in the series), every daily step 30 Nov – 12 Dec
reconciles with the stated 24-hour count nationally and per province, and headline = Tableau 1 = Tableau 2 = the sum of the
zone rows on every day. The one seam is the anchor day itself: N-0213's cumulative rises +68 / +37 against a stated 67 / 36
because Nord-Ubangi moves 10 / 1 → 11 / 2 silently (Wapinda 6 / 1 → 7 / 2), the province's first entry since 10 Nov. **No day
of the +1 week is observed**: N-0214 (Mon 14 Dec) was not uploaded at the cutoff. The +314 Ituri death harmonisation was not
re-applied in forty-four reports and the 493 "à ventiler" deaths are unchanged — **but from N-0206 (6 Dec) every SitRep
carries a standing box announcing that data harmonisation and reconciliation with Ituri and Tshopo is "en cours" and that a
validation meeting "sera tenue"**, which Africa CDC restates ("493 cumulative deaths await health zone allocation").

**The map is now Nord-Kivu's.** Nord-Kivu 255 → **271** → **272** (62 % of the fortnight; Beni 133 → 128 at a 65 % CFR, Katwa
15 → 35 with 11 of its 26 week-49 cases imported from Bunia / Mandima / Mabalako, Oicha 30 → 21, Mutwanga 36 → 20, Musienene
17 → 14, Mabalako 11 → 12, Kyondo 4 → 12, Kalunguta 6 → 9), Ituri 185 → 187 → **153** (Bunia 37 → 28, Mandima 37 → 27,
Rwampara 34 → 26, Nizi 12 → 20, Mambasa 18 → 13, Mangala 20 → 7, Mongbwalu 12 → 8, Lolwa 2 → 10), Haut-Uélé 30 → 15 → **11**
(Wamba 5, Watsa 8 → 4), Tshopo 10 → 1 → 1, Nord-Ubangi 0 → 0 → 1 (silent). No new zone (69/178; Kibirizi of 22 Nov is still the
newest). Contact follow-up ended the fortnight at **79.0 %** (Nord-Kivu 74.9 %, Haut-Uélé 71.9 %). Outside the SitReps: WHO
called for an immediate ceasefire (7 Dec) and the DG asked the UN Security Council for a six-month truce (9 Dec: 119 attacks
on health care, 31 WHO staff evacuated from seven Ituri zones cut off for ~two weeks, 74,000 + 40,000 newly displaced
including five confirmed patients and > 1,000 contacts from Cantine); Nizi is 80 % displaced with 2 of 20 facilities open and
"no samples reaching the laboratory"; WHO AFRO (15 Dec) reports Mabalako's cases "doubled since the latest attacks" with
~1,000 contacts untraced and a national rapid-response team deployed; an ADF attack at Lukaya (5 Dec) killed two drivers
supplying the Biakato CTE; fighting entered MSF's Plaine Savo post (11 Dec) and MSF suspended Drodro; the US suspended hazard
pay for ~2,000 state-payroll responders for work after 6 Dec; the Beni BCZ was paralysed on 30 Nov and 12 Dec, > 100 providers
protested seven months' arrears on 14 Dec with warning shots, the EDS (safe-burial) teams suspended a strike on an unpaid
promise and youth groups called a "ville morte" for 16 Dec; the Nord-Kivu provincial ledger runs +125 cases / +197 deaths
above the national table (11 Dec) and Mandima's MCZ announces 511 deaths against INSP's 394. WHO DON 632 (4 Dec): 44 of 69
zones active; the published model (build 15 Dec, data to 12 Dec) keeps Rt at 0.92–1.07 (30 % CrI) with Katwa (71 %),
Musienene (52 %) and Mutwanga (46 %) the zones most likely growing, and forecasts 565 (407–771) for the week to 19 Dec — a
stream that has over-predicted at every recent frozen cut-off (its 5 Dec forecast, 30 % 481–561, saw 452). No neighbour
reported a confirmed or suspected case; South Sudan's Yei alerts tested negative; Nigeria was declared Ebola-free on 7 Dec;
Kenya's countdown ends 23 Dec.

**The previous run (2026-12-02) called week 49 on the median and week 50 7 % high**: +1 median 470 new cases against **474**
realised (ratio 1.009; 50 % band 411–536, inside), +1 deaths 247 against **302** (ratio 1.223; outside the 50 % band 212–287,
inside the 80 % band 186–334); +2 median 471 against **438** (ratio 0.930; 50 % 387–574, inside), +2 deaths 246 against **251**
(1.020; inside). Three of four turning-point calls realised (`continued_trend` for cases at +1 and +2 and for deaths at +2;
deaths at +1 printed r = +0.20, a `reacceleration` given 0.25); the revision did not land (given 0.06 by +2); no neighbour
reported a case (ANY_NEIGHBOUR imported 0.27 by +2). §3 scores it and §4.1 states what changes: the trend window grows with
the plateau (`TREND_WEEKS` 11 → 13, slope +0.001/week), the long-run attractor **stays at 0** (two declines inside one noise sd
do not earn a lean, by the same rule that needed three), no observed day enters +1, **`P_SHOCK` rises 0.20 → 0.25** for the
Beni payment crisis and the US pay suspension inside +1/+2, the death ratio moves to its four-week mean **0.564** (the mix
has shifted to Nord-Kivu's 57 % CFR), the **death-revision mixture is raised** (0.03 → **0.06** at +1; 0.10 → **0.20** at +4;
size re-centred at 250 with a wider spread) because the harmonisation is now announced rather than footnoted; Spillover
retires the Kasindi and Haut-Uélé escapee exposures, lowers South Sudan (share 0.09 → 0.08, multiplier 1.2 → 1.1) after the
Yei negatives, keeps Uganda at 1.3 on a belt share that averaged 6.2 % over the fortnight, adds a small CAR exposure for an
evaded positive in Viadana; Underreporting nudges the chain-visibility, alert-cascade and community-death signals down one
notch each; Late reporting raises the backlog shares (0.14 → 0.15 cases, 0.16 deaths).

**Central path**: +1 median **447** new cases (90 % 316–625; the whole week simulated), then 448, 447, 447; deaths **252** at
+1 (organic median 248, the mixture adding the 6 % revision mass; 90 % 174–432), four-week cumulative median **15,087** cases
(14,400–16,302) and **7,701** deaths (7,309–8,355). Turning points (plateau regime, ±15 % band): continued plateau 0.54 at +1
falling to 0.16 at +4, `peak_decline` 0.24 → 0.38, `reacceleration` 0.22 → 0.37; for deaths 0.46 / 0.34 / 0.20 at +1 (the
week-49 spike reverting). Spillover: `ANY_NEIGHBOUR` imported case 0.13 → 0.42 across +1…+4, Uganda 0.08 → 0.30, CAR 0.05
and South Sudan 0.04 at +4, every other neighbour ≤ 0.04. Case reporting is nowcast at **0.45** (90 % 0.29–0.61), death
reporting at **0.73** (0.57–0.84); 78 % of week 50's eventually-reported cases (53 % of deaths) were still unreported at the
anchor, almost all arriving within two weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (retrieved 2026-12-16 00:05–00:40 UTC, i.e. at or before the information cutoff).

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
| N-0206 | 2026-12-06 | 2026-12-08 15:59 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N206_06-12-2026_VF-1.pdf |
| N-0207 | 2026-12-07 | 2026-12-09 08:07 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N207_07-12-2026_VF.pdf |
| N-0208 | 2026-12-08 | 2026-12-10 07:07 | https://insp.cd/wp-content/uploads/2026/12/SitRep_MVEBDB_208_08_12_2026-1-1.pdf |
| N-0209 | 2026-12-09 | 2026-12-10 20:46 (`_VF.pdf` and `_VF-1.pdf`, identical md5) | https://insp.cd/wp-content/uploads/2026/12/SitRep_N209_09-12-2026_VF-1.pdf |
| N-0210 | 2026-12-10 | 2026-12-12 06:13 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N210_10-12-2026_VF.pdf |
| N-0211 | 2026-12-11 | 2026-12-13 08:59 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N211_11-12-2026_corrige_VF.pdf |
| N-0212 | 2026-12-12 | 2026-12-13 21:12 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N212_12-12-2026_VF.pdf |
| **N-0213** | **2026-12-13** | **2026-12-15 09:52** (newest asset on insp.cd at the cutoff; md5 82f62f1e4cbd8fe96a7af0e9d25bb8b1) | https://insp.cd/wp-content/uploads/2026/12/SitRep_N213_13-12-2026_VF.pdf |
| N-0214 | 2026-12-14 | **not uploaded** at the cutoff (pattern URLs and post page 404; absent from the media and posts APIs; ebola-tracker's newest mirrored bulletin is 213; the INRB-UMIE build of 15 Dec ends at 13 Dec) | — |
| N-0215 | 2026-12-15 | **not uploaded** (same probes) | — |
| INSP weekly table SE47 (CNC meeting 2 Dec; week 22–28 Nov) | 2026-11-28 | 2026-12-07 08:51 | https://insp.cd/wp-content/uploads/2026/12/Repartition_hebdomadaire_des_cas_deces_letalite_SE47_2026.pdf |
| INSP weekly tables SE48 / SE49 / SE50 | — | **not published** (404; absent from the media API) | — |

The media API (`https://insp.cd/wp-json/wp/v2/media?per_page=60&orderby=date&order=desc&media_type=application`, queried
16 Dec 00:07 UTC) and the posts API list N-0213 as the newest item (post https://insp.cd/sitrep-n213-mve-bdbv-13-12-2026/,
2026-12-15T09:54). Publication lag over the fortnight was 1.5–2.0 days after the reporting date. Each PDF was downloaded
(md5 recorded in the collection notes), text-extracted (`pdftotext -layout`), and Tableau 1 (province) and Tableau 2 (province
× health zone) were parsed programmatically; for every SitRep the headline box = Tableau 1 total = Tableau 2 total = the sum
of the zone rows, for cases and deaths, and every daily delta 30 Nov – 12 Dec equals the SitRep's own stated 24-hour count
nationally and per province (§2.1). The laboratory, contact, EDS, case-management, PoE / PoC, vaccination, coordination and
"défis" sections were read for the operational indicators of §2.4.

Earlier days in the `DATA` block (30 Aug – 29 Nov, N-0108…N-0199) are carried from the previous runs' primary-sourced
tables. 30 Nov – 12 Dec are reproduced identically, day by day, by the epiforecasts `observations.toml` (`as_of_date`
2026-12-12; its national streams are sourced from the INRB-UMIE `BDBV2026-Data` transcription), and 30 Nov – **13 Dec** by the
INRB-UMIE repository's processed national files (release build 2026-12-15 11:00 UTC, "add sitRep 213"); 2 Dec by WHO DON 632
(12,550 / 6,209 and every provincial row); 1 Dec and 8 Dec by ECDC's 3 and 10 Dec updates (12,484 / 6,162; 12,956 / 6,445); 7
Dec by Africa CDC's EIU briefing 196 and UKHSA week 49 (12,888 / 6,416); 9 Dec by Reuters / UN News (13,037 / 6,495); 12 Dec
by Africa CDC's 12 Dec post (13,210 / 6,598); **13 Dec by US CDC's 15 Dec situation summary and Reuters' 15 Dec report
(13,278 / 6,635)**.

### 1.2 Cross-validation, modelling inputs and context

| source | published | data cut | URL |
|---|---|---|---|
| **WHO DON 632** (DRC **12,550 / 6,209 at 2 Dec**, 3,512 recoveries, 69 zones / 249 areas / 8 provinces, "active transmission in 44 of the 69 affected health zones"; +937 cases / +531 deaths since DON 630; 1,194 in isolation; new zone Kibirizi; provinces Ituri 8,341 / 3,946, Nord-Kivu 3,473 / 1,972, Haut-Uélé 589 / 246, Tshopo 119 / 38, Bas-Uélé 13 / 4, Nord-Ubangi 10 / 1, Sud-Kivu 3 / 1, Sud-Ubangi 2 / 1; last 21 days Nord-Kivu 671 cases and 57.4 % of deaths, Ituri 576, Haut-Uélé 85, Tshopo 21; "Beni and Bunia … 33 % of all cases in the preceding 21 days"; contacts "79 and 84 % in the last eight weeks … lowest … in Nord Kivu", 81 % over 21 days; Tumaini > 350 enrolled, PARTNERS > 1,100; DON 633–640 404) | 2026-12-04 | 12-02 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON632 |
| **WHO DG, UN Security Council** (9 Dec: "more than 12,700" cases, "more than 6,300" deaths; **119 verified attacks on health care since May**; 31 WHO staff evacuated from seven Ituri zones; Cantine / Mabalako: ~1,000 known contacts affected, five confirmed patients, > 34,000 displaced; "In Mabalako, new cases doubled and Ebola deaths tripled within a month"; **"Six in ten deaths have occurred outside of treatment centres"; "many infections are being detected too late or not at all"**; "In the four provinces where there is no violence, we have been able to stop transmission. In the four provinces where violence continues, transmission continues"; request for a six-month truce) · **WHO ceasefire call via UN News** (7 Dec: 74,000 newly displaced in Nord-Kivu and 40,000 in Ituri; staff evacuated from Wamba and Uvira) · **UN News / Smallwood** (8 Dec: Nizi "80 % of the population displaced", "only 2 of 20 health facilities open", "> 1,000 contacts lost", "no samples could reach the laboratory", "nous nous attendons à une recrudescence"; Mabalako 9–10 cases/week early Nov → 38 in two weeks; Bafwasende: "we don't believe there to be none") · **WHO AFRO features** (9 Dec: "12,800 confirmed cases and almost 6,400 deaths as of 6 December"; mRNA-1469 joined Tumaini on 7 Dec, interim efficacy Q1 2027 · 15 Dec: Mabalako "cases have doubled since the latest attacks", 1,000 contacts untraced, 9 of 17 staff fled one facility, national RRT deployed; Smallwood: "a very significant spike in the new cases") | 2026-12-09 · 12-07 · 12-08 · 12-09 / 12-15 | ~12-08 · — · — · 12-06 / — | https://news.un.org/en/story/2026/12/1168970 · https://allafrica.com/stories/202612090626.html · https://news.un.org/fr/story/2026/12/1159963 · https://news.un.org/en/story/2026/12/1168959 · https://www.afro.who.int/countries/democratic-republic-of-congo/news/ebola-vaccine-trial-bolsters-democratic-republic-congo-outbreak-response · https://www.afro.who.int/countries/democratic-republic-of-congo/news/insecurity-hampers-democratic-republic-congos-ebola-response |
| **WHO AFRO External Situation Report 29** (data to 29 Nov: 12,366 / 6,082; CFR among resolved outcomes 64.0 %; **onset-to-report delay median 5 days, 90th percentile 14 days**, weeks 46–48 "still incomplete"; community deaths 62.8 % of week-48 deaths; **"about one confirmed case in three is still identified only after death, a share that has not improved since October"**; 21-day comparison 1,376 vs 1,445 (−4.8 %), Nord-Kivu > Ituri for the first 21-day period; 44 of 69 zones active in wk46–48; contacts 79.1 % (NK 73.2 %); **411 confirmed cases / 66 deaths among health and frontline workers in the DHIS2 line list vs 158 carried in the national SitRep since 17 Aug**; Ervebo ~35,000; ESR 30 / 31 not found) | early Dec (listed Nov) | 11-29 | https://afro.who.int/countries/democratic-republic-of-congo/publication/ebola-virus-disease-outbreak-drc-kenya-nigeria-weekly-external-situation-report-29-data-29-november (PDF https://iris.who.int/bitstreams/724b2c0a-50d7-4d1c-99cc-51f2fb5c43e2/download) |
| **ECDC epidemiological updates** (3 Dec: **12,484 / 6,162 at 1 Dec**, +463 / +258 since 26 Nov, 1,244 isolated, 3,474 recovered, 81.2 % contacts · 10 Dec: **12,956 / 6,445 at 8 Dec**, +472 / +283, 1,073 isolated, 3,658 recovered, 81.6 %; Ituri 8,491 / 4,032 (28/36), Nord-Kivu 3,716 / 2,116 (18/34), Haut-Uélé 601 / 252, Tshopo 120 / 38; outside DRC Uganda 20, Kenya 9, Nigeria 1 (declared over 7 Dec); "it is likely that the outbreak in DRC is larger than currently reported"; DRC data "under continuous review and harmonisation", recalling the +314 of 31 Oct) | 2026-12-03 · 12-10 | 12-01 · 12-08 | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-03 · https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-10 |
| **US CDC situation summary** (updated 15 Dec: DRC **13,278 / 6,635 at 13 Dec**; total 13,309 / 6,639 with Uganda 20 + 1 probable, Kenya 9 / 2, Nigeria 1, France 1; "no cases … in the United States") · **Federal Register order** (14 Dec, data 6 Dec: 12,758 / 6,332, 69 zones, contacts 81 %; **"the true magnitude of the outbreak may be much greater than reported surveillance data suggest"**) | 2026-12-15 · 12-14 | 12-13 · 12-06 | https://www.cdc.gov/ebola/situation-summary/index.html · https://www.govinfo.gov/content/pkg/FR-2026-12-14/html/2026-25288.htm |
| **Africa CDC** EIU daily briefing 196 (7 Dec data: 12,888 / 6,416; contacts 81.2 %, Nord-Kivu 76.8 % with 4,618 of 5,922 not seen, "78.0 % of contacts not seen"; alert funnel 4,400 → 499 validated → 262 transferred; **"Harmonization ongoing in Ituri and Tshopo; discrepancies in laboratory, frontline worker and patient census data. In Ituri, 493 cumulative deaths await health zone allocation"; "cumulative frontline worker total omitted pending reconciliation"; "North Kivu reported 99 pending burials"**; Beni 1,266 / 832 (CFR 65.7 %)) · briefing 191 (2 Dec) · 3 Dec webinar (Mankoula: **only 11 % of confirmed cases, 1,388 of 12,426, were known contacts**; funding gap USD 1.36 bn) · 4 Dec briefing (therapeutic-trial mortality 24 % vs ~50 % overall; "climbing community cases and deaths") · 12 Dec post (continent 13,241 / 6,602; DRC 13,210) | 2026-12-08 · 12-08 · 12-03 · 12-04/05 · 12-12 | 12-07 · 12-02 · ~11-30 · — · 12-12 | https://khub.africacdc.org/records/resource/bundibugyo-virus-disease-outbreak-situational-report-december-7-2026 · https://khub.africacdc.org/records/resource/bundibugyo-virus-disease-outbreak-situational-report-december-2-2026 · https://www.environewsnigeria.com/ebola-africa-cdc-raises-concern-over-1-36bn-funding-gap-weak-contact-tracing-in-drc/ · https://english.news.cn/africa/20261205/a08d032d82d74263863a15cc3a9c3c45/c.html · https://x.com/AfricaCDC/status/2132476971011498081 |
| **UKHSA Outbreaks under monitoring, week 49** (12,888 / 6,416 at 7 Dec per INSP N207; +462 / +294 on the week; HCW 411 / 66 at 29 Nov; Nigeria over 7 Dec; week 50 page 404) | 2026-12-10 | 12-07 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-49-week-ending-6-december-2026 |
| **Reuters** (15 Dec: 13,278 / 6,635 at 13 Dec; **"Fatality rate in Congo's Ebola outbreak reaches 50 %"** — ~20 % in early June, 46 % mid-August; Ituri 4,104 deaths (47.7 %), Nord-Kivu 2,233 (57.1 %), Beni 65 %; "> 60 % of deaths nationwide occur outside Ebola treatment centres") · Reuters (10 Dec: cases exceed 13,000, infections "continue to rise rapidly in North Kivu", seven Ituri zones cut off ~two weeks) · Reuters (8 Dec: **US suspends hazard-pay funding for ~2,000 state-payroll responders for work after 6 Dec**) | 2026-12-15 · 12-10 · 12-08 | 12-13 · 12-09 · — | https://www.yahoo.com/news/world/articles/fatality-rate-congos-ebola-outbreak-152700191.html · https://wsau.com/2026/12/10/congos-ebola-cases-exceed-13000-as-insecurity-hampers-the-response/ · https://www.reporter.cd/ebola-en-rdc-les-etats-unis-annoncent-la-suspension-de-leurs-contributions-financieres-a-la-riposte/ |
| **epiforecasts *BVDOutbreakSize* real-time joint model, results build of 15 Dec** ("last updated 15 December 2026, data as of 12 December 2026", SitRep 212, 13,210 confirmed; **latest Rt 30 % 0.92–1.07, 60 % 0.84–1.17, 90 % 0.70–1.38; growth −0.006 to +0.005/day (30 %; 90 % −0.024 to +0.025)**; cumulative infections 30 % 25,429–30,796, 90 % 19,562–40,869 ("1.5–3.1 times the 13,210 laboratory-confirmed cases"); **`p_drc_national` 30 % 0.510–0.617, 60 % 0.456–0.687, 90 % 0.372–0.808**; median modelled onset ascertainment 30 % 0.359–0.434, 90 % 0.263–0.548; death ascertainment 30 % 0.878–0.914, 90 % 0.79–0.951; 7-day reporting share 30 % 0.542–0.559, 90 % 0.517–0.584; onset-to-report gamma shape 0.89–1.06, scale 2.5–3.1 d; structural CFR 51.2 % (40.2–62.7), delay-corrected confirmed CFR 48.3 % (45.4–51.2), naive 49.9 %; **one-week forecast for the week to 19 Dec: ~565 cases (30 % 521–605; 90 % 407–771) and ~265 deaths (30 % 250–278; 90 % 205–332)**, cumulative 90 % 13,617–13,981 / 6,803–6,930; R on 19 Dec ~0.97 (0.67–1.47); provincial R (90 %): Ituri 0.59–1.23, Nord-Kivu 0.71–1.54, Haut-Uélé 0.47–1.31, Tshopo 0.44–1.09; **zone P(R > 1): Katwa 71 %, Musienene 52 %, Mutwanga 46 %, Beni 37 %, Oicha 37 %, Rwampara 27 %, Nizi 27 %, Mambasa 27 %, Mandima 26 %, Bunia 17 %**; zone forecasts for the week to 19 Dec: Beni 139 (72–239), Mandima 36, Katwa 36, Mutwanga 34, Bunia 30, Rwampara 30; joint fit "passes with warnings" (worst R-hat 1.029, lowest bulk ESS 99); **evaluation: the frozen 5 Dec fit's forecast for the week to 12 Dec (30 % 481–561, 60 % 439–613, 90 % 371–723) saw 452** — inside 90 %, below the 30 % band; deaths 266 vs 30 % 252–278 (inside); pooled frozen scores: cases bias +0.3, relative skill 2.4 vs persistence (worse), 90 % coverage 0.81; deaths bias +0.03, coverage 0.89; the previous build's week-to-1-Dec forecast 493 (357–673) / 238 saw 463 / 258) | 2026-12-15 | 2026-12-12 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary.html (also `estimates/national.html`, `forecasts/national.html`, `forecasts/province.html`, `forecasts/zone.html`, `evaluation/forecast/national.html`); https://raw.githubusercontent.com/epiforecasts/BVDOutbreakSize/main/data/observations.toml (`as_of_date = "2026-12-12"`) |
| **INRB-UMIE BDBV2026-Data** (release build 2026-12-15 11:00 UTC, commit "add sitRep 213"; processed national daily files 30 Nov 12,426 / 6,122 … **13 Dec 13,278 / 6,635**, identical to the SitReps on every day; zone file ends 13 Dec with Wapinda 7, Yakoma 4; commit "correct error" of 13 Dec; no weekly summary) | 2026-12-15 | 2026-12-13 | https://github.com/INRB-UMIE/BDBV2026-Data |
| **INSP weekly table SE47** (CNC of 2 Dec, uploaded 7 Dec): week 22–28 Nov = **497 cases / 246 deaths** (Nord-Kivu 253 / 145, Ituri 197 / 91, Haut-Uélé 38 / 10, Tshopo 9 / 0); contacts seen 74.4 % on 28 Nov; the 493 "décès non ventilés par province exclus du tableau"; **EpiEstim Rt table (data to 30 Nov; cases last 7 d [delay-corrected]; Rt median 3 wk / last week): Mandima 13 [58] 1.05 / 0.83 (2/3 weeks > 1, "en hausse"), Katwa 7 [25] 1.35 / 0.90, Rwampara 5 [24] 1.17 / 0.71, Bunia 5 [21] 0.80 / 0.56, Beni 4 [56] 0.88 / 0.65**; new health areas Kambala and Mbau (Nizi); 24 zones silent ≥ 21 d; < 5-year-olds 22.7 % of confirmed deaths 9–29 Nov; line-list incompleteness (183 vs 226 deaths) | 2026-12-07 | 2026-11-30 | https://insp.cd/wp-content/uploads/2026/12/Repartition_hebdomadaire_des_cas_deces_letalite_SE47_2026.pdf |
| **Provincial / zone ledgers vs the national table**: Nord-Kivu provincial coordination (Dr Guy Mutombo, Beni briefing, Radio Okapi 12 Dec): **3,953 confirmed / 2,390 deaths / 650 cured at 11 Dec vs INSP N-0211's 3,828 / 2,193 (+125 / +197)**, "stabilisation" at week 49 but "le déni de la maladie et des résistances communautaires" · Butembo / Katwa briefing (11 Dec): Katwa 846 / Butembo 424 at 10 Dec vs INSP 758 / 381 (+88 / +43); Katwa's week 49: 26 confirmed of which **11 imported from Bunia, Mandima and Mabalako**; Butembo's curve "still rising" · **Mandima MCZ (14 Dec, actualite.cd 15 Dec): 781 confirmed / 511 deaths since 5 Jun, "> 300" deaths in the community, "seuls quelques décès ont été enregistrés dans nos structures sanitaires ou dans les centres de traitement d'Ebola" — INSP N-0213: 792 / 394 (+117 deaths locally)** · Nord-Kivu bulletin 209 (9 Dec, Radio Okapi): 3,757 cases = INSP's 3,757 · Tshisekedi state-of-the-nation (14 Dec): 272 frontline professionals infected, 19 zones ≥ 42 d | 2026-12-12 · 12-11 · 12-15 · 12-11 · 12-14 | 12-11 · 12-10 · 12-14 · 12-09 · — | https://www.radiookapi.net/2026/12/12/actualite/sante/ebola-beni-la-coordination-de-la-riposte-fait-etat-dune-stabilisation-de · https://www.radiomoto.net/2026/12/11/butembo-ebola-demeure-present-en-depit-de-la-diminution-des-cas/ · https://actualite.cd/2026/12/15/ebola-en-ituri-511-deces-sur-781-cas-confirmes-dans-la-zone-de-sante-de-mandima · https://www.radiomoto.net/2026/12/14/rdc-tshisekedi-insiste-sur-le-renforcement-des-efforts-de-riposte-pour-eradiquer-ebola/ |
| **Security / access**: ADF attack at Lukaya (Mambasa, RN44, ~18 km from Biakato), evening of 5 Dec, ≥ 17 civilians killed (other outlets 9) incl. **two drivers of a WHO-contracted company supplying the Biakato CTE** · fighting inside MSF's Plaine Savo IDP-camp post (Djugu), ≥ 18 dead / 30 injured over four days, **MSF suspends Drodro (12 Dec)**: attacks "obstruct the work of Ebola response teams, while the disease continues to spread" · Radio Okapi Ituri (10 Dec): Nizi > 300 agents up to four months unpaid, Mangala two months, Bunia SDB team two months · N-0201: population of Mambunga / Vube (Rungu, Haut-Uélé) fled an armed incursion, contacts untraced · N-0207: two ADF-attack bodies at Belabela (Mandima) not sampled; PoC Lolwa and Bavamazuwa not reporting; "persistance des refus d'isolement, d'investigation ou de prélèvement / swab, évasions de suspects et mouvements de grève" · N-0208: **"analyse d'un cas positif évadé de Viadana (Bas-Uélé) dont le statut reste à clarifier"** · N-0205…N-0213: strike at CT Masereka every day; data missing for Oicha / Kyondo / Masereka (completeness 79 %) · N-0213: "paralysie des activités au BCZ de Beni le 12/12/2026"; "menace sécuritaire persistante contre les prestataires des PoC de l'axe Butembo"; arrears "3 mois pour les prestataires des PoC et plus de 4 mois pour certains acteurs CREC au Nord-Kivu"; 13 of 28 Ituri zones not covered for primes; insecurity blocks activities around cases at Teturi (Mambasa) · **Beni, 14 Dec (Radio Okapi 15 Dec): > 100 CREC / psychosocial / EDS / logistics / security providers protest seven months' arrears at the BCZ, tyres burned, property damaged, police warning shots; the EDS teams "ont suspendu leur grève" after the provincial government "s'est engagé à prendre en charge leurs arriérés", still unpaid on 15 Dec** · Beni youth organisations call a **"journée ville morte" for 16 Dec** against the response management · Red Cross hands nine vehicles to Beni / Oicha SDB teams (15 Dec) · OCHA / Al Jazeera: FARDC–FRN fighting across the Ruzizi plain, ≥ 156,000 displaced in Uvira since 20 Nov, WHO evacuated Uvira staff | 2026-12-07 · 12-14 · 12-10 · 12-03/05 · 12-09 · 12-10 · 12-15 · 12-15 · 12-13 · 12-15 · 12-06 | — | https://www.radiomoto.net/2026/12/07/ituri-ladf-tue-17-civils-dont-2-agents-de-loms/ · https://actualite.cd/2026/12/07/les-deux-chauffeurs-dune-compagnie-facilitant-le-transport-de-la-logistique-de-loms · https://reliefweb.int/report/democratic-republic-congo/drc-msf-condemns-attack-struck-its-health-post-plaine-savo-displacement-camp-ituri-province · https://www.radiookapi.net/2026/12/10/actualite/societe/ebola-en-ituri-des-agents-de-la-riposte-reclament-jusqua-quatre-mois · https://fr.allafrica.com/stories/202612150570.html · https://www.netic-news.net/ebola-a-beni-les-agents-de-la-riposte-reclament-sept-mois-darrieres-de-primes/ · https://www.mediacongo.net/article-actualite-170588_ebola_des_organisations_de_jeunes_decretent_une_journee_ville_morte_a_beni_pour_denoncer_la_gestion_de_la_riposte.html · https://afreeque.com/en/news/nine-vehicles-strengthen-ebola-safe-burials-in-beni · https://www.radiomoto.net/2026/12/09/rdc-les-etats-unis-suspendent-les-primes-de-risque-des-equipes-congolaises-de-riposte-contre-ebola/ · https://www.aljazeera.com/news/2026/12/6/fears-of-another-rebel-takeover-in-drc-grow-as-fighting-nears-uvira |
| **Government statements / trend reads**: Council of Ministers (7 Dec, Kamba): four provinces inactive > 42 days (Sud-Kivu, Sud-Ubangi, Bas-Uélé, Nord-Ubangi), transmission "soutenue" in Ituri and Nord-Kivu (94.1 % of 21-day cases), "sporadique" in Tshopo and Haut-Uélé; of 69 zones 46 active, 17 ≥ 42 d, 6 at 21–42 d; "ne justifie pas un relâchement" · MoH communiqué (8 Dec): "amélioration … dans plusieurs provinces", "la transmission reste soutenue dans les provinces de l'Ituri et du Nord-Kivu" · INSP week-48 communiqué (6 Dec): contact follow-up 76 %, **investigation rate 20 %**, "face à la persistance des décès communautaires" · Oicha: 58 cured, 200 confirmed / 86 deaths (5 Dec) · MSF Beni CTE 100 cured since August, patients still arriving "à un stade avancé" (9 Dec) · UNICEF (8 Dec): ~3,800 child cases / ~2,300 deaths, under-5 CFR 71 % | 2026-12-07 · 12-09 · 12-06 · 12-05 · 12-09 · 12-09 | — | https://actualite.cd/2026/12/07/rdc-quatre-provinces-sans-nouveaux-cas-debola-depuis-plus-de-42-jours · https://www.radiomoto.net/2026/12/09/rdc-la-situation-epidemiologique-debola-en-amelioration-selon-le-ministere-de-la-sante/ · https://www.congoquotidien.com/2026/12/06/ebola-cinq-zones-sante-actives/ · https://www.radiookapi.net/2026/12/05/actualite/sante/beni-huit-nouveaux-patients-gueris-debola-oicha-le-bilan-passe-58 · https://actualite.cd/2026/12/09/ebola-en-rdc-le-cte-de-msf-beni-totalise-100-patients-gueris-depuis-sa-mise-en-place-en · https://allafrica.com/stories/202612090054.html |
| **Vaccines / therapeutics**: Tumaini > 350 enrolled; ChAdOx1-BDBV from 30 Nov, Moderna mRNA-1469 first doses 7 Dec (CEPI 8 Dec; WHO AFRO 9 Dec), interim efficacy Q1 2027; Ervebo compassionate use Nord-Kivu 9,796 (13 Dec, INSP), Haut-Uélé 8,162 (94 %), Tshopo 16,809, Ituri 6,174 (12 Dec); PARTNERS > 1,100 enrolled, EBO-PEP > 800, **no results published by 15 Dec** (DSMB look expected ~late Dec); Uganda's UVRI / Moderna paediatric mRNA trial from 28 Nov | 2026-12-08 · 12-09 · 12-15 | — | https://www.afro.who.int/countries/democratic-republic-of-congo/news/ebola-vaccine-trial-bolsters-democratic-republic-congo-outbreak-response · https://afreeque.com/en/news/ebola-in-dr-congo-13-210-cases-and-6-598-deaths · https://www.aljazeera.com/news/2026/11/28/uganda-starts-mrna-ebola-vaccine-trial-in-first-for-africa |
| **Preprints**: Verheyden & Mudogo, "Where transmission persisted: health-zone reproduction numbers in the 2026 Bundibugyo outbreak", medRxiv v3 (posted 2 Dec, data to 15 Nov): six contiguous Ituri–Nord-Kivu border zones with combined Rt > 1 (P ≥ 0.98) every week early Aug – 1 Nov, peak 1.74 (1.44–2.17), 0.99 (0.78–1.27) mid-Nov; "A national Rt near 1 concealed a persistent transmission core and a declining periphery" · preprints.org 202612.0389 (confirmation-to-outcome lag lengthened ~20 → ~41 days; read from a search snippet only) | 2026-12-02 · 12 | 11-15 · — | https://www.medrxiv.org/content/10.64898/2026.08.19.26360792v3 · https://www.preprints.org/manuscript/202612.0389 |
| **Uganda**: no confirmed, probable or published suspected case 2–15 Dec (CDC 15 Dec, ECDC 10 Dec, UKHSA wk49, Africa CDC 12–13 Dec, IOM SitRep 30, Ugandan press); **IOM SitRep 30: "Screening data from Uganda also remain outstanding"**; DRC land border still closed at the last report (13 Nov; "considering reopening" ~27 Nov; no December decision found); Entebbe full-scale simulation, new isolation room due end-December; no trace of the Kasindi escapees of 30 Oct (Radio Moto's 1 Dec Mutwanga item: 17 of 22 health areas affected, 175 confirmed, Kasindi commune 96 / 52, "une vingtaine sous observation") | 2026-12-10 · 11-13 · 12-01 | — | https://reliefweb.int/report/democratic-republic-congo/multi-country-bundibugyo-ebola-virus-disease-outbreak-situation-report-no-30-30-november-6-december-2026 · https://allafrica.com/stories/202611130521.html · https://www.radiomoto.net/2026/12/01/beni-17-aires-de-sante-sur-les-22-que-compte-la-zone-de-sante-de-mutwanga-touchees-par-ebola/ |
| **South Sudan**: **WHO South Sudan week-49 update: "0 confirmed cases; 113 cumulative alerts (56 negative, 57 discarded, 0 pending), with no new alert since 3 December"; the Yei alerts of 29–30 Nov and 3 Dec tested NEGATIVE for BVD** (yellow-fever outbreak in Yei / Morobo); Kaya crossing peaked at 12,756 on 5 Dec, IOM screening at Kaya "on hold pending agreement among partners"; eight isolation units non-functional; readiness 72.5 %; OCHA (9 Dec): no confirmed case as of 3 Dec; no follow-up on the Morobo attack or the four Haut-Uélé escapees (INSP N-0207 / N-0208 Haut-Uélé: "0 évadés signalés") | 2026-12-10 · 12-09 | 12-06 · 12-03 | https://reliefweb.int/report/south-sudan/who-weekly-situation-update-ongoing-health-emergency-events-south-sudan-week-49-date-30-nov-6-dec-2026 · https://reliefweb.int/report/south-sudan/south-sudan-humanitarian-update-30-november-2026 |
| **Central African Republic**: no case; **OCHA CAR SitRep 97 (8 Dec): ~4,000 people from Bodouna (DRC) crossed into Kémo (Ndjoukou) on 11 Nov, "The risk of Ebola virus disease spreading requires particular attention"**; the Nord-Ubangi "Radi-one" positive of 28 Nov: N-0204 "7 nouveaux échantillons et 3 ré-prélèvements … tous négatifs", N-0205 one Yakoma re-sample negative, GeneXpert installed at Yakoma — never entered; MSF announced withdrawal from Yakoma / Wapinda with support to 31 Dec (N-0213); Haut-Mbomou abductions of state agents (13 Dec) | 2026-12-10 · 12-05 · 12-14 | 12-08 · — · — | https://reliefweb.int/report/central-african-republic/central-african-republic-situation-report-no-97-8-december-2026 · https://fr.allafrica.com/stories/202612140441.html |
| **Rwanda** (no case; 30-day entry bar unchanged; Kibirizi still 1 / 1; IOM: mini-PHEOCs at Kagitumba and Gatuna) · **Republic of the Congo** (no case; health-worker vaccination since 16 Nov, no tally) · **Burundi** (no case; **IOM SitRep 30: ~10,000 arrivals through Gatumba and ~3,000 via Ndava since 30 Nov from the Uvira fighting, "the influx has disrupted health screening operations at Gatumba due to overcrowding"**; Burundi FM: > 30,000 registered in three days; 38,813 IOM screenings, 0 alerts; the Bujumbura death of 5 Nov still has no result) · **Tanzania** (no case; Daily News 15 Dec: "has not recorded any confirmed Ebola cases"; Tanga regional VHF centre and Horohoro screening unit) · **Zambia**, **Angola** (nothing dated 2–15 Dec) · **Kenya** (9 / 2, no new alert since the 30 Nov JKIA negative; "no patients … no contacts in isolation"; declaration due 23 Dec) · **Nigeria** (declared Ebola-free 7 Dec; "not out of the woods") · **Australia** ruled out BDBV in a returning traveller (7 Dec) · **IOM multi-country SitRep 29** (23–29 Nov: 3.83 m screenings, 74 confirmed ever detected at PoE / PoC) and **30** (30 Nov – 6 Dec: 3.63 m screenings, 0 confirmed; "most deceased-person alerts identified are not followed by swabbing"; ~300 refusals of screening; 15 alerts in IDP sites of Nizi, Rimba and Mahagi); No. 31 not out | 2026-12-10 · 12-05 · 12-15 · 12-15 · 12-07/09 · 12-07 · 12-04 / 12-10 | — | https://www.mediacongo.net/article-actualite-170293_crise_autour_d_uvira_plus_de_30_000_demandeurs_d_asile_en_trois_jours_au_burundi_gitega_met_washington_en_garde_contre_l_echec_de_son_accord.html · https://allafrica.com/stories/202612150533.html · https://www.channelafrica.co.za/channelafrica/news/kenya-enters-final-countdown-to-end-ebola-outbreak/ · https://www.usnews.com/news/world/articles/2026-12-07/nigeria-declared-ebola-free-after-no-new-cases-found · https://reliefweb.int/report/democratic-republic-congo/multi-country-bundibugyo-ebola-virus-disease-outbreak-situation-report-no-30-30-november-6-december-2026 |
| Previous run's sources carried forward (WHO RRA v5 of 25 Nov; WHO DON 630; WHO AFRO ESR 27; Africa CDC six-month report — 11 % of confirmed cases from contact lists; MoH "confirmed = a third of all cases", AP 13 Oct; INSP SE41 61.2 % of validated alerts tested; MMWR 75(35); Kivu 2018–20 export precedent; Uganda outbreak-end statement 27 Aug; Reuters' 23 Nov satellite grave analysis — Bunia 1,077 excess deaths vs 707 official, re-circulated 1 and 10–11 Dec; the Kasindi escapees of 30 Oct; the Nord-Kivu provincial ledger of 26 Nov) | — | — | listed in `reasoning/2026-12-02_all-forecast-full.md` §1 |

Searched and **not found** at the cutoff: INSP SitRep N-0214 / N-0215 and the SE48 / SE49 / SE50 weekly tables; any INSP,
Ministry or Council-of-Ministers quantification of the announced Ituri / Tshopo harmonisation, or a re-application or
withdrawal of the +314 (only the standing "en cours" box); any WHO DON after 632 (DON 633–640 probed, 404; DON 631 and 635
exist but are not BDBV); WHO AFRO External SitRep 30 or 31; WHO RRA v6; a fourth IHR EC meeting; the text of the DG's 11 Dec
Member-State briefing; ECDC's 17 Dec update; Africa CDC EIU briefings after 7 Dec or its 4 / 11 Dec press-briefing
transcripts; UKHSA week 50; any MMWR in December; the PARTNERS / EBO-PEP results; a December follow-up to Reuters' grave
analysis or an MSF statement; a serosurvey; any peer-reviewed estimate of Rt, CFR, ascertainment or delays in the window
(only the medRxiv v3 of 2 Dec); a settlement of the Butembo / Katwa / Musienene or Isiro strikes; the fate of the Kasindi
escapees, the Haut-Uélé escapees, the Viadana evaded positive, the Bujumbura body's result or the Morobo abductees; a
December Ugandan border decision (health.go.ug unreachable); the Mongbwalu CTE's status after the MSF handover; IOM SitRep
31; any confirmed, probable or published suspected BDBV case in any of the nine neighbours; any new country with a case.

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| date | SitRep | cum cases | cum deaths | 24 h cases (by province) | 24 h deaths (community swab+ / CTE) | samples / positives | contacts seen | Δ check |
|---|---|---|---|---|---|---|---|---|
| Sun 29 Nov | N-0199 | 12,366 | 6,082 | 48 (NK 31, It 16, Tsh 1) | 26 = 14 + 12 | 419 / 48 (11.4 %) | 77.8 % | previous anchor |
| Mon 30 Nov | N-0200 | 12,426 | 6,122 | 60 (It 28, NK 30, HU 2) | 40 = 26 + 14 | 514 / 60 (12.4 %) | 81.3 % | ✓; Beni BCZ paralysed by a pay demonstration |
| Tue 1 Dec | N-0201 | 12,484 | 6,162 | 58 (It 27, NK 30, HU 1) | 40 = 25 + 15 | 543 / 58 (10.7 %) | 81.2 % | ✓; Rungu (HU) population fled an armed incursion |
| Wed 2 Dec | N-0202 | 12,550 | 6,209 | 66 (NK 42, It 21, HU 3) | 47 = 27 + 20 | 567 / 66 (11.6 %) | 80.3 % | ✓; = WHO DON 632 |
| Thu 3 Dec | N-0203 | 12,617 | 6,258 | 67 (NK 45, It 21, HU 1) | 49 = 30 + 19 | 491 / 67 (13.6 %) | 82.6 % | ✓; NK lab backlog 86–102 |
| Fri 4 Dec | N-0204 | 12,668 | 6,289 | 51 (NK 33, It 15, HU 3) | 31 = 20 + 11 | 631 / 51 (8.1 %) | 82.4 % | ✓; Nord-Ubangi 10 samples incl. re-samples all negative |
| Sat 5 Dec | N-0205 | 12,758 | 6,332 | **90** (It 43, NK 42, HU 4, Tsh 1) | 43 = 30 + 13 | 443 / 90 (20.3 %) | 81.0 % | ✓; highest day since 17 Nov; Masereka CT strike begins; Lukaya attack that evening |
| **Sun 6 Dec** | **N-0206** | **12,840** | **6,384** | 82 (NK 49, It 32, HU 1) | **52** = 36 + 16 | ~518 / 81 | 75.0 % (NK 66.4) | ✓ — week 49 = 474 / 302; **harmonisation box first appears**; format change |
| Mon 7 Dec | N-0207 | 12,888 | 6,416 | 48 (NK 36 [Beni 21, Oicha 7], It 11, HU 1) | 32 = 15 + 17 | ~401 / 78 | 81.2 % (NK 76.8) | ✓; Belabela bodies un-sampled; PoC Lolwa / Bavamazuwa silent; PPL printed 225 |
| Tue 8 Dec | N-0208 | 12,956 | 6,445 | 68 (NK 38, It 28, HU 2) | 29 = 15 + 14 | ~581 / n.a. | 81.6 % | ✓; = ECDC 10 Dec; Viadana "cas positif évadé"; PPL 272 |
| Wed 9 Dec | N-0209 | 13,037 | 6,495 | 81 (NK 41, It 39, Tsh 1) | **50** = 35 + 15 | ~578 / n.a. | 83.8 % (NK 80.5) | ✓; NK bulletin 209 = 3,757 |
| Thu 10 Dec | N-0210 | 13,105 | 6,545 | 68 (NK 42, It 24, HU 2) | 50 = 27 + 23 | ~461 / 71 | 80.0 % (HU 63.9) | ✓ |
| Fri 11 Dec | N-0211 | 13,158 | 6,575 | 53 (NK 29, It 22, HU 2) | 30 = 15 + 15 | ~531 / 76 | 82.8 % | ✓ |
| Sat 12 Dec | N-0212 | 13,210 | 6,598 | 52 (NK 35, It 14, HU 3) | 23 = 14 + 9 | ~564 / 67 (NK new-sample positivity 7 %, It 6.3 %) | 82.0 % | ✓; Beni BCZ paralysed; = epiforecasts observation file's last day |
| **Sun 13 Dec** | **N-0213** | **13,278** | **6,635** | stated **67** (NK 51 [Beni 26, Katwa 7], It 15, HU 1) | stated 36 = 29 + 7 | ~500 / n.a. | 79.0 % (NK 74.9, HU 71.9, It 90.4) | **seam: cumulative +68 / +37** — Nord-Ubangi 10 / 1 → 11 / 2 (Wapinda), stated 0, no narrative; **anchor**; "Aucune nouvelle zone" (69/178); À ventiler 493 unchanged |
| Mon 14 Dec | N-0214 | not published at the cutoff | | | | | | |

"Δ check" = the change in the cumulative equals the SitRep's stated 24-hour count, nationally and per province (checked
programmatically on Tableau 1 and Tableau 2 for cases and deaths). From N-0206 the headline box no longer prints a national
sample total; "~" values are the sums of the provincial laboratory bullets (Nord-Kivu + Ituri + Haut-Uélé + others where
stated) and "n.a." marks days on which a province's positives line is garbled. Week 49 = 12,840 − 12,366 = **474** / 6,384 −
6,082 = **302**, exactly the sum of the seven stated daily counts (60 + 58 + 66 + 67 + 51 + 90 + 82; 40 + 40 + 47 + 49 + 31 + 43
+ 52); week 50 = 13,278 − 12,840 = **438** / 6,635 − 6,384 = **251** on the cumulative basis against 437 / 250 stated (48 + 68 +
81 + 68 + 53 + 52 + 67; 32 + 29 + 50 + 50 + 30 + 23 + 36), the +1 / +1 being the silent Wapinda entry. Community swab-positive
deaths were 194 of 302 (**64 %**) in week 49 and 150 of 250 (**60 %**) in week 50 (63 % in week 48). The day-of-week profile
over weeks 45–50 (printed by the script) is Mon 0.137, Tue 0.158, Wed 0.160, Thu 0.140, Fri 0.131, Sat 0.133, Sun 0.142 for
cases; week 50 was mid-week-heavy (81 on the Wednesday) with a strong Sunday (67; the previous Sundays printed 82, 48, 65,
56). Publication lag was 1.5–2.0 days throughout.

**The harmonisation.** Ituri cumulative deaths by SitRep: 3,904 (29 Nov) → 3,919 → 3,932 → 3,946 → 3,963 → 3,974 → 3,994 →
4,014 (6 Dec) → 4,023 → 4,032 → 4,052 → 4,070 → 4,085 → 4,089 → 4,104 (13 Dec); each increment equals the stated Ituri 24-hour
deaths. The "À ventiler" row prints **0 cases / 493 deaths in every Tableau 2 from N-0199 to N-0213** (N-0208 prints
"#DIV/0!" in its CFR cell), footnoted as CTE deaths "en cours de ventilation pour être classifiés par zone de santé"; zone
deaths + 493 = province deaths each day. National CFR 49.2 → 50.0 %, Ituri 47.2 → 47.7 %, Nord-Kivu 56.1 → 57.1 %. Forty-four
reports (N-0170…N-0213) are on the reverted series. **New this fortnight**: from N-0206 every SitRep carries the box "Un
travail sur l'harmonisation et la conciliation des données est en cours … entre le pilier Gestion des Données et les
provinces de l'Ituri et de Tshopo. Une réunion d'harmonisation avec les parties prenantes sera tenue pour validation", and
N-0206 §2.15 names the "poursuite du processus de ventilation des décès non attribués aux zones de santé, particulièrement
en Ituri"; N-0207 / N-0208's coordination box adds "discordances entre piliers sur certaines données". No adjustment has been
applied through N-0213. The only reconciliation that did land inside the window is the frontline-worker count (158 carried
since 17 Aug → 225 → 272), which does not touch the case or death totals.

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
| **2026-12-13 (wk50)** | **438** | **251** | **0.924** | **13,278** | **6,635** |

Weeks 30–37 are the corrected series from the previous runs' corrections registers; weeks 38–48 from the daily tables of the
earlier runs; weeks 49 and 50 are computed from the daily table above. The sd of the weekly log step over weeks 31–50 is
**0.107**; the last four steps are +0.03, +0.06, −0.01, −0.08. The published model's one-week forecasts for the two weeks:
the 1 Dec build's 493 (357–673) for the week to 1 Dec saw 463 (its own computation: 12,484 − 12,021), and the frozen 5 Dec
fit's 30 % 481–561 for the week to 12 Dec saw 452 — both high, the second below its 30 % band.

### 2.3 Provincial structure

| province | cum 13 Dec (cases / deaths) | wk47 | wk48 | **wk49** (daily 30 Nov – 6 Dec) | **wk50** (daily 7–13 Dec) | wk49 / wk50 deaths | CFR |
|---|---|---|---|---|---|---|---|
| Ituri | 8,605 / 4,104 (28/36 HZ) | 199 | 185 | **187** (28, 27, 21, 21, 15, 43, 32) | **153** (11, 28, 39, 24, 22, 14, 15) | 110 / 90 | 47.7 % |
| Nord-Kivu | 3,914 / 2,233 (18/34) | 227 | 255 | **271** (30, 30, 42, 45, 33, 42, 49) | **272** (36, 38, 41, 42, 29, 35, 51) | 182 / 160 | 57.1 % |
| Haut-Uélé | 609 / 252 (8/13) | 27 | 30 | **15** (2, 1, 3, 1, 3, 4, 1) | **11** (1, 2, 0, 2, 2, 3, 1) | 7 / 0 | 41.4 % |
| Tshopo | 121 / 38 (7/23) | 1 | 10 | 1 | 1 (Makiso, 9 Dec) | 3 / 0 | 31.4 % |
| Bas-Uélé | 13 / 4 (4/11) | 0 | 0 | 0 | 0 | 0 | one evaded positive "à clarifier" (8 Dec) |
| Sud-Kivu | 3 / 1 | 0 | 0 | 0 | 0 | 0 | no case since 29 May |
| Sud-Ubangi | 2 / 1 | 0 | 0 | 0 | 0 | 0 | 71 days without a case |
| Nord-Ubangi | 11 / 2 (2/11) | 0 | 0 | 0 | **1** (silent, 13 Dec) | 0 / 1 | 18.2 % |

69 of 178 health zones affected ("Aucune nouvelle zone de santé touchée" on every day; Kibirizi, 22 Nov, is still the
newest); 19 zones ≥ 42 days without a case, 5 at 22–42 days (N-0213). Zone deltas on the cumulative basis, **wk49 → wk50**
(cum at 13 Dec): **Beni 133 → 128** (1,373 / 893, CFR 65 %), Bunia 37 → 28 (2,275 / 845), Mandima 37 → 27 (792 / 394), Rwampara 34
→ 26, Katwa 15 → **35** (779 / 509), Oicha 30 → 21, Mutwanga 36 → 20 (221 / 94), Nizi 12 → 20, Mambasa 18 → 13, Musienene 17 →
14, Mabalako 11 → 12, Kyondo 4 → **12**, Lolwa 2 → **10**, Kalunguta 6 → 9, Mongbwalu 12 → 8, Butembo 5 → 8, Mangala 20 → 7,
Lita 7 → 7, Vuhovi 1 → 7, Wamba 2 → 5, Watsa 8 → 4, Masereka 8 → 3, Komanda 0 → 3, Lubero 3 → 3, Bambu 0 → 2, Fataki 1 → 2,
Pawa 2 → 1, Isiro 1 → 1, Makiso-Kisangani 0 → 1, Wapinda 0 → 1 (silent); Nia-Nia 3 → 0, Boma Mangbetu 2 → 0, Drodro 2 → 0,
Mahagi 1 → 0, Rimba 1 → 0, Biena 2 → 0, Kabondo 1 → 0; **zero in both weeks**: Goma, Kayna, Kibirizi, Alimbongo, Manguredjipa,
Tchomia, Kilo, Damas, Nyankunde, Adja, Aungba, Ariwara, Logo, Gethy, Kambala, Boga, Aru, Dungu, Gombari, Rungu, Bafwasende,
Lubunga, Mangobo, Wanie-Rukula, Miti-Murhesa, Buta, Viadana, Dakwa, Ganga, Bulu, Yakoma. Beni + Bunia + Mandima = 42 % of
week 50 (44 % of week 49); the Nord-Kivu–Ituri border belt (Beni, Oicha, Mabalako, Mutwanga, Mandima, Mambasa, Komanda,
Lita) = 228 = **52 %** of week 50 (56 % of week 49). The last two weeks' provincial mix (the descriptive hotspot read used in
§6) is **Nord-Kivu 60 %, Ituri 37 %**, Haut-Uélé 3 %, Tshopo 0.2 %, Nord-Ubangi 0.1 % — the second run in which Nord-Kivu is the
larger province, now by a wide margin. The Nord-Kivu provincial coordination's own ledger (Radio Okapi, 12 Dec: 3,953 /
2,390 at 11 Dec) runs **+125 cases and +197 deaths above INSP's 3,828 / 2,193** on the same date (previous gap +97 / +182 on 26
Nov); Katwa's and Butembo's local counts run +88 / +43 cases above INSP (10 Dec); Mandima's MCZ counts 511 deaths against
INSP's 394 — the national series is the one forecast.

### 2.4 Operational indicators, weeks 49–50 (INSP N-0200…N-0213)

- **Laboratory**: 443–631 samples/day in week 49 (positivity 8.1–20.3 %), ~400–580/day in week 50 (the headline no longer
  prints a total); Nord-Kivu 245–291 samples/day with new-sample positivity falling from 23.7 % (7 Dec) to **7 %** (12–13 Dec)
  and post-mortem positivity 28–42 %; Ituri new-sample positivity 12.7–26.1 % → **6.3 %** (13 Dec); Nord-Kivu backlog 86–102
  "en cours" (2–3 Dec); Haut-Uélé **3 of 13 labs** throughout (12–58 samples/day); Bas-Uélé 52 samples 7–13 Dec, 0 positive;
  Nord-Ubangi 10 samples incl. re-samples all negative (4 Dec), GeneXpert installed at Yakoma; Tshopo swabbing of deaths 0 of
  12 (4 Dec), 2 of 14 (week 50; refusals, no trained morgue staff, no incinerators).
- **Alerts**: 4,249–5,944 notified a day, 6–11 % validated as suspects, 78–86 % of validated suspects investigated; the INSP
  week-48 communiqué puts the investigation rate at **20 %**.
- **Contacts**: 28,319–39,496 under follow-up; 75.0–83.8 % seen; Nord-Kivu **66.4–80.5 %** (74.9 % at the anchor; 4,618 of 5,922
  not seen on 7 Dec = 78 % of the national shortfall), Haut-Uélé **63.9–82.5 %** (71.9 %), Ituri 84–93 % (90.4 %); the 95 %
  threshold never met.
- **Community deaths**: 64 % of week 49's and 60 % of week 50's stated deaths were swab-positive community deaths; Beni alone
  43–45 % of the daily community deaths (13 of 29 on 13 Dec); Nord-Kivu **99 pending burials** (Africa CDC, 7 Dec), 78 SDB
  "reportés au jour suivant" (13 Dec), 1–2 bodies a day neither swabbed nor secured (Kyondo, Mabalako, Musienene, Vuhovi);
  two ADF-attack bodies at Belabela un-sampled; Ituri's PoCs have intercepted 204 bodies cumulatively (22 positive).
- **Beds / isolation**: 1,197 (30 Nov) → 970 (6 Dec) → **1,102 (13 Dec)**; Nord-Kivu 613–718 patients in beds (158–187
  confirmed, 24–27 critical, "capacité d'accueil insuffisante", data missing for Oicha / Kyondo / Masereka); Ituri 303–370
  (29–34 % occupancy, 7 of 38 ambulances down); recoveries 3,451 → 3,729 (+161 in week 49, +117 in week 50); 272 frontline
  workers infected cumulatively (Ituri 180, NK 47, HU 32, Tshopo 12, BU 1; one new in Beni on 5 Dec).
- **Security / access**: Beni BCZ paralysed 30 Nov and 12 Dec; Ngongolio sabotage attempt contained (1 Dec); Rungu population
  fled (1 Dec); Lukaya ADF attack with two WHO-contracted drivers killed (5 Dec); seven Ituri zones cut off ~two weeks, 31 WHO
  staff evacuated, Nizi 80 % displaced with 2 of 20 facilities open; Plaine Savo fighting and MSF's Drodro suspension (11–12
  Dec); PoC Butuhe closed since 26 Sep, Avakubi and Iga-Barrière non-functional, Lolwa / Bavamazuwa not reporting; Teturi
  (Mambasa) blocked; Tshopo: two treating physicians arbitrarily arrested in Lubunga; Bas-Uélé: pay commission sequestered at
  Ganga; Haut-Uélé refused access to a military camp at Isiro for a death alert; WHO counts 119 attacks on health care.
- **Workforce / pay**: Masereka CT strike 5–13 Dec; PoC providers three months and some CREC actors > 4 months unpaid in
  Nord-Kivu; 13 of 28 Ituri zones not covered for primes; Nizi > 300 agents up to four months unpaid; the US suspended
  hazard-pay funding for ~2,000 state-payroll responders for work after 6 Dec; Beni's > 100-provider protest of 14 Dec with the
  EDS strike suspended on an unpaid promise; "ville morte" called for 16 Dec; the Butembo / Katwa / Musienene and Isiro
  strikes of November have no published settlement.
- **Vaccination / trials**: Ervebo Nord-Kivu 6,901 (30 Nov) → **9,796** (13 Dec; 8,028 PPL + 1,768 contacts), Haut-Uélé 8,162
  (94 % of pre-registered), Tshopo 16,809, Ituri 6,174 (12 Dec); Tumaini > 350 enrolled, mRNA-1469 from 7 Dec; PARTNERS > 1,100
  and EBO-PEP > 800 with no results yet. **Nothing here bends a four-week forecast of reported counts**: ring vaccination of
  contacts at ~500 doses a day in a province with ~270 cases a week, trial doses in the hundreds, unknown efficacy, a ~10-day
  immunity lag.

### 2.5 Response context, 30 Nov – 15 Dec (what could move *reported* counts in the window)

- **Detection-suppressing** (argue for an artefact share in any dip and for lumpy catch-up later): the Beni payment crisis
  (BCZ paralysed twice, the 14 Dec protest, the EDS strike on an unpaid promise, the 16 Dec "ville morte") in the zone that
  reports 29 % of national cases and ~45 % of community deaths; the US hazard-pay suspension from 6 Dec (strike risk across
  ~2,000 workers); Nizi / Mangala / Bunia arrears; the Masereka strike and the Oicha / Kyondo / Masereka data gap; seven
  Ituri zones cut off with Nizi's samples not reaching the lab; the Plaine Savo attack and Drodro suspension; Haut-Uélé's
  3 of 13 labs; Tshopo's 2 of 14 swabs; Bafwasende silent since late October; the Viadana evaded positive; PoC Lolwa /
  Bavamazuwa silent. These raise `P_SHOCK` to 0.25.
- **Detection-raising**: the national RRT in Mabalako (15 Dec), Red Cross vehicles for the Beni / Oicha SDB teams and 1,831
  sanitation hires in Beni (15 Dec); positivity down to 6–7 % on ~500 samples/day (testing reaching deeper); free care in 14
  Ituri zones; the Nord-Kivu funeral ban; the announced harmonisation (the Nord-Kivu ledger +125 / +197, Katwa +88, Butembo
  +43, Mandima +117 deaths — any reconciliation is a step up); Haut-Uélé's 4,000 extra Ervebo doses in Durba.
- **Transmission-raising**: Nord-Kivu 255 → 271 → 272 (Beni 128 at a 65 % CFR, Katwa 35 with 11 of 26 imported from Ituri
  and Mabalako, Kyondo 12, Musienene 14, Mabalako "doubled"); 74,000 + 40,000 newly displaced including five confirmed patients
  and > 1,000 contacts from Cantine; > 1,000 contacts lost in Nizi; "one confirmed case in three identified only after death";
  89 % of confirmed cases never on a contact list; a quarter of patients under five (UNICEF: under-5 CFR 71 %); Katwa's and
  Butembo's officials asking residents to stop hiding the sick; the Uvira displacement toward Burundi.
- **Transmission-lowering / neutral**: Ituri 187 → 153 (Bunia 28, Mandima 27, Rwampara 26, Mangala 7, Mongbwalu 8), Haut-Uélé
  15 → 11, Tshopo 1 / 1, four provinces inactive > 42 days and 19 zones silent ≥ 42 days; SE47's EpiEstim Beni 0.88 / Bunia
  0.80 and the model's Ituri R 0.59–1.23 centred under 1; positivity drifting down; Ervebo 9,796 in Nord-Kivu; Oicha's and
  MSF Beni's discharges; the MoH's "amélioration … dans plusieurs provinces" (8 Dec).

---

## 3. Corrections register and evaluation of the previous run (2026-12-02)

**No publication gap, one seam.** Every SitRep N-0200…N-0213 exists. The previous anchor (12,366 / 6,082) is confirmed
unchanged by the N-0200 arithmetic (12,366 + 60 = 12,426) and by WHO AFRO ESR 29 (12,366 / 6,082 at 29 Nov). Every published
daily delta 200 → 212 reconciles nationally, per province and per zone; the anchor day's +68 / +37 against a stated 67 / 36
is the silent Nord-Ubangi (Wapinda) entry — +1 case / +1 death inside the NB noise, carried on the cumulative basis the
forecasts are scored on (the previous Nord-Ubangi "Radi-one" positive of 28 Nov was re-sampled negative on 4–5 Dec, so this
is a different, unexplained entry). The +314 harmonisation was not re-applied (§2.1); the harmonisation box is new.

**Scoring the 2026-12-02 forecast against weeks 49 and 50 (realised 474 / 302 and 438 / 251; anchor 13,278 / 6,635):**

| | forecast median | realised | ratio | 50 % band | 80 % band | 90 % band |
|---|---|---|---|---|---|---|
| +1 new cases (wk49) | 470 | 474 | **1.009** | 411–536 (inside) | 363–605 | 335–653 (inside) |
| +1 new deaths (wk49) | 247 | 302 | **1.223** | 212–287 (**outside**) | 186–334 (inside) | 171–379 (inside) |
| +2 new cases (wk50) | 471 | 438 | **0.930** | 387–574 (inside) | 323–686 | 290–767 (inside) |
| +2 new deaths (wk50) | 246 | 251 | **1.020** | 201–303 (inside) | 168–372 | 151–434 (inside) |
| +1 cumulative cases | 12,836 | 12,840 | — | 12,777–12,902 (inside) | | 12,701–13,019 (inside) |
| +1 cumulative deaths | 6,329 | 6,384 | — | 6,294–6,369 (**outside**) | 6,268–6,416 (inside) | 6,253–6,461 (inside) |
| +2 cumulative cases | 13,312 | 13,278 | — | 13,184–13,462 (inside) | | 13,030–13,732 (inside) |
| +2 cumulative deaths | 6,582 | 6,635 | — | 6,514–6,668 (inside) | | 6,434–6,868 (inside) |
| turning point, cases +1 | continued 0.56 / peak 0.23 / reacc 0.21 | r = log(474 / 472.2) = +0.004 → `continued_trend` (inside ±0.15) | | | | |
| turning point, cases +2 | continued 0.37 / peak 0.30 / reacc 0.30 / plateau 0.03 | r = log(438 / 472.2) = −0.075, no intermediate excursion → `continued_trend` | | | | |
| turning point, deaths +1 | continued 0.50 / peak 0.25 / reacc 0.25 | r = log(302 / 246.7) = **+0.202 → `reacceleration`** (given 0.25) | | | | |
| turning point, deaths +2 | continued 0.32 / peak 0.31 / reacc 0.31 / plateau 0.06 | r = log(251 / 246.7) = +0.017, intermediate +0.20 < 0.30 → `continued_trend` | | | | |
| death revision | P(landed by +2) 0.06 | did not land | | | | |
| spillover +1 / +2 | ANY imported 0.145 / 0.270, Uganda 0.097 / 0.186 | no neighbour reported a confirmed case by the cutoff (§6) | | | | |

The case call — a flat plateau around ~470 with no observed day — was realised on the median at +1 (ratio 1.009, the
series' best +1 score since week 46) and 7 % high at +2, both inside the 50 % bands: the no-change null (480) erred by 6 and 42
against the forecast's 4 and 33. **The death call missed at +1**: week 49's 302 deaths (the highest since week 43's 285; 64 %
community; Nord-Kivu 182 on 271 cases, Ituri 110 on 187) sat above the 50 % band on a death/case ratio of 0.634 against the
assumed 0.522 — the organic ratio moved, not the case count; week 50 reverted to 0.557 and the +2 death call was realised
(ratio 1.020). The death turning point at +1 therefore printed `reacceleration` (given 0.25) while the +2 classification
(`continued_trend`, given 0.32) was realised because the spike did not reach the ±0.30 excursion band. The published model's
one-week-ahead for the week to 1 Dec (493) saw 463 (ratio 0.94) and its frozen 5 Dec forecast (521 median) saw 452 (0.87): it
has now over-predicted cases at five consecutive frozen cut-offs. The 90 % bands have contained 18/19 at +1 and the 50 %
bands 15/19 for cases; for deaths the +1 50 % band has missed twice in nineteen runs.

**What changes as a result** (§4.1): (i) the plateau regime and the level blend are kept — the thirteen-week range is still
383–508 and 438 sits inside it; (ii) the growth-prior window grows with the plateau (`TREND_WEEKS` 11 → 13: 475 … 438 →
+0.001/week, the shrunk prior +0.000); (iii) the long-run attractor **stays at 0**: two consecutive declines (−1.3 %, −7.6 %)
do not meet the three-step rule, and the evidence splits (§4.1 step 2); (iv) there is **no observed day inside +1** (N-0214 not
published), so the +1 band is a full-week band; (v) `P_SHOCK` rises **0.20 → 0.25** for the Beni payment crisis, the US pay
suspension and the Masereka / Ituri gaps inside +1/+2; (vi) the death ratio moves to its four-week mean **0.564** (the mix has
shifted to Nord-Kivu) and the **death-revision mixture is raised** (0.03 → 0.06 at +1; 0.10 → 0.20 at +4; size 314 → 250 with
sd 0.30 → 0.40) because the harmonisation is now announced in every SitRep with a validation meeting pending; (vii)
Spillover retires the Kasindi and Haut-Uélé escapee exposures, lowers South Sudan's share and multiplier after the Yei
negatives and a belt share back at 0.9 %, keeps Uganda's 1.3 (belt 7.8 % → 4.6 %, mean 6.2 %), keeps CAR's 1.2 for the silent
Wapinda entry and MSF's withdrawal, adds a small CAR exposure for the Viadana evaded positive, updates the base rate to
10,980 cases; (viii) Underreporting reads the model's updated `p_drc_national` (0.56) and nudges the chain-visibility (0.30),
alert-cascade (0.42) and community-death (0.57) signals down one notch each; (ix) Late reporting raises the backlog shares
to 0.15 (cases) and 0.16 (deaths).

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
| wk50 | 438 | (no +1 run; +2 of 12-02: 471) | (0.93 at +2) |

Geometric-mean realised/forecast **0.980**, log-sd **0.160** (was 0.978 / 0.164; printed by the script from `TRACK_RECORD`,
which carries +1 entries only). The empirical log-sd implies a 90 % half-width of 1.645 × 0.160 = 0.26 in log space; this
run's model-based +1 band is ×0.71–1.40 of the median (log half-width ≈ 0.34; no day of the week is observed and `P_SHOCK` is
higher), a touch wider than the empirical error, as a full-week band in a disrupted fortnight should be. Directionally, the
no-change null has beaten eight of nineteen calls; the nine flat forecasts of the series (runs 10-07 to 12-02) are its nine
most accurate.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = 0.7 × 438 + 0.3 × 474 = **448.8** (`LEVEL_WEIGHTS = (0.7, 0.3)`); `level_deaths` = 0.7 × 251 +
   0.3 × 302 = 266.3. Judgment call: "now" is a blend rather than the latest week because the series' one-step noise (sd
   0.107) is larger than its drift; week 50 is complete and reconciles everywhere, but its step (−7.6 %) is inside one noise
   sd and its Sunday (67, Nord-Kivu 51) was the week's second-highest day. The last three weeks' mean (464) and the
   thirteen-week mean (463) sit above the blend, the seven-day run-rate (62.6/day = 438) below it. The same weights apply to
   deaths; the death level (266.3) carries 30 % of week 49's spike.
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × OLS slope of log(weekly cases) over the last TREND_WEEKS = 13
   weeks` = 0.5 × (+0.001) = **+0.000**. The script prints the slope for every window: 3-week −0.046, 4-week −0.012, 5-week
   +0.003, 6-week +0.001, 7-week −0.003, 8-week −0.010, 9-week −0.010, 10-week −0.007, 11-week −0.007, 12-week +0.002,
   **13-week +0.001**; the two-week end-point slope is −0.046. The rule written into the script: the trend window is the
   current regime, never shorter than the regime's lowest point plus its rebound — the regime began when the series left the
   570–590 level in week 38, so the window is thirteen weeks and contains the week-39 trough, which is why the long window
   reads flat while the three-week window reads −4.6 %/week.
   - `SHRINK_TREND = 0.5`: the no-change null has beaten eight of nineteen directional calls.
   - `G0_SD = 0.13`: the sd of the weekly log step over weeks 31–50 is 0.107; the OLS slope averages thirteen weeks.
   - `PHI = 0.70`, **`G_LONGRUN = 0.0`** (unchanged). The rule that moved the attractor to −0.01 after three consecutive
     declines (run 11-18), back to 0 when the run ended (11-25) and held it at 0 against two rises (12-02) is applied again:
     two consecutive declines (−1.3 %, −7.6 %, both inside one noise sd) do not earn a negative attractor. What would argue
     for a lean up: Nord-Kivu 255 → 271 → 272 (Beni 133 / 128 at a 65 % CFR, Katwa 15 → 35 with 11 of 26 imported, Kyondo 4 →
     12, Musienene 14, Mabalako "doubled since the latest attacks" with ~1,000 contacts untraced), Nord-Kivu now 60 % of
     the last two weeks, the published model's 565 (407–771) for the week to 19 Dec with Katwa P(R > 1) 71 %, Musienene
     52 %, Mutwanga 46 % and a Nord-Kivu R of 0.71–1.54, WHO's "nous nous attendons à une recrudescence" for the cut-off
     Djugu zones, 114,000 newly displaced including confirmed patients and > 1,000 contacts, Reuters' "continue to rise
     rapidly in North Kivu", "one confirmed case in three identified only after death". What would argue for a lean
     down: the model keeps Rt 0.92–1.07 (30 %) and growth −0.006 to +0.005/day, and its case stream has over-predicted at
     five consecutive frozen cut-offs (pooled bias +0.3; the 5 Dec fit's 481–561 saw 452); Ituri 187 → 153 with SE47's
     EpiEstim Bunia 0.80 / Beni 0.88 and the model's Ituri R 0.59–1.23 centred under 1; positivity down to 6–7 % on ~500
     samples/day; Haut-Uélé 15 → 11, Tshopo 1 / 1, four provinces inactive, 19 zones ≥ 42 days silent; the Beni payment
     crisis and the US pay suspension suppressing *reported* counts in +1/+2; Ervebo 9,796 in Nord-Kivu. The two sides
     balance; with the attractor at 0 and PHI 0.7, the central path is flat and its lean is the shrunk prior, +0.000.
   - `G_INNOV_SD = 0.10`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic median path is g = 0.000 at every horizon → 448.8 expected cases on a full week; the simulated medians
   (447, 448, 447, 447) sit ~0.4 % below it because the negative-binomial and shock mixtures are right-skewed around the mean.
3. **Observation noise and the unobserved +1 week.** Reported weekly counts are negative-binomial around the path mean
   with `NB_SIZE_CASES = 80` (CV ≈ 0.11 at 450/week; daily counts ranged 48–81 this week and 51–90 last week, but the weekly
   aggregate's log steps stay at ±0.01–0.08) and a **reporting-shock mixture**: with probability **`P_SHOCK = 0.25`** (raised
   from 0.20) a week's reported count is multiplied by `exp(N(0, SHOCK_SD = 0.22))` — the 22 Jul WHO batch, the 22 Aug
   incomplete day, the 26 Sep Mandima dump, the unpublished 3 Oct and 2 Nov days, the 40 / 97 pair of 17–18 Oct, the −1 seam
   of 12 Oct, the −10 Beni revision of 21 Oct, the 88 / 96 pair of 24–25 Oct, the +3 silent Yakoma entry of 28 Oct, the 30–31
   Oct death harmonisation / reversion, the 41 of 7 Nov, the Nord-Kivu 7 of 13 Nov, the Lubunga +2 / −2 of 15–16 Nov, the 109
   / 43 / 39 of 17–20 Nov, the 87 / 48 pair of 26 / 29 Nov, the 90 / 82 / 48 sequence of 5–7 Dec and the silent Wapinda +1 of 13
   Dec are the precedents, and the +1/+2 windows carry the named one-off events of §2.5 (the Beni payment crisis and the 16
   Dec "ville morte", the US hazard-pay suspension, the Masereka strike and the Oicha / Kyondo / Masereka data gap, the
   cut-off Djugu zones, Plaine Savo / Drodro, Haut-Uélé's labs, Tshopo's swabs on the suppressing side; the Mabalako RRT, the
   SDB vehicles and hires, deeper testing, free care, the ledgers and the announced harmonisation on the other). The shock
   is symmetric: the suppressing side is heavier in count of events but the raising side includes the one channel (a
   reconciliation) that can move the series by a week's worth at once; neither is certain. The higher `P_SHOCK` widens the +1
   band from ×0.71–1.39 to ×0.71–1.40 of the median — a small effect, because the NB noise and the growth prior dominate. **No
   day of the +1 week is observed** (`OBSERVED_IN_WINDOW = []`): N-0214 was not uploaded at the cutoff.
4. **Deaths.** (a) Organic: reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`,
   negative-binomial with `NB_SIZE_DEATHS = 50`, where `dcr` is logit-normal around `DCR_MEAN = 0.564` (the last four weeks'
   deaths divided by the same lagged mix: 0.531, 0.531, **0.634**, **0.557**) with `DCR_SD_LOGIT = 0.15` and no drift
   (`DCR_DRIFT_PER_WEEK = 0`). `DCR_LAG_WEIGHT = 0.35` because roughly a third of a week's confirmed deaths are deaths in care
   of cases confirmed earlier (community deaths, 60–64 % of the total, are confirmed and counted as cases on the same day).
   No drift, but the mean is four points higher than last run's 0.522: the provincial mix has moved to Nord-Kivu (CFR 57.1 %,
   Beni 65.0 %; 60 % of the last two weeks' cases) and week 49 was the highest death week since week 43; Reuters (15 Dec):
   the cumulative CFR has reached 50.0 %; the model's delay-corrected confirmed CFR is 48.3 % (45.4–51.2 %). The organic +1
   death median is **248** against a level of 266.3 (which carries 30 % of the spike) — the organic path says the spike was a
   one-week excursion.
   (b) **Revision mixture** (`DEATH_REVISION_P_CUM = (0.06, 0.12, 0.16, 0.20)`, `DEATH_REVISION_SIZE = 250`,
   `DEATH_REVISION_SIZE_SD_LOG = 0.40`): on each path a reconciliation step enters the INSP cumulative death series in at
   most one horizon week, with cumulative probability 0.06 by the end of +1, 0.12 by +2, 0.16 by +3, 0.20 by +4 (a hazard
   0.06, 0.06, 0.04, 0.04), landing in that week's reported new deaths; its size is 250 × exp(N(0, 0.40)), i.e. a central 90 %
   range of ~130–480 that covers the Mandima-type (+117), Nord-Kivu-type (+197) and Ituri (+314) gaps. Cases are untouched
   (a Nord-Kivu-type +125 case step is inside the shock mixture). What changed since last run's 0.03 → 0.10: the exercise is
   now announced in every SitRep since N-0206 ("une réunion d'harmonisation … sera tenue pour validation"; "ventilation des
   décès non attribués … particulièrement en Ituri"), Africa CDC restates it, the Nord-Kivu ledger gap widened to +197
   deaths, Mandima's MCZ counts +117, ECDC recalls the 314. What keeps it below one in four: the box has stood for eight
   reports without an adjustment, the 493 are already inside the national total (a zone allocation is national-neutral),
   WHO / ECDC / US CDC still print the reverted series, and a Tshopo-type reconciliation can also subtract (the Lubunga −2).
   The script prints the realised share: the revision landed on 0.198 of paths (0.060 / 0.118 / 0.157 / 0.198 by +1…+4).
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution, i.e. the bounds of
the central q % interval; `median` is the 0.5 quantile. Counts are rounded to integers after quantile extraction and the
ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 | 316 | 390 | **447** | 511 | 625 |
| cases | new | +2 | 271 | 367 | **448** | 545 | 729 |
| cases | new | +3 | 233 | 344 | **447** | 580 | 850 |
| cases | new | +4 | 202 | 324 | **447** | 616 | 983 |
| cases | cumulative | +1 | 13,594 | 13,668 | **13,725** | 13,789 | 13,903 |
| cases | cumulative | +2 | 13,904 | 14,054 | **14,178** | 14,323 | 14,579 |
| cases | cumulative | +3 | 14,169 | 14,416 | **14,631** | 14,890 | 15,367 |
| cases | cumulative | +4 | 14,400 | 14,759 | **15,087** | 15,496 | 16,302 |
| deaths | new | +1 | 174 | 217 | **252** | 296 | 432 |
| deaths | new | +2 | 156 | 209 | **256** | 317 | 474 |
| deaths | new | +3 | 135 | 197 | **255** | 335 | 508 |
| deaths | new | +4 | 116 | 186 | **257** | 357 | 578 |
| deaths | cumulative | +1 | 6,809 | 6,852 | **6,887** | 6,931 | 7,067 |
| deaths | cumulative | +2 | 6,995 | 7,080 | **7,155** | 7,251 | 7,465 |
| deaths | cumulative | +3 | 7,163 | 7,301 | **7,428** | 7,585 | 7,866 |
| deaths | cumulative | +4 | 7,309 | 7,515 | **7,701** | 7,932 | 8,355 |

(The CSV carries all nineteen quantile columns; the five shown are the ones a reader checks first. The organic death
quantiles, printed by the script, are 173 / 248 / 353 at +1 and 115 / 251 / 539 at +4 for q05 / q50 / q95.)

**Why this path.** Thirteen weeks of oscillation between 383 and 508 around a mean of ~463, the last four steps +3 %, +6 %, −1 %
and −8 %, all within one noise sd; a complete and clean data fortnight; positivity falling to 6–7 % on ~500 samples/day; a
published Rt of 0.92–1.07 whose case forecasts have run high for five cut-offs; Nord-Kivu's third rise (Beni 128, Katwa 35,
Kyondo 12, Mabalako "doubled") against Ituri's fourth ease (153; Mangala 7, Mongbwalu 8) and Haut-Uélé's (11); the response
visibly weaker (contacts 79.0 %, seven zones cut off, Nizi's samples not reaching the lab, the Beni pay crisis, the US
suspension) — which this run treats as a plateau whose engine keeps rotating (Beni–Mutwanga–Bunia–Mandima–Rwampara in week
49; Beni–Katwa–Bunia–Mandima–Rwampara–Oicha–Nizi in week 50) and which, by the series' own rule, has not earned a lean in
either direction. The four-week increment median is **1,809** cases (90 % 1,122–3,024) against the flat-at-448.8 null of 1,795
and the published model's ~565-a-week trajectory (~2,260 if sustained). Against the model's 565 (407–771) for the week to 19
Dec, this run's 447 (316–625) is 21 % lower: this run reads the model's stream as biased high (its own evaluation page: bias
+0.3, relative skill 2.4 vs persistence) and the last week's 438 as data, not as a dip to be corrected.

**Interval width across horizons.** The 90 % band on new cases is ×0.71–1.40 of the median at +1 and ×0.45–2.20 at +4:
the growth-rate random walk compounds (the sd of the cumulative log-growth grows roughly as √k × 0.10 on top of the g₀
uncertainty of 0.13), while the observation-noise share of the width is roughly constant; the +1 band is a full-week band
because no day is observed, and a shade wider than last run's for `P_SHOCK` 0.25. For cumulative counts the *relative* width
narrows with the anchor in the denominator (13,594–13,903 at +1 is ±1.1 %; 14,400–16,302 at +4 is ±6.3 %) even as the
absolute width grows, because the anchor is observed. **Deaths are wider and right-heavy**: the organic band is ×0.70–1.42 at
+1 (smaller NB size, ratio uncertainty), and the revision mixture puts a second, broad mode ~130–480 above it carrying 6 % of
the mass at +1 (the hi80 → hi90 step 353 → 432 in the CSV is where the mixture's upper mode begins; last week 334 → 379 at
3 %) and 20 % by +4 (where, spread over four landing weeks, it widens the band rather than splitting it: 116–578 for +4 new
deaths, 7,309–8,355 cumulative). The case bands are near-symmetric in log space; no skew is imposed beyond the mixtures' own.

**Reported death-to-case relationship.** On the organic path the implied cumulative CFR drifts from 50.0 % to 50.4 % at +4
(weekly ratio 0.564 against the cumulative 50.0 %); with the revision mass the +4 cumulative medians give 7,701 / 15,087 =
**51.0 %**, i.e. the median path carries about a fifth of a 250-sized step's 1.6-point CFR effect. The ratio path is held
flat inside the observed range 0.53–0.63 of the last four weeks.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases**: 475 → 383 → 487 → 463 → 486 → 508 → 472 → 458 → 442 → 454 → 480 → 474 → 438; log steps −0.22, +0.24, −0.05,
  +0.05, +0.04, −0.07, −0.03, −0.04, +0.03, +0.06, −0.01, −0.08; thirteen-week OLS slope **+0.001/week** (twelve-week +0.002,
  eight-week −0.010, four-week −0.012, three-week −0.046); the published model's Rt at 12 Dec is 0.92–1.07 (30 % CrI; 90 %
  0.70–1.38), growth −0.006 to +0.005/day (30 %), R on 19 Dec ~0.97 (0.67–1.47); zone P(R > 1) Katwa 71 %, Musienene 52 %,
  Mutwanga 46 %, Beni 37 %, Oicha 37 %, Bunia 17 %; SE47's EpiEstim (to 30 Nov): Mandima 1.05 "en hausse", Katwa 1.35 →
  0.90, Rwampara 1.17 → 0.71, Bunia 0.80, Beni 0.88, every last-week zone Rt < 1; the medRxiv v3: a six-zone Ituri–Nord-Kivu
  core at Rt ~1 by mid-November; WHO DG: transmission "continues" in the four violent provinces and is "stopped" in the four
  calm ones; MoH: "soutenue" in Ituri and Nord-Kivu. The halving time on the three-week slope is ~15 weeks, on the
  thirteen-week slope the series is flat — neither is a trend. Positivity 6–20 % on ~400–630 samples/day, alerts
  ~4,300–5,900/day, validated suspects ~300–600/day. **Current regime: plateau** — volatile, 383–640 for twenty weeks and
  383–508 for thirteen; the last four steps are each within a noise sd and net to −1 % over four weeks. Nord-Kivu's engine
  is Beni + Katwa + Oicha + Mutwanga (+ Musienene, Mabalako, Kyondo, Kalunguta), Ituri's Bunia + Mandima + Rwampara + Nizi;
  Haut-Uélé and Tshopo are sporadic.
- **New deaths**: 222 → 192 → 224 → 233 → 221 → 285 → 239 → 228 → 239 → 239 → 250 → 302 → 251; log steps −0.15, +0.15,
  +0.04, −0.05, +0.25, −0.18, −0.05, +0.05, 0.00, +0.05, +0.19, −0.18; thirteen-week OLS slope +0.019/week (the week-49
  spike reverted in a week, as the week-43 spike did; the series settled at ~0.53–0.56 of cases with Nord-Kivu's share
  pulling the ratio up); the death series lags cases by roughly a week and is noisier (daily 23–52 over the fortnight).
  **Current regime: plateau** — with a reconciliation step in the *reported* series now at 6–20 % (§4.1 step 4b) that, if it
  lands, is read by the classifier as a reacceleration of reported deaths in that week and as an excursion thereafter.

`TP_CURRENT_REGIME = "plateau"` for both metrics.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 simulated paths of the *new* reported series (never the cumulative) and
assigns the path at each horizon to exactly one regime by the **net log change at the end of +k relative to now**,
`r_k = log(new_+k / level_now)` with `level_now` = 448.8 (cases) / 266.3 (deaths):

| regime | rule (plateau regime) | reading |
|---|---|---|
| `reacceleration` | `r_k > +TP_PLATEAU_BAND` (= +0.15, i.e. > 521 cases / > 309 deaths) | net upward: the week ends materially above today's level |
| `peak_decline` | `r_k < −0.15` (< 386 cases / < 229 deaths) | net downward: the plateau breaks into a decline |
| `plateau` | `|r_k| ≤ 0.15` **and** an intermediate week left ±`TP_EXCURSION_BAND` (= ±0.30, i.e. < 333 or > 606 cases; < 197 or > 359 deaths) | up-then-down / down-then-up: a substantial excursion that nets to zero |
| `continued_trend` | `|r_k| ≤ 0.15` with no such excursion | the plateau simply persists |

`any_substantial_change = reacceleration + plateau + peak_decline`; `continued_trend = 1 − any_substantial_change`.
Components are rounded to two decimals first and the aggregates are formed from the rounded components, so the identities
hold exactly in the CSV. `TP_PLATEAU_BAND = 0.15` is tied, as in every previous run, to the reported series' own one-step
noise (sd of the weekly log step 0.107); `TP_EXCURSION_BAND = 0.30` is two noise sds. At +1 there is no intermediate week, so
`plateau` is 0 by construction and every inside-band path is `continued_trend`. Probabilities are point-in-time (the
classification is re-done at each horizon), so they need not be monotone in k.

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.54 | 0.46 | 0.00 | 0.24 | 0.22 |
| cases | +2 | 0.35 | 0.65 | 0.04 | 0.31 | 0.30 |
| cases | +3 | 0.23 | 0.77 | 0.07 | 0.36 | 0.34 |
| cases | +4 | 0.16 | 0.84 | 0.09 | 0.38 | 0.37 |
| deaths | +1 | 0.46 | 0.54 | 0.00 | 0.34 | 0.20 |
| deaths | +2 | 0.29 | 0.71 | 0.08 | 0.36 | 0.27 |
| deaths | +3 | 0.18 | 0.82 | 0.12 | 0.39 | 0.31 |
| deaths | +4 | 0.10 | 0.90 | 0.14 | 0.41 | 0.35 |

**Reading.** At +1 the median case path (447) sits just under the level (448.8; r = −0.004), inside the ±15 % band
(386–521), which holds 0.54 of the paths (0.56 last week: `P_SHOCK` 0.25 pushes a few more paths out); the tails are
near-symmetric, **0.24 down against 0.22 up**: the attractor is 0, and the 0.02 surplus on the downward side is the right
skew of the mixtures in count space. From +2 the split stays within 0.02 of even at every horizon (0.31 / 0.30, 0.36 / 0.34,
0.38 / 0.37); by +4 the compounding random walk has carried 0.75 of the paths out of the band in one direction or the other,
`plateau` (excursion-and-return) reaches 0.09, and `continued_trend` falls to 0.16 — the arithmetic statement that a
thirteen-week-old plateau in a series with 11 % weekly noise is not expected to still look like one four weeks on. One more
week of this series is read as even between breaking down (Ituri easing for a fourth week, the model's Ituri R under 1,
positivity falling, the Beni disruption and the US pay suspension suppressing detection) and breaking up (Nord-Kivu's third
rise, Katwa / Musienene / Mutwanga growing, Mabalako's doubling, 114,000 displaced with contacts lost, the model's 565, the
ledgers entering), and from +2 as even.
**Deaths** at +1: 0.46 / 0.34 / 0.20 — the organic distribution alone (median 248 against a level of 266.3, r = −0.071) gives
0.49 `continued_trend`, 0.36 `peak_decline` and 0.15 `reacceleration` (printed by the script); the revision mixture moves
0.06 of the paths at +1 into `reacceleration` (a +250 step takes a 248 week to ~500, r = +0.63), net 0.46 / 0.34 / 0.20. The
tilt toward `peak_decline` is the classifier reading the reported death series against a level that still carries 30 % of
week 49's 302: the organic path's ratio (0.564) on 449 cases gives ~253, so a week that merely repeats week 50 (251) prints
r = −0.06 and a week at the lower edge of ordinary noise prints below −0.15. That is a correct description of the reported
series — the spike was an excursion the level has not fully shed — not a call that deaths are about to fall faster than
cases. At +2…+4 the paths on which the revision has landed and passed are classified `plateau` (an excursion beyond ±0.30
that nets back inside the band) — the death `plateau` component (0.08–0.14) exceeds the case one (0.04–0.09) for this reason
— while the paths on which it lands in that week join `reacceleration` (0.27 → 0.35 against the cases' 0.30 → 0.37);
`continued_trend` for deaths is 0.10 at +4. The regimes are defined on the reported series, so this is the correct reading
of a reporting artefact the series may be about to carry.

**Against last run**: `any_substantial_change` for cases moves 0.44/0.63/0.76/0.84 → **0.46/0.65/0.77/0.84** (the +1 value up
0.02 for the higher `P_SHOCK`; the tails balanced at every horizon); for deaths 0.50/0.68/0.81/0.87 → **0.54/0.71/0.82/0.90**,
the +1 tails now 0.34 / 0.20 (the level carrying the spike; the revision share up 0.03 → 0.06).

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every Numbers path, a weekly importation hazard per neighbour and integrates it:

- **Base rate** `base = (SPILL_PRIOR_EVENTS + SPILL_OBS_EVENTS) / (SPILL_PRIOR_CASES + SPILL_OBS_CASES)` = (2 + 1.9) /
  (3,470 + 10,980) = **2.70 × 10⁻⁴ export events per DRC confirmed case** (was 2.88 × 10⁻⁴) — a Gamma-Poisson posterior
  mean. Prior: the Kivu 2018–20 outbreak produced two export events to Uganda in 3,470 cases. Likelihood: this outbreak has
  produced **1.9 weighted events** (unchanged: the Kenyan index 1.0, the Nigerian case 0.5, the Mutwanga patient who died in
  Uganda 0.4) over the ~10,980 confirmed cases since Uganda's last import (16 Jul; cumulative ~2,300 then → 13,278 now). No
  new export event occurred 30 Nov – 15 Dec: US CDC (15 Dec), ECDC (10 Dec), UKHSA (wk49), Africa CDC (12–13 Dec) and IOM
  SitRep 30 list the same countries; Nigeria was declared Ebola-free on 7 Dec and Kenya's countdown ends 23 Dec with no
  patient or contact in isolation; South Sudan's three Yei alerts tested negative and it has 0 pending alerts; Australia
  ruled out BDBV in a returning traveller; no neighbour published a suspect. Uganda's own May–July episode (15 imported + 5
  locally acquired confirmed cases, outbreak over 27 Aug) is *not* counted in the likelihood because it was concurrent with
  the DRC declaration; it is what defines Uganda's destination share and onward-transmission probability.
- **Current weekly hazard** `H_i,now = base × level_cases × SPILL_DEST_SHARE_i × SPILL_PROXIMITY_i`, so Uganda's is
  2.70e-4 × 448.8 × 0.55 × 1.3 = **0.087/week** (a 29 % four-week cumulative probability on a flat DRC path; last run
  0.097/week). On each path the hazard scales with the simulated national weekly cases (`new_c / level_cases`); the
  provincial mix is held at its current value (the descriptive border shares from `BORDER_PROVINCES` are Uganda 0.70,
  Rwanda 0.21, South Sudan 0.06, Tanzania 0.04, Burundi 0.03, Zambia 0.03, Angola 0.02, CAR 0.004, RoC 0.000 — Rwanda's and
  Uganda's rose with Nord-Kivu's share).
- **Border-belt proximity multiplier** (`SPILL_PROXIMITY`; 1.0 unless named). The hazard is proportional to *national*
  weekly cases, so a change in *where* the cases are relative to a border is invisible to it; this factor carries what changed
  inside the national count. The script computes the border belt's share of national incidence from `BORDER_BELT_WEEKLY`:
  Uganda's belt (Mutwanga, Aru, Mahagi, Ariwara, Tchomia) was **7.8 % of national incidence in week 49 (Mutwanga 36, its
  highest week) and 4.6 % in week 50 (Mutwanga 20)**; South Sudan's (Aru, Dungu, Watsa) fell 1.7 % → **0.9 %** (Watsa 8 → 4);
  CAR's (Wapinda, Dakwa, Yakoma, Bosobolo) printed its first case since 10 Nov (0 → 0.2 %). The multipliers are **Uganda 1.3
  (unchanged), South Sudan 1.1 (was 1.2), CAR 1.2 (unchanged)**. Uganda's two-week mean (6.2 %) sits where 1.3 was set last
  run (5.4 %); what keeps it above 1: Kasindi commune at 96 confirmed with 17 of 22 Mutwanga health areas affected, Beni at
  128–133 a week, Oicha and Katwa growing, IOM's "screening data from Uganda remain outstanding"; against it the closed land
  border (no December reopening found) and the 21-day quarantine rules. South Sudan falls for Watsa's ease, the Yei
  negatives and the elapsed escapee window; Kaya's record 12,756 crossings on 5 Dec with IOM screening "on hold" keep it
  above 1. CAR stays at 1.2 for the silent Wapinda entry, MSF's announced withdrawal from Yakoma / Wapinda (support to 31
  Dec), and OCHA's ~4,000 Congolese who crossed into Kémo on 11 Nov.
- **Destination shares** (`SPILL_DEST_SHARE`, sum to 1 over the nine neighbours plus "other"):

| destination | share | rests on |
|---|---|---|
| Uganda | 0.55 (unchanged) | the only neighbour with realised precedent (2019 ×2; 2026 ×15 imports) and the staging country of both October exports; Mutwanga 36 / 20, Kasindi 96 confirmed, Beni 133 / 128, Oicha 30 / 21, Katwa 35; Uganda's PoE line blind in IOM's table; shaded by the closed land border, the quarantine rules and the fact that both October exports were *confirmed* outside the neighbour set |
| other | 0.11 (was 0.10) | Kenya-type and Nigeria-type air exports and medevacs; both chains closed (Nigeria over 7 Dec, Kenya 23 Dec); the Australian negative shows the channel is watched |
| South Sudan | 0.08 (was 0.09) | Watsa 8 → 4, Haut-Uélé 15 → 11 (Wamba 5), Aru / Ariwara 0; the Yei alerts negative with 0 pending; the four escapees' window elapsed; against it Kaya's record crossings with screening on hold, eight non-functional isolation units, readiness 72.5 % |
| Central African Republic | 0.08 (unchanged) | Wapinda +1 (silent, 13 Dec; the Radi-one positive re-sampled negative), MSF leaving Nord-Ubangi, ~4,000 from Bodouna into Kémo flagged by OCHA; Haut-Mbomou abductions hampering surveillance |
| Rwanda | 0.07 (unchanged) | Kibirizi / Kanyabayonga still at one case; Goma, Kayna, Alimbongo silent; Rwanda's 30-day entry bar unchanged, mini-PHEOCs at Kagitumba and Gatuna |
| Republic of the Congo | 0.04 (unchanged) | Ubangi river corridor from Nord-Ubangi (one silent case) and Sud-Ubangi (71 days clean); health-worker vaccination since 16 Nov |
| Burundi | 0.03 (unchanged) | ~10,000 through Gatumba and ~3,000 via Ndava since 30 Nov with screening "disrupted … due to overcrowding" — a dense corridor without a source (Sud-Kivu 0 confirmed since 29 May; Uvira 0); the Bujumbura body's result still unpublished |
| Tanzania | 0.02 | Priority 2; Tanga VHF centre and Horohoro screening unit; nothing else |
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
  - **Retired**: the Kasindi escapees of 30 Oct (seven weeks; no report of recapture, crossing or an onward chain in Radio
    Moto's 1 Dec Mutwanga update, INSP N-0199…N-0213, Ugandan press or IOM) and the four Haut-Uélé escapees of 22 Nov (the
    incubation window to ~13 Dec elapsed; INSP's Haut-Uélé lines print "0 évadés signalés"; WHO South Sudan reports 0 pending
    alerts). Last run they carried 0.0025 + 0.0025 (Uganda) and 0.003 (South Sudan).
  - **Added**: Bas-Uélé's "cas positif évadé de Viadana dont le statut reste à clarifier" (INSP N-0208, 8 Dec; no follow-up
    in N-0209…N-0213). Viadana (Buta territory) is ~250 km from the Mbomou (CAR) border and farther from South Sudan: a
    small CAR-side exposure, import 0.002 with timing (0.50, 0.85, 1.00, 1.00), no local slot.

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.084 / 0.162 / 0.235 / 0.303 | 0.010 / 0.039 / 0.066 / 0.091 |
| Central African Republic | 0.013 / 0.025 / 0.038 / 0.050 | 0.002 / 0.007 / 0.013 / 0.018 |
| South Sudan | 0.011 / 0.022 / 0.033 / 0.044 | 0.002 / 0.007 / 0.012 / 0.017 |
| Rwanda | 0.009 / 0.017 / 0.026 / 0.035 | 0.001 / 0.003 / 0.005 / 0.007 |
| Republic of the Congo | 0.005 / 0.010 / 0.015 / 0.020 | 0.001 / 0.003 / 0.005 / 0.007 |
| Burundi | 0.004 / 0.007 / 0.011 / 0.015 | 0.001 / 0.002 / 0.004 / 0.005 |
| Tanzania | 0.002 / 0.005 / 0.008 / 0.010 | 0.000 / 0.001 / 0.002 / 0.003 |
| Zambia | 0.001 / 0.002 / 0.004 / 0.005 | 0.000 / 0.001 / 0.001 / 0.001 |
| Angola | 0.001 / 0.002 / 0.004 / 0.005 | 0.000 / 0.001 / 0.001 / 0.001 |
| **ANY_NEIGHBOUR** | **0.125 / 0.236 / 0.333 / 0.419** | **0.016 / 0.061 / 0.104 / 0.143** |

**How the DRC trajectory enters each neighbour's number.** Every hazard is proportional to the simulated national weekly
cases on that path, so the flat central path leaves the four-week cumulative hazard at its current-level value, and the
`reacceleration` tail (0.22–0.37 of paths) is where most of the importation mass sits; the `peak_decline` tail lowers it.
Uganda is driven by Nord-Kivu + Ituri (Beni 128, Oicha 21, Katwa 35, Mutwanga 20 at the crossing — 4.6 % of national
incidence this week after 7.8 %; Aru, Mahagi, Ariwara, Tchomia 0), Rwanda by southern Nord-Kivu (Kibirizi 1 and silent,
Lubero 3, Kayna and Alimbongo silent) and Sud-Kivu (silent), South Sudan by Haut-Uélé (Watsa 4, Wamba 5, Pawa 1, Isiro 1)
and northern Ituri (Aru, Ariwara 0), CAR and RoC by Nord-Ubangi's silent +1, Bas-Uélé's evaded positive and Sud-Ubangi
(silent). Uganda's numbers decompose as: base hazard 0.087/week (0.08 at +1 → 0.30 at +4 on the central path) with no
realised exposure this run.

**What moved versus last run.** Uganda's `imported_case` eases (0.097 → **0.084** at +1; 0.338 → **0.303** at +4): the lower
level (448.8 vs 472.2), the lower base rate (more cases, no new event) and the retired escapee exposure, with the multiplier
unchanged. `ANY_NEIGHBOUR` imported_case at +4 is 0.419 (last run 0.466); South Sudan 0.063 → **0.044** (share 0.09 → 0.08,
multiplier 1.2 → 1.1, the escapee exposure retired); CAR 0.054 → 0.050 (the Viadana exposure offsets most of the lower
level); Rwanda 0.040 → 0.035; every other neighbour is within ±0.003 of last run. **Drivers not assessed**: whether the
Kasindi or Haut-Uélé escapees were ever found (no report by the cutoff); the Viadana case's status; the Bujumbura body's
result; where the Uvira displaced inside Burundi went after Gatumba's screening was overwhelmed; whether Kibirizi's case has
links across the Bunagana / Rutshuru axis; Uganda-side alert or contact counts (none published; IOM's table has no Ugandan
screening data); IOM flow monitoring for 7–13 Dec (SitRep 31 not out); any CAR, Rwandan, Congolese, Zambian or Angolan
December surveillance count; whether the Morobo screening centre reopened; whether Uganda reopened the land border.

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
| epiforecasts confirmed / modelled infections | 0.56 (was 0.55) | 0.50 | 15 Dec build (data cut 12 Dec): `p_drc_national` 30 % 0.510–0.617, 60 % 0.456–0.687, 90 % 0.372–0.808; cumulative infections 30 % 25,429–30,796 against 13,210 confirmed ("1.5–3.1 times" at 90 %) |
| epiforecasts onset-triangle ascertainment | 0.40 (unchanged) | 0.50 | "median modelled ascertainment" 30 % 0.359–0.434, 60 % 0.319–0.481, 90 % 0.263–0.548 (15 Dec build) |
| MoH "confirmed = one third of all cases" | 0.35 | 0.60 | AP, 13 Oct; no newer official ratio; ECDC (3 and 10 Dec): "likely … larger than currently reported"; US CDC (14 Dec): "the true magnitude … may be much greater than reported surveillance data suggest"; WHO DG (9 Dec): "many infections are being detected too late or not at all" |
| chain visibility | 0.30 (was 0.32) | 0.60 | Africa CDC (3 Dec): only 11 % of confirmed cases (1,388 of 12,426) were known contacts; follow-up 75.0–83.8 % over the fortnight, 79.0 % at the anchor, Nord-Kivu 66.4–80.5 % (74.9 %) with 4,618 of 5,922 not seen on 7 Dec, Haut-Uélé down to 63.9 %; INSP's own investigation rate 20 %; Nizi > 1,000 contacts lost with 80 % displaced, Mabalako ~1,000 untraced, five confirmed patients and > 1,000 contacts among the Cantine displaced; Katwa 11 of 26 imported undetected; WHO AFRO: "one confirmed case in three is still identified only after death, a share that has not improved since October" |
| alert cascade | 0.42 (was 0.43) | 0.50 | INSP SE41: 61.2 % of validated alerts tested × ~0.75 share of true cases that raise an alert; weeks 49–50: seven Ituri zones cut off with Nizi's samples not reaching the lab, Bafwasende silent ("we don't believe there to be none"), Haut-Uélé 3 of 13 labs, Tshopo 2 of 14 death alerts swabbed, two ADF-attack bodies un-sampled, 1–2 bodies a day un-swabbed in Nord-Kivu, the Viadana escape, PoC Lolwa / Bavamazuwa silent, IOM: "most deceased-person alerts … are not followed by swabbing", the Beni BCZ paralysed twice with its EDS teams on strike; counter-signals: samples ~400–630/day, alerts 4,300–5,900/day with 78–86 % of validated suspects investigated, positivity falling to 6–7 % (testing reaching further down the alert list), free care in 14 Ituri zones, the Mabalako RRT |
| CFR coherence | 0.60 (unchanged) | 0.50 | observed confirmed CFR 50.0 % (20 % in early June → 46 % mid-August → 50 %), delay-corrected 48.3 % (45.4–51.2 %), structural 51.2 % (40.2–62.7 %), vs the HCW cohort 28 % (Uganda-run units 15–18 %), the therapeutic-trial cohort 24 % and historical BDBV 30–50 %; given death reporting ~0.72, a true CFR of 35–45 % implies rr_c ≈ 0.6–0.7 |

**Deaths** (`UR_SIGNALS_DEATHS`):

| signal | implied rr | logit sd | rests on |
|---|---|---|---|
| epiforecasts `death_ascertainment` | 0.89 (unchanged) | 0.45 | 30 % 0.878–0.914, 60 % 0.85–0.93, 90 % 0.79–0.951 (15 Dec build, fitted on the un-harmonised series) |
| community-death capture | 0.57 (was 0.59) | 0.50 | 194 of week 49's 302 stated deaths (64 %) and 150 of week 50's 250 (60 %) swab-positive community deaths; Tedros: "six in ten deaths have occurred outside of treatment centres"; Mandima's MCZ: > 300 of 511 deaths in the community, "seuls quelques décès … dans nos structures", 511 vs INSP's 394; the Nord-Kivu ledger +197; Nord-Kivu 99 pending burials, 78 SDB deferred on 13 Dec, 1–2 bodies a day un-swabbed; Tshopo 2 of 14 (0 of 12 on 4 Dec); IOM on un-swabbed death alerts; the Beni EDS strike in the zone with ~45 % of national community deaths; counter: the funeral ban, Red Cross SDB vehicles, Nord-Kivu EDS 83–85 a day; an unswabbed or un-alerted community death is never counted (DRC reports zero probable deaths) |
| excess-grave satellite analysis | 0.55 (unchanged) | 0.60 | Reuters (23 Nov, re-circulated 1 and 10–11 Dec): Bunia 1,077 excess deaths vs 707 official by early November (> 50 % above), ~7× in June, ~2× in September; Mongbwalu +25 % by August; WHO: "evidence that a proportion of cases and deaths were never detected". Excess all-cause deaths include indirect and non-Ebola deaths and Bunia is the worst-hit town, so the implied confirmed-death capture (~0.5–0.7 in Bunia) is read as 0.55 nationally with a wide sd; no new analysis |
| CFR coherence | 0.68 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ≈ 0.44 and true CFR 35–45 % |

Signals that could **not** be assessed: any serosurvey; health-service utilisation after June; the share of suspected cases
never tested after the SE41 window; deaths still pending among recent cases (handled by the lag mix in Numbers, not here;
the preprints.org item's "confirmation-to-outcome lag ~41 days" could not be read beyond a snippet); the composition of the
Nord-Kivu provincial surplus (+125 / +197), of Mandima's +117 and Katwa's +88 (probable deaths counted locally, confirmed
deaths awaiting national entry, or double counts) and of the 493 unallocated Ituri CTE deaths; how much of Bunia's excess
mortality is indirect; the fate of the dispersed Nizi, Cantine and Djugu contacts; what Bafwasende has not reported since
late October; the Viadana case.

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.294 | 0.382 | **0.448** | 0.518 | 0.614 |
| cases | underreporting_rate | 0.386 | 0.482 | **0.552** | 0.618 | 0.706 |
| cases | underreporting_factor | 1.63 | 1.93 | **2.23** | 2.61 | 3.40 |
| deaths | reporting_rate | 0.565 | 0.663 | **0.726** | 0.781 | 0.844 |
| deaths | underreporting_rate | 0.156 | 0.219 | **0.274** | 0.337 | 0.435 |
| deaths | underreporting_factor | 1.18 | 1.28 | **1.38** | 1.51 | 1.77 |

Posterior logit mean/sd: cases −0.204 / 0.411; deaths +0.973 / 0.438 (computed from the signal tables above by
`reporting_rate_draws`).

**Reading and reconciliation.** The case rate moves 0.452 → **0.448**: the model's `p_drc_national` is read one notch higher
(0.56), while the chain-visibility and alert-cascade signals pull down one notch each for the 11 % known-contact share, the
cut-off Djugu zones, the lost Nizi / Mabalako contacts and the un-swabbed deaths — the second move slightly outweighs the
first. Death reporting moves 0.730 → **0.726**: the community-death signal eases to 0.57 for "six in ten deaths outside
treatment centres", Mandima's > 300 community deaths and the Beni EDS strike, against the model's 0.89 and the funeral ban.
Implied true burden at the anchor: 13,278 / 0.448 ≈ **29,600 infections** (inside the model's 30 % CrI 25,429–30,796 at the
12 Dec cut) and 6,635 / 0.726 ≈ **9,140 deaths**, an **implied true CFR of 30.8 %** — at the low end of the historical BDBV
range (30 % in 2007, 50 % in 2012) and consistent with the health-worker cohort's 28 % and the trial cohort's 24 %. If the
announced harmonisation is real, further confirmed deaths exist and are pending; they belong to late reporting (§8, §9.3),
and on their arrival the *reported* death count rises without the true count changing — i.e. the death reporting rate as
nowcast here (ever reported ÷ true) already counts them as eventually reported; the Bunia graves that no one swabbed and
Mandima's unswabbed community deaths are the part that never arrives.

---

## 8. Late reporting (recent-week backfill, cohort = week 50 by onset / by date of death)

### 8.1 Method

`simulate_late` draws, for each of 40,000 scenarios, a delay distribution and simulates a cohort of 400 *eventually
reported* events whose occurrence dates are uniform over the seven days of the week; it then computes the share reported
by the week's end and by 7, 14, 21, 28 days after it. `unreported_this_week` = 1 − share reported by day 0;
`late_report_fraction_+k` = share arriving during week +k; `still_unreported_+k` = share not yet reported at the end of week
+k. On every scenario `unreported_this_week = Σ late_+k + still_+4` and `still_+k = unreported_this_week − Σ_{j≤k} late_+j`
hold exactly; the CSV quantiles are taken across scenarios, so the identities hold only approximately for the medians (the
script prints the gap: +0.008 for cases, +0.012 for deaths). Never-reported cases are excluded by construction — they belong
to §7.

Delay for **cases** (onset → confirmed report), all named parameters:

- Fast component: Gamma with mean `LR_CASE_DELAY_MEAN = 7.0` days (unchanged; scenario-varied by `exp(N(0, 0.15))`) and shape
  `LR_CASE_DELAY_SHAPE = 2.2`. Rests on the published model's estimate of the **share of eventual reports within 7 days of
  onset, 30 % 0.542–0.559, 90 % 0.517–0.584 (build 15 Dec, data cut 12 Dec; unchanged for the sixth week; its fitted
  onset-to-report gamma has shape 0.89–1.06 and scale 2.5–3.1 d)**, WHO AFRO ESR 29's DHIS2 extract (onset-to-report median 5
  days, 90th percentile 14 days; weeks 46–48 "still incomplete") and SE47's EpiEstim table, whose 7-day delay correction
  multiplies the latest week's line-list zone counts by ~4–14 (Beni 4 line-list-dated vs 133 notified); the mixture below
  reproduces a 7-day share of ~0.53.
- Backlog component: with scenario probability **`LR_CASE_BACKLOG_P = 0.15`** (was 0.14; varied ×`exp(N(0, 0.5))`) the delay is
  instead Gamma(2, mean `LR_CASE_BACKLOG_MEAN = 21` days): retrospective investigation of community clusters and data
  harmonisation — seven Ituri zones were cut off for ~two weeks with Nizi's samples not reaching the lab (confirmations
  deferred, not lost), the Mabalako RRT will investigate retrospectively, Haut-Uélé's 3 of 13 labs persist, the Masereka
  data gap (Oicha / Kyondo / Masereka missing, completeness 79 %), PoC Lolwa / Bavamazuwa not reporting, the Viadana case "à
  clarifier"; against it Ituri's labs are back and positivity is falling (faster turnaround). Late confirmations enter the
  INSP series as *new* cases on the entry date, so they never revise the truncated week — the right-truncation is invisible
  on the report-date basis and must be read on the onset basis, which is what this block does.

Delay for **deaths** (death → confirmed-death report): fast Gamma mean `LR_DEATH_DELAY_MEAN = 3.3` (×`exp(N(0, 0.20))`),
shape 1.6; backlog p = **0.16** (was 0.14), mean 21 days. In-care deaths of confirmed cases (36–40 % of deaths over the
fortnight) are reported the next day; community deaths are confirmed by post-mortem swab in 1–4 days, with the EDS tables'
visible queue longer than last run's (Nord-Kivu 99 pending burials on 7 Dec, 78 SDB deferred to the next day on 13 Dec,
body-bag refusals, Tshopo's 2 of 14 swabs, Beni's EDS strike). The backlog share rises because the Ituri / Tshopo
harmonisation now announced in every SitRep is exactly this channel for earlier cohorts (CTE deaths of confirmed patients
sitting "en cours de ventilation", provincial ledgers +197 / +117 above the national table); those are deaths of earlier
cohorts, but the channel that produced them is open to the week-50 cohort too. The Reuters grave analysis says part of the
gap is never recovered — that part is §7's, not this block's. Deaths remain **faster** than cases (7-day share ~0.85): a death
is an event with a swab, an onset is a date recalled at investigation.

Signals not assessed: INSP's onset-basis curve carries no cumulative *n*, so the level of the onset triangle cannot be
measured from the primary source; the 14/21/28-day shares are not published by the model (only the 7-day share), so the
tail shape is this run's; how long the Beni stoppage, the US pay suspension and the Djugu cut-off last inside the window (a
settlement in +1 shifts confirmations back into +1); whether the Mabalako RRT's retrospective confirmations are week-50
onsets; whether the harmonisation meeting changes the CTE reporting line.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.688 | 0.742 | **0.775** | 0.807 | 0.850 |
| cases | late_report_fraction | +1 | 0.397 | 0.445 | **0.473** | 0.497 | 0.530 |
| cases | late_report_fraction | +2 | 0.117 | 0.155 | **0.180** | 0.208 | 0.245 |
| cases | late_report_fraction | +3 | 0.027 | 0.043 | **0.057** | 0.075 | 0.103 |
| cases | late_report_fraction | +4 | 0.008 | 0.017 | **0.025** | 0.035 | 0.052 |
| cases | still_unreported_fraction | +1 | 0.188 | 0.250 | **0.300** | 0.353 | 0.438 |
| cases | still_unreported_fraction | +2 | 0.057 | 0.088 | **0.115** | 0.150 | 0.215 |
| cases | still_unreported_fraction | +3 | 0.022 | 0.040 | **0.057** | 0.078 | 0.123 |
| cases | still_unreported_fraction | +4 | 0.010 | 0.020 | **0.032** | 0.045 | 0.073 |
| deaths | unreported_this_week | 0 | 0.410 | 0.480 | **0.532** | 0.585 | 0.662 |
| deaths | late_report_fraction | +1 | 0.292 | 0.340 | **0.373** | 0.405 | 0.448 |
| deaths | late_report_fraction | +2 | 0.028 | 0.047 | **0.065** | 0.085 | 0.120 |
| deaths | late_report_fraction | +3 | 0.010 | 0.020 | **0.030** | 0.045 | 0.070 |
| deaths | late_report_fraction | +4 | 0.005 | 0.013 | **0.020** | 0.030 | 0.050 |
| deaths | still_unreported_fraction | +1 | 0.073 | 0.110 | **0.150** | 0.198 | 0.297 |
| deaths | still_unreported_fraction | +2 | 0.032 | 0.057 | **0.083** | 0.118 | 0.188 |
| deaths | still_unreported_fraction | +3 | 0.020 | 0.035 | **0.052** | 0.075 | 0.123 |
| deaths | still_unreported_fraction | +4 | 0.010 | 0.022 | **0.032** | 0.047 | 0.078 |

**Reading.** Just over three-quarters of the week-50 onset cohort's eventual confirmed reports had not been made by Sunday
13 Dec — because with a mean onset-to-confirmation delay of ~7 days an onset on the Thursday of the week has roughly a
one-in-four chance of being confirmed by Sunday and an onset on the Sunday almost none. Just under half the cohort arrives
during the +1 week, another 18 % in +2; 3.2 % arrives after four weeks (the backlog component, up from 3.0 %). Deaths are far
less truncated (53 % unreported at week end, 15 % after one more week; the death backlog share lifts the +2…+4 tail by
~0.005–0.01 against last run). The values are within ±0.015 of last run's at every quantile (the fast-component parameters
are unchanged; the backlog shares rose a point or two). The right-truncation magnitude is large in fraction terms but
modest in *count* terms for the report-date series the Numbers block forecasts, because the report-date series is by
construction complete (see §9.4).

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points
Same 40,000 paths. The regime probabilities in §5 are the shares of paths whose *new* reported cases (deaths) at the end of
+k fall in each regime zone; the median is never classified alone. Check: at +1 the median case path (447) has
r = log(447 / 448.8) = −0.004, inside the ±0.15 band, and `continued_trend` (0.54) is indeed the largest component; the
near-even 0.24 / 0.22 tail split is the zero attractor with a full simulated week and the count-space skew; at +4 the median
(447) has r = −0.004, still inside the band, but `continued_trend` is only 0.16 because the band holds the median and little
else once the random walk has compounded — the two tails (0.38 / 0.37) are the distribution's spread, not a directional call.
For deaths the mixture median at +1 (252) has r = −0.055, inside the band, while the organic median (248) has r = −0.071;
the `peak_decline` component (0.34) is the organic lower tail (0.36) less the paths the revision lifts, the
`reacceleration` component (0.20) the organic upper tail (0.15) plus the 0.06 revision mass, and the `plateau` component at
+2…+4 (0.08–0.14) is the revision's excursion netting back — all are what the Numbers distribution says about the reported
series, which is what the regimes are defined on. The asymmetry in the death tails at +1 is the level's 30 % weight on
week 49's spike; the organic path (ratio 0.564 on ~449 cases ≈ 253) sits 5 % under that level.

### 9.2 Numbers ↔ Underreporting
The Numbers block forecasts *reported* counts under **stable ascertainment** over the four weeks for cases: no trend is
imposed on the reporting rate and none is in the data (sample volume ~400–630/day with positivity falling and no trend in
the weekly aggregate, alert volume ~4,300–5,900/day, contact follow-up 75–84 % over the fortnight; the detection-raising and
detection-suppressing events of §2.5 are of the size of the shock mixture, now 0.25, not of a trend, and the two that could
become trends — the Beni / US payment crisis and the Mabalako RRT with deeper testing — point in opposite directions). For
deaths, ascertainment is stable on the organic path, and the one *change in reporting over the window* that is known — the
announced reconciliation — is carried explicitly by the revision mixture rather than by a trend. The organic death-to-case
ratio in Numbers (0.564) is the *reported* ratio, consistent with the ascertainment pair: true CFR × rr_d / rr_c = 0.308 ×
0.726 / 0.448 = 0.499 — the reported cumulative ratio (50.0 %) is reproduced from the underreporting pair (the two blocks
were built to agree on this identity); the weekly path ratio sits six points above it because the four-week window holds
the week-49 spike and Nord-Kivu's 57 % CFR weighs 60 % of the mix. If a reconciliation lands, the reported cumulative CFR
steps to ~51–52 % with no change in the true CFR: it is a change in death *capture* (late allocation of confirmed in-care
deaths or of swabbed community deaths held in a provincial ledger), exactly the community-death / CTE channel in §7 and §8,
not in lethality.

### 9.3 Late reporting ↔ Underreporting
The two partition the cohort's missing reports: §7 covers reports that never arrive (55.2 % of true cases, 27.4 % of true
deaths at the median), §8 the delay among the 44.8 % / 72.6 % that do. Implied share of the week-50 cohort's **true** cases
reported by +k, `reporting_rate × (1 − still_unreported_+k)` at the medians (printed by the script): **0.31 / 0.40 / 0.42 /
0.43** (cases); **0.62 / 0.67 / 0.69 / 0.70** (deaths). Plausible: by a month after the week the reported count of that week's
onsets is essentially its permanent value, a little under half of the true onsets; the deaths of that week are ~seven in ten
counted within a month. The 493 "en cours de ventilation" deaths, the announced Ituri / Tshopo reconciliation, and whichever
part of the Nord-Kivu (+197), Mandima (+117) and Katwa / Butembo surpluses is confirmed deaths awaiting national entry are
the same partition applied to earlier cohorts: confirmed deaths that exist in CTE or provincial registers, i.e. inside the
"ever reported" 73 %, whose national entry is delayed — late reporting, not underreporting; Bunia's unswabbed graves and
Mandima's > 300 unswabbed community deaths are the complement.

### 9.4 Late reporting ↔ Numbers
The Numbers block is on the report-date basis, on which INSP's cumulative is complete every day (silent subtractions of
12 and 21 Oct, a silent +3 on 28 Oct, a +314 that lived for one report, a never-published 2 Nov, a +2 / −2 Lubunga pair and
this fortnight's silent Wapinda +1 are all inside the shock and revision mixtures). Backfill of week-50 onsets shows up in
Numbers as *new* reports in the +1 and +2 weeks: at the medians, 0.473 × (eventual week-50 onset reports) arrives in +1,
i.e. roughly half of the 447 forecast for +1 is late confirmation of week-50 onsets — which is why the +1 week's reported
count is largely determined by onsets that have already happened, and why the absence of an observed Monday costs real
information. The 438 of week 50 is read in this light: it came after a 474 week with a 302-death spike, on a fortnight in
which the Beni BCZ was paralysed twice, seven Djugu zones were cut off and Nizi's samples did not reach the lab — part of
the −7.6 % is deferred confirmation (the backlog share rose to 0.15), part is Ituri's genuine ease (Mangala 7, Mongbwalu 8,
Bunia 28 with the model's Ituri R under 1), and the Sunday's 67 says the week did not end on a dip; the level blend (0.7 /
0.3), the zero attractor and the symmetric shock carry that. The backlog assumption (15–16 % of cases and deaths confirmed
> 2 weeks after the event) is the same one that motivates the reporting-shock mixture in Numbers (`P_SHOCK = 0.25`), and the
death-backlog channel is the same one that produced the +314, the Lubunga pair and the announced reconciliation. The Beni
disruption inside +1 is carried in both blocks the same way: as deferred, not lost, confirmations (backlog p) and as a
symmetric shock on the +1 count (P_SHOCK).

### 9.5 Spillover ↔ the rest
Same anchor (13 Dec), same paths, same hotspot read: Nord-Kivu 60 % / Ituri 37 % / Haut-Uélé 3 % of the last two weeks'
incidence, all inside the plateau with the engine rotated to Beni–Katwa–Bunia–Mandima–Rwampara–Oicha–Nizi and the border
belt at 52 % of the week; Mutwanga / Kasindi at the crossing (4.6 % of national incidence after 7.8 %, Kasindi at 96
cumulative, the escapees retired) is what the unchanged proximity multiplier carries into Uganda's hazard; Watsa's ease,
the Yei negatives and the elapsed escapee window lower South Sudan; Nord-Ubangi's silent +1, MSF's exit and the Viadana
escape hold CAR; Kibirizi's single case holds Rwanda's share; Kayna, Alimbongo and Goma silent; the Uvira exodus into
Burundi is a corridor without a source. The flat central path leaves every neighbour's four-week hazard at its
current-level value; the `reacceleration` tail of §5 is where the importation mass concentrates. Uganda's
local_transmission (0.09 at +4) sits below its imported_case (0.30) by the factor ONWARD_P × lag structure, and ANY local
(0.14) < ANY imported (0.42). The death-revision mixture does not enter Spillover (hazards scale with cases).

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** 16 rows; header exact; all 19 quantile columns non-decreasing within every row; non-negative integers;
  cumulative ≥ anchor at every quantile and non-decreasing across horizons; `+1` cumulative = anchor + `+1` new at every
  quantile (13,278 + 316 = 13,594 … 13,278 + 625 = 13,903; 6,635 + 174 = 6,809 … 6,635 + 432 = 7,067).
- **Turning points** 40 rows; `continued_trend + any_substantial_change = 1` and
  `any_substantial_change = plateau + peak_decline + reacceleration` exactly at every metric × horizon; regimes derived from
  the Numbers paths; non-monotone across horizons where the paths say so.
- **Spillover** 80 rows; non-decreasing in k; `local ≤ imported` everywhere; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at every
  event × horizon on the rounded values (e.g. imported +4: max 0.303 ≤ 0.419 ≤ 0.487).
- **Underreporting** 6 rows; each quantity's quantiles ordered; `underreporting_rate` = 1 − flipped `reporting_rate` and
  `underreporting_factor` = 1 / flipped `reporting_rate` within rounding; `reporting_rate` ∈ (0, 1].
- **Late reporting** 18 rows; fractions ∈ [0, 1]; `still_unreported` non-increasing in k and ≤ `unreported_this_week` at
  every quantile; identities exact on every scenario, median gaps +0.008 / +0.012.
- Shared frame: `forecast_date` 2026-12-16, `anchor_date` 2026-12-13, `days_from_anchor` 7/14/21/28, horizon dates
  identical across the four horizon-bearing CSVs; `current_week_ending` 2026-12-13; `country` = `DRC`,
  `source_countries` = `DRC`. `python3 scripts/validate_forecasts.py` (the repository's validator for the runs to
  2026-09-22) still passes for those nine runs. Re-running the script reproduces the five committed CSVs byte for byte
  (md5 checked after the final comment edits).

---

## 11. Limitations

1. **The death series carries a reconciliation risk of uncertain size and status**, now at 6 → 20 % with a size range of
   ~130–480: if INSP applies the announced harmonisation in +1 at the 314 the realised new deaths (~560) sit above this
   run's hi90 (432); a Mandima-type +117 lands near the hi80; if nothing lands the death medians are ~4 high at +1 and the
   upper bounds too wide. The direction is assumed upward because every named gap is a provincial or zone surplus; a
   Tshopo-type subtraction is inside the shock mixture only.
2. **No day of the +1 week is observed**, and the +1 week is the one with the Beni "ville morte", the EDS teams' unpaid promise
   and the US pay suspension: a one-week Beni stoppage would remove ~15–25 % of the national count for that week, which is
   inside the lo50–lo90 range (316–390) but would be read by the classifier as `peak_decline`.
3. **The death ratio moved**: last run's +1 death call missed on a ratio jump to 0.634; this run centres on 0.564 with
   `DCR_SD_LOGIT` 0.15 — a repeat of week 49 (ratio 0.63 on 449 cases ≈ 283 deaths) sits at the hi40–hi50 edge of the organic
   band, a repeat of week 48's 0.52 (~233) at lo40.
4. **The zero attractor** rests on a rule (three steps to earn a lean) applied against two declines, Nord-Kivu's third rise,
   the model's 565 and a response that weakened inside the window; if Nord-Kivu's rise and the Mabalako / Djugu displacement
   compound, the central path is ~5 % low by +2 and ~10 % by +4; if Ituri's ease spreads to Beni or the Beni stoppage
   persists, it is high by the same amounts — both inside the 50 % band at +2 and at its edge by +4.
5. **The published model disagrees by 21 % at +1** (565 vs 447). This run discounts it on its own evaluation page (five
   consecutive over-predictions, bias +0.3); if its Nord-Kivu R (0.71–1.54) is right and Katwa / Musienene / Mutwanga grow
   as it says, week 51 prints in this run's hi50–hi90 range.
6. **Nord-Kivu is at 62 % of the fortnight with contacts at 75 %**, Beni's CFR at 65 %, Katwa's imports from Ituri, 114,000
   newly displaced and a quarter of patients under five: the province where a step change upward would not be an artefact.
7. **No serosurvey.** Every underreporting signal is surveillance-derived and shares blind spots; `UR_EXTRA_SD` is the
   acknowledgement, not a measurement. The grave-count signal is the only non-surveillance evidence and is used with a wide
   sd because excess mortality is not Ebola mortality.
8. **The onset triangle's level is not measurable** from INSP; the late-reporting shape beyond 7 days is this run's.
9. **Spillover rests on a base rate** from one prior outbreak and 1.9 weighted export events whose weights have not moved
   for lack of new evidence; the proximity multipliers are judgmental; Uganda has published no alert or contact counts and
   IOM has no Ugandan screening data, so its clean sheet is attested by its ministries, ECDC, US CDC and WHO rather than
   evidenced; the Viadana case, the Bujumbura body and the Uvira displaced inside Burundi are unknowns. Kenya and Nigeria
   are outside the neighbour set and both chains are closed.
10. **A two-week window with no run on 9 Dec**: the 12-02 forecast is scored at +2 as well as +1, but the series' +1 track
    record has one fewer entry than the calendar; the data block carries fourteen new days verified against three
    independent transcriptions, so the anchor itself is not at risk.
11. **Structural**: the late-reporting block and the underreporting block are linked only through the reconciliation in
    §9.3; the "recoverable" cohort is defined as eventually-reported, so `still_unreported_+4` is a pure delay tail (3.2 %).

---

## 12. Summary

Anchor Sunday 13 Dec 2026: **13,278 confirmed cases / 6,635 confirmed deaths** (INSP N-0213, uploaded 15 Dec, verified from
the PDF; 30 Nov – 12 Dec reproduced day by day by the epiforecasts observation file and 30 Nov – 13 Dec by the INRB-UMIE
repository, 2 Dec by WHO DON 632, 1 and 8 Dec by ECDC, 7 Dec by Africa CDC and UKHSA, 13 Dec by US CDC and Reuters). Weeks
49 and 50 printed 474 / 302 and 438 / 251, the twelfth and thirteenth weeks of a volatile plateau (383–508), in a complete
data fortnight (every SitRep published, every delta reconciling nationally, per province and per zone except a silent +1 /
+1 Nord-Ubangi entry on the anchor day, no new zone; no day of the +1 week observed because N-0214 was not out). Nord-Kivu
rose for a third week (271, 272; Beni 128, Katwa 35, Kyondo 12) to 62 % of the fortnight while Ituri eased to 153 and
Haut-Uélé to 11; week 49 was the deadliest since October (302, a 0.63 ratio) and week 50 reverted (251, 0.56); seven Ituri
zones were cut off with Nizi's samples not reaching the lab, WHO asked the Security Council for a six-month truce, the US
suspended hazard pay, the Beni BCZ was paralysed twice and its burial teams struck over seven months' arrears, Mabalako's
cases doubled after the Cantine attacks, the Nord-Kivu ledger ran +125 / +197 above the national table, and — new — every
SitRep since 6 Dec announces a data harmonisation with Ituri and Tshopo pending a validation meeting, so the death-revision
risk is raised to 6–20 %. The published model's Rt (0.92–1.07 on data to 12 Dec, Katwa and Musienene the zones most likely
growing) and its 565 forecast for the week to 19 Dec — a stream that has over-predicted at five consecutive cut-offs — leave
the central path flat with no lean (the attractor stays at 0 by the series' own three-step rule against two declines): +1
median 447 new cases (90 % 316–625), four-week cumulative median 15,087 (14,400–16,302); deaths 252 at +1 (organic 248 plus a
6 % chance of a reconciliation step; 90 % 174–432) and 7,701 cumulative at +4 (7,309–8,355). The turning-point block, read
off the same 40,000 paths, gives the case plateau 0.54 at +1 with an even 0.24 / 0.22 tail split, and by +4 a three-way split
(0.16 persists, 0.38 breaks down, 0.37 breaks up); for deaths 0.46 / 0.34 / 0.20 at +1, the downward tilt being the level's
memory of week 49's spike. Spillover retires the escapee exposures, lowers South Sudan after the Yei negatives, keeps Uganda's
multiplier on a belt share that averaged 6.2 % and CAR's for a silent Wapinda entry and MSF's exit, and adds a small CAR
exposure for an evaded positive in Bas-Uélé: ANY_NEIGHBOUR imported case 0.13 → 0.42 across the four weeks, Uganda 0.08 →
0.30, CAR 0.05 and South Sudan 0.04 at +4, every other neighbour ≤ 0.04; no neighbour reported a confirmed or suspected
case. Case reporting is nowcast at 0.45 and death reporting at 0.73 (implied true CFR 30.8 %), and 78 % of week 50's
eventually-reported cases (53 % of deaths) were still unreported at the anchor, almost all arriving within two weeks. The
five deliverables share one anchor, one path set and one ascertainment pair, and every identity between them is checked by
the script and holds.
