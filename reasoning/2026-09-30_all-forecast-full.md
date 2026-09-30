# BDBV 2026 DRC outbreak — full forecast, run 2026-09-30

**`forecast_date` 2026-09-30 (Wednesday, ISO week 40) · `anchor_date` 2026-09-27 (Sunday, end of epi week 39) ·
`current_week_ending` 2026-09-27 · horizons +1…+4 = 2026-10-04, 10-11, 10-18, 10-25 (`days_from_anchor` 7, 14, 21, 28) ·
`country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central African
Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Tenth weekly run of this series (previous runs and their methods documents are indexed in `forecasts/all/METHODS.md`).
All five CSVs are produced by **`reasoning/code/forecast_2026-09-30.py`** (numpy only, fixed seed 20260930,
40,000 Monte-Carlo paths); `python3 reasoning/code/forecast_2026-09-30.py --check` rebuilds them byte for byte and runs
the structural self-checks. Every number in the CSVs is traceable to a `DATA` row or a named parameter in the `P = dict(...)`
block of that script; this document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-09-30_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-09-30_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-09-30_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-09-30_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-09-30_full.csv` | 18 |

---

## 0. Headline

**The decline is now two weeks old and it is broad-based.** Weekly-new confirmed cases: 572 (wk37) → **475** (wk38) → **383**
(wk39), factors ×0.83 and ×0.81; confirmed deaths 284 → 222 → **192**. Unlike week 38, when the fall was entirely Nord-Kivu,
week 39's fall came from **both** big provinces — Ituri 288 → 235 (×0.82) and Nord-Kivu 144 → 116 (×0.81) — on *rising*
national sample volume (2,700 samples over 21–27 Sep vs ~2,500 the week before) and *falling* positivity (national 9–18 %
per day, Nord-Kivu 7–19 %). The published real-time model (epiforecasts, data cut 26 Sep) now puts **Rt at 0.79–0.93 (30 %
CrI), P(Rt > 1) ≈ 0.25**, and its own one-week-ahead forecast made on 19 Sep (median 660) was refuted by the realised 395.

**The anchor is fully observed for the first time in three runs**: INSP SitRep N-0136 (reporting date Sunday 27 Sep,
uploaded 29 Sep 11:58 UTC) gives **8,116 confirmed cases / 3,924 confirmed deaths**, CFR 48.3 %. No day is imputed. Every
daily delta 20–27 Sep equals that SitRep's own stated 24-hour count, nationally and in every province; no retrospective
additions. WHO AFRO SitRep 19 (20 Sep), WHO DON 618 (23 Sep), ECDC CDTR week 39 (23 Sep) and ECDC's live page (26 Sep) each
reproduce the INSP figure of the same date to the digit.

**The central path continues the decline but decelerates**: +1 median **354** new cases (×0.92 on week 39), then 333, 318,
306; deaths 171, 160, 152, 146. The 90 % band at +1 is 268–463 (×0.70–1.21), widening to 154–600 at +4. The turning-point
block reads this as a coin-flip between "the decline persists" (0.41 at +1) and "the decline stalls into a plateau" (0.42),
with reacceleration at 0.14 and a collapse far steeper than trend at 0.03. Spillover stays small (ANY_NEIGHBOUR imported
case 0.10 → 0.34 across +1…+4; Uganda 0.04 → 0.15). Case reporting is nowcast at **0.52** (90 % 0.35–0.68) and death
reporting at **0.80** (0.66–0.90), an implied true CFR of ~31 %. About **76 %** of week 39's eventually-reported cases were
still unreported at the anchor (deaths 44 %), almost all arriving within two weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (all retrieved 2026-09-30 00:05–01:00 UTC, i.e. at or before the information cutoff).

### 1.1 Primary: INSP daily situation reports (national MoH / Institut National de Santé Publique)

| SitRep | reporting date | uploaded (UTC) | URL |
|---|---|---|---|
| N-0129 | 2026-09-20 | 2026-09-22 22:18 | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_129_20_09_2026.pdf |
| N-0130 | 2026-09-21 | 2026-09-22 22:21 | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_130_21_09_2026.pdf |
| N-0131 | 2026-09-22 | 2026-09-24 11:08 (re-upload `-1` 25 Sep, identical) | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_131_22_09_2026.pdf |
| N-0132 | 2026-09-23 | 2026-09-25 06:34 | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_132_23_09_2026.pdf |
| N-0133 | 2026-09-24 | 2026-09-26 11:57 | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_133_24_09_2026.pdf |
| N-0134 | 2026-09-25 | 2026-09-27 21:13 | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_134_25_09_2026.pdf |
| N-0135 | 2026-09-26 | 2026-09-28 05:08 | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_135_26_09_2026.pdf |
| **N-0136** | **2026-09-27** | 2026-09-29 11:58 | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_136_27_09_2026.pdf |

N-0137 (28 Sep) and N-0138 (29 Sep) **do not exist** at the forecast date: the WordPress media API
(`https://insp.cd/wp-json/wp/v2/media?per_page=60&orderby=date&order=desc&media_type=application`, queried 30 Sep 00:05
and 00:17 UTC) lists N-0136 as the newest asset, the posts API agrees, and direct probes of the filename pattern (September
and October folders, `-1`/`-2`/`_VF` variants, post slugs) return 404 or INSP's soft-404 page. Publication lag this week was
1.4–2.7 days after the reporting date. No secondary source carries 28 or 29 Sep data. **The +1 window therefore has no
observed days** (`OBSERVED_IN_WINDOW = []`).

Earlier days in the `DATA` block (30 Aug – 19 Sep, N-0108…N-0128) are carried from the previous runs' primary-sourced tables
(`scripts/runs/run_2026_09_15.py`, `run_2026_09_22.py`) and are reproduced identically by the epiforecasts observations
file (below).

### 1.2 Cross-validation and modelling inputs

| source | published | data cut | URL |
|---|---|---|---|
| WHO AFRO Weekly External Situation Report 19 | 2026-09-22 (IRIS file modified 14:06 GMT) | 2026-09-20 | https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-4 · PDF https://iris.who.int/server/api/core/bitstreams/795534d8-edf3-4352-a141-2cc87ddfa561/content |
| WHO Disease Outbreak News 618 | 2026-09-25 15:16 UTC | 2026-09-23 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618 |
| ECDC live outbreak page | updated 2026-09-28 17:05 | 2026-09-26 | https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda |
| ECDC Communicable Disease Threats Report week 39 | 2026-09-25 | 2026-09-23 | https://www.ecdc.europa.eu/en/publications-data/communicable-disease-threats-report-19-25-september-week-39 |
| ECDC CDTR week 38 | 2026-09-18 | 2026-09-16 | https://www.ecdc.europa.eu/en/publications-data/communicable-disease-threats-report-12-18-september-week-38 |
| epiforecasts *BVDOutbreakSize* real-time joint model (dashboard + posterior/forecast CSVs) | 2026-09-29 | 2026-09-26 | https://epiforecasts.io/BVDOutbreakSize/stable/ (summary, national estimates, forecasts, forecast evaluation pages; `forecast.csv`, `forecast_validation.csv`, `posterior_summary.csv`, `observations.toml`) |
| Africa CDC Emergency Consultative Group statement | 2026-09-17 | — | https://africacdc.org/news-item/ebola-response-shows-progress-but-outbreak-remains-a-continental-emergency-african-scientists-say/ |
| Africa CDC / Reuters (Kaseya on contact tracing) | 2026-09-25 | — | https://www.yahoo.com/news/world/articles/congo-ebola-contact-tracing-falls-200244137.html |
| Africa CDC "10 countries at risk" (The Standard, Kenya) | 2026-09-27 | — | https://www.standardmedia.co.ke/amp/business/health-science/article/2001558791/africa-cdc-warns-kenya-at-risk-as-drc-ebola-outbreak-spreads |
| CDC MMWR 75(35), operational indicators 31 Jul–21 Aug | 2026-09-10 | 2026-08-21 | cited via the 2026-09-22 methods document (`forecasts/all/methods/2026-09-22.md`, §6) |
| OCHA DRC Ebola infographic, week 39 | 2026-09-29 | 2026-09-25 (built on N-0134) | https://reliefweb.int/report/democratic-republic-congo/republique-democratique-du-congo-epidemie-de-maladie-virus-ebola-apercu-de-la-situation-semaine-39-la-date-du-28-septembre-2026 |
| OCHA West & Central Africa events 22–28 Sep | 2026-09-29 | "as of 26 Sep" (quotes 8,116 = INSP 27 Sep) | https://reliefweb.int/report/democratic-republic-congo/west-and-central-africa-latest-events-glance-22-28-september-2026 |
| ACAPS thematic report | 2026-09-28 | 2026-09-25 | https://reliefweb.int/report/democratic-republic-congo/democratic-republic-congo-current-and-anticipated-indirect-humanitarian-impacts-ebola-outbreak-acaps-thematic-report-28-september-2026 |
| IOM press release (screenings, river ports) | 2026-09-22 | — | https://www.iom.int/news/iom-chief-calls-urgent-support-drc-faces-largest-ebola-outbreak-record |
| IOM DTM Ituri flow-monitoring dashboard week 37 | 2026-09-25 | 7–13 Sep | https://dtm.iom.int/reports/drc-ituri-population-flow-monitoring-dashboard-context-ebola-virus-disease-evd-response-2 |
| Radio Okapi, MoH weekly point (2nd Sud-Ubangi case 22 Sep) | 2026-09-27 | — | https://www.radiookapi.net/2026/09/27/actualite/sante/la-situation-debola-evolue-favorablement-en-rdc-selon-le-ministere-de-la |
| Al Jazeera (WHO DG: "far from over") | 2026-09-25, 2026-09-28 | — | https://www.aljazeera.com/news/2026/9/25/dr-congos-ebola-outbreak-spreads-to-two-new-health-zones-who-says · https://www.aljazeera.com/news/2026/9/28/ebola-cases-surpass-8000-as-drc-struggles-to-control-outbreak |
| UN News (WHO AFRO: one in three cases found after death) | 2026-09-23 | — | https://news.un.org/en/story/2026/09/1168407 |
| UN News (Kigonze IDP site, OCHA warning on contact tracing) | 2026-09-28 | — | https://news.un.org/en/story/2026/09/1168465 |
| Radio Okapi (Damas HZ response suspended) | 2026-09-14 | — | https://www.radiookapi.net/2026/09/14/actualite/sante/ituri-les-activites-de-riposte-contre-ebola-suspendues-dans-la-zone-de |
| Actualite.cd (Beni response-team strike) | 2026-09-23 | — | https://actualite.cd/2026/09/23/nord-kivu-beni-des-prestataires-de-la-riposte-contre-ebola-en-greve-depuis-deux-jours |
| Actualite.cd (180-day plan, free care) | 2026-09-26 | — | https://actualite.cd/2026/09/26/rdcebola-le-gouvernement-approuve-le-nouveau-plan-de-preparation-et-de-riposte |
| Radio Okapi (US$267 m additional US aid) | 2026-09-25 | — | https://www.radiookapi.net/2026/09/25/actualite/sante/ebola-en-rdc-les-etats-unis-annoncent-une-aide-supplementaire-de-267 |
| Africa CDC (G20+ pledges ~US$2.9 bn) | 2026-09-24 | — | https://africacdc.org/news-item/g20-mobilises-us2-9-billion-for-ebola-response-as-africa-cdc-calls-for-full-transparency-and-traceability-of-every-dollar/ |
| US CDC situation summary | 2026-09-23 | — | https://www.cdc.gov/ebola/situation-summary/index.html |
| Uganda MoH website (last Ebola item 28 Jul) | checked 2026-09-30 | — | https://health.go.ug/ |
| Rwanda MoH entry-restriction notice (live) | 2026-05-22 | — | https://www.moh.gov.rw/news-detail/notice-on-enhanced-ebola-prevention-measures |
| UAE lifts Uganda travel curbs (The National) | 2026-09-26 | — | https://www.thenationalnews.com/news/uae/2026/09/26/uae-allocates-10-million-to-tackle-ebola-outbreak-as-it-lifts-uganda-travel-restrictions/ |
| Gashema & Muvunyi, Lancet Infect Dis (spillover model, 12-week horizon) | 2026-06-25 | — | https://www.thelancet.com/journals/laninf/article/PIIS1473-3099(26)00352-X/fulltext |
| WHO Rapid Risk Assessment v4 (latest; no v5 exists) | 2026-08-14 | — | https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v4 |

Searched and **not found** at the cutoff: WHO AFRO SitRep 20 (data to 27 Sep); ECDC CDTR week 40 (due 2 Oct); any Africa CDC
BVD situation report after Issue 88 (13 Aug; the PDF posted 25 Sep as "24 September" is the 13 Sep issue); any WHO RRA v5 or
a third IHR Emergency Committee meeting; any neighbour-country alert table after WHO AFRO SitRep 18 (SitRep 19 dropped it);
any MSF/IFRC/UNICEF flash update 18–30 Sep; any onset-date epidemic-curve *n* in INSP SitReps (Figure 1 is an image without
a caption count).

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| date | SitRep | cum cases | cum deaths | 24 h cases (by province) | 24 h deaths (community + CTE) | Δ check |
|---|---|---|---|---|---|---|
| Sun 20 Sep | N-0129 | 7,733 | 3,732 | 61 (Ituri 34, NK 23, HU 4) | 33 = 22 + 11 | ✓ |
| Mon 21 Sep | N-0130 | 7,773 | 3,759 | 40 (It 19, NK 13, HU 5, Tshopo 3) | 27 = 14 + 13 | ✓ |
| Tue 22 Sep | N-0131 | 7,820 | 3,779 | 47 (It 35, NK 11, Sud-Ubangi 1) | 20 = 13 + 7 | ✓ |
| Wed 23 Sep | N-0132 | 7,890 | 3,799 | 70 (It 31, NK 31, HU 6, Bas-Uélé 1, Tshopo 1) | 20 = 11 + 9 | ✓ |
| Thu 24 Sep | N-0133 | 7,946 | 3,833 | 56 (It 35, NK 17, HU 3, BU 1) | 34 = 23 + 11 | ✓ |
| Fri 25 Sep | N-0134 | 7,989 | 3,852 | 43 (It 31, NK 9, HU 3) | 19 = 10 + 9 | ✓ |
| Sat 26 Sep | N-0135 | 8,067 | 3,901 | 78 (It 57, NK 17, HU 3, BU 1) | 49 = 34 + 15 | ✓ |
| **Sun 27 Sep** | **N-0136** | **8,116** | **3,924** | 49 (It 27, NK 18, HU 4) | 23 = 18 + 5 | ✓ |

"Δ check" = the change in the cumulative equals the SitRep's stated 24-hour count, for both metrics, nationally and per
province. **Week 39 (21–27 Sep) = 383 cases / 192 deaths**; 123 of the 192 deaths (64 %) were community deaths. The
26 Sep spike (+78 / +49) is a Mandima health-zone cluster (25 cases, 20 community deaths in one day) — lumpy community-death
detection, not a reconciliation batch; INSP's own message that day: *"hausse (83,9 %) de notification des cas confirmés
observée dans la province de l'Ituri … très marquée dans la zone de santé de Mandima"*.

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
| 2026-09-20 (wk38) | **475** | **222** | 0.830 | 7,733 | 3,732 |
| **2026-09-27 (wk39)** | **383** | **192** | **0.806** | **8,116** | **3,924** |

Weeks 30–37 are the corrected series from the previous runs' corrections registers (WHO reconciliation batch of 22 Jul and
two silent retrospective death additions stripped; raw values 839/470, 304, 367). Week 38 is **corrected this run** (see §3).
WHO AFRO SitRep 19 independently states week 38 as 475 / 222 and the 20 Sep cumulative as 7,733 / 3,732.

### 2.3 Provincial structure

| province | cum 27 Sep (cases / deaths) | wk36 | wk37 | wk38 | **wk39** | wk39/wk38 | CFR |
|---|---|---|---|---|---|---|---|
| Ituri | 6,182 / 2,848 | 349 | 294 | 288 | **235** | 0.82 | 46.1 % |
| Nord-Kivu | 1,541 / 914 | 203 | 242 | 144 | **116** | 0.81 | 59.3 % |
| Haut-Uélé | 335 / 140 | 31 | 28 | 30 | **24** | 0.80 | 41.8 % |
| Tshopo | 43 / 16 | 3 | 6 | 11 | 4 | — | 37 % |
| Bas-Uélé | 10 / 4 | 0 | 1 | 2 | 3 | — | — |
| Sud-Kivu | 3 / 1 | 0 | 0 | 0 | 0 | no case since 29 May | — |
| Sud-Ubangi | 2 / 1 | 0 | 1 | 0 | 1 (22 Sep, Bulu) | — | — |

63 of 167 health zones affected all week, no new zone (Dungu, Haut-Uélé, on 18 Sep was the last). Both Ituri and Nord-Kivu
fell ~19 % in week 39; the last two weeks' provincial mix (used for the spillover border shares) is Ituri 61 %, Nord-Kivu
30 %, Haut-Uélé 6 %, others 3 %.

### 2.4 Operational indicators, week 39 (INSP N-0130…N-0136; WHO AFRO SitRep 19 for week 38)

- **Laboratory**: samples / positives per day, national — 21 Sep 384/40 (10.4 %), 22 Sep 328/47 (14.0 %), 23 Sep 453/70
  (15.5 %), 24 Sep 446/56 (12.6 %), 25 Sep 474/43 (9.1 %), 26 Sep 422/78 (18.5 %), 27 Sep 270/49 (18.1 %). Nord-Kivu
  positivity 6.7–19.1 % (was > 30 % in week 37); Ituri 9.8–26.9 %. Testing volume is **up** while positives are down.
- **Alerts**: 1,800–2,800 per day, 89–99 % verified, 283–449 validated suspects/day, 95–100 % investigated within 24 h.
- **Contacts**: under follow-up 33,520 (20 Sep) → 31,034 (26 Sep); followed 81.4 % → **74.7 %** (26 Sep), Ituri 73 %, with
  Ituri's contact list shrinking 19,664 → 13,424. The 27 Sep SitRep repeats 26 Sep's contact figures and carries an unfilled
  placeholder, so its non-count indicators are treated as unvalidated.
- **Community deaths**: 52–78 % of daily confirmed deaths (week: 64 %); WHO AFRO week 38: 61.3 % (down from 68.0 % and a peak
  of 75.0 %). Ituri left 13–25 corpses per day unswabbed (of ~90 death alerts); WHO AFRO week 38: SDB after 86.5 % of 1,359
  death alerts.
- **Beds**: Ituri 36–43 % occupancy (1,015 beds); Nord-Kivu 63–91 % (CTE Matanda/Katwa opened 21 Sep, capacity 228 → 354
  beds), 25–32 % of Nord-Kivu patients still outside standardised structures; national 803 in isolation on 27 Sep (821 on
  20 Sep). Recoveries 1,902 → 2,088.
- **Security / access**: EDS team attacked at Paida cemetery, Beni (24 Sep); armed attack on PoC Vulemba/Butuhe, Kalunguta,
  killing a health worker (26 Sep); fire at HGR Mambasa with six suspects leaving the CTE (22 Sep); two confirmed cases
  absconded in Mangobo (Tshopo). WHO DON 618: response "in a challenging humanitarian environment, where conflict, insecurity,
  displacement … continue to hamper surveillance, case finding, contact tracing".
- **Vaccination** (research / frontline-worker use only; SAGE 19 Aug: evidence insufficient for programmatic use): Tshopo
  4,953 frontline workers (42 % of target) with a stock-out from 25 Sep; Ituri 536 cumulative from a 19–20 Sep launch in
  Bunia; Bas-Uélé 1,000; Nord-Kivu not started (36,070 identified). No ring vaccination of contacts anywhere. **Nothing here
  can have produced the decline, and nothing here is assumed to bend the forecast.**

### 2.5 Response context, 15–30 Sep (what could move *reported* counts in the window)

- **Detection-suppressing events (argue for an artefact share in the decline and for the reacceleration tail):** all
  response activities in **Damas health zone (Djugu, Ituri) suspended from 13 Sep** over three months of unpaid premiums, no
  resolution reported by 30 Sep (Radio Okapi, 14 Sep, https://www.radiookapi.net/2026/09/14/actualite/sante/ituri-les-activites-de-riposte-contre-ebola-suspendues-dans-la-zone-de);
  **Beni community-engagement, psychosocial teams and community relays on strike from 21 Sep** — the relays are the main
  source of community alerts (Actualite.cd, 23 Sep, https://actualite.cd/2026/09/23/nord-kivu-beni-des-prestataires-de-la-riposte-contre-ebola-en-greve-depuis-deux-jours);
  six Nia-Nia points of control non-functional for non-payment and Avakubi PoC closed for insecurity (INSP N-0132…N-0135);
  the **Kigonze IDP site in Bunia (~19,000 people) dispersed by security incidents from 20 Sep**, with OCHA warning that
  contact tracing will suffer (UN News, 28 Sep, https://news.un.org/en/story/2026/09/1168465); the Paida-cemetery shooting
  (Beni, 24 Sep) and the Kalunguta PoC attack (26 Sep). These are the concrete reasons `P_SHOCK` is 0.10 and
  `reacceleration` is not allowed to fall below ~0.14: fewer alerts and fewer contacts seen suppress *reported* cases now
  and release them later.
- **Detection-raising events (argue for reported counts holding up even if onsets fall):** a new 180-day national plan
  approved 26 Sep with **free care in Bunia and Rwampara** once medicines arrive (Actualite.cd, 26 Sep,
  https://actualite.cd/2026/09/26/rdcebola-le-gouvernement-approuve-le-nouveau-plan-de-preparation-et-de-riposte);
  US$267 m of additional US funding (Radio Okapi, 25 Sep) and ~US$2.9 bn pledged at the G20+ meeting of 23 Sep
  (Africa CDC, 24 Sep); the fourth Butembo treatment centre (Matanda, 30 beds, mobile laboratory) opened 21 Sep. None of
  these changes a four-week count by more than the noise already in the model, so no ascertainment trend is imposed (§9.2).
- **Ascertainment evidence new this window:** WHO AFRO (23 Sep): *one in three* new cases is identified only after death in
  the community (https://news.un.org/en/story/2026/09/1168407); INSP's own week-39 tables give 123 post-mortem-confirmed
  community deaths among 383 new cases (32 %); Africa CDC's Kaseya (25 Sep): ~30,000 contacts listed against >400,000
  expected and ">80 % of new confirmed cases" not on contact lists; health-worker CFR 23.3 % (47/202, WHO AFRO SitRep 19).
  These enter §7 as the chain-visibility and CFR-coherence signals.
- **Nothing pharmaceutical:** SAGE's 19 Aug position (Ervebo for BVD only within research protocols; efficacy against BDBV
  unknown) is unchanged; ~6,500 frontline workers vaccinated nationally by 27 Sep; no ring vaccination; no efficacy readout
  from the PARTNERS or EBO-PEP trials. Nothing in this window can have produced the decline.

---

## 3. Corrections register and evaluation of the previous run (2026-09-22)

**The 2026-09-22 anchor carried one imputed day and it undershot slightly.** That run imputed Sunday 20 Sep as 55 / 31 and
anchored at 7,727 / 3,730. N-0129 (uploaded 22 Sep 22:18 UTC, hours after that run) states 61 / 33, so the true anchor was
**7,733 / 3,732** and week 38 was **475 / 222**, not 469 / 220. Error −6 cases / −2 deaths (−1.3 % / −0.9 % on the week), the
first *undershoot* after two overshoots of the day-of-week method. This run chains from the corrected series; no imputation
is needed this week.

**Scoring the 2026-09-22 forecast against week 39 (realised 383 / 192):**

| | forecast median | realised | ratio | 50 % band | 90 % band |
|---|---|---|---|---|---|
| +1 new cases | 455 | 383 | **0.842** | 396–523 (missed, below) | 309–682 (inside) |
| +1 new deaths | 218 | 192 | **0.881** | 190–251 (inside, at the edge) | 148–327 (inside) |
| +1 cumulative cases | 8,182 | 8,116 | — | 8,123–8,250 (missed by 7) | 8,036–8,409 (inside) |

That run called the direction right (down) but not the size: it argued that Ituri was flat and capacity-pinned and let the
central path decline only ×0.97/week. Ituri then fell ×0.82. Its `peak_decline` (0.06) and `continued_trend` (0.60) at +1
bracketed what happened — a decline continuing at close to the week-38 pace — and its turning-point call therefore reads as
"continued_trend" realised. **What changes as a result** (see §4.2): this run puts more weight on the momentum of the last
two weeks (`SHRINK_TREND` 0.5 on a two-week slope of −0.20/week, versus the 70/30 blend with a flat null last week), and
because both provinces are now moving together it drops the "Ituri is capacity-pinned" upside argument to a tail risk.

### Track record at +1, weekly-new cases, now nine runs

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
| **wk39** | **383** | **455** | **0.84** |

Geometric-mean realised/forecast **0.915**, log-sd **0.198**. The 90 % bands have contained 9/9 at +1 and the 50 % bands 6/9.
Across all resolved forecast/outcome pairs of the series (now 38 for the numbers block) the 90 % bands have contained every
outcome and the 50 % bands ~71 %, so the bands remain somewhat too wide by that arithmetic. This run's model-based +1 band
(×0.70–1.21, log half-width ≈ 0.27 at 90 %) is tighter than last week's ×0.68–1.50 and close to the empirical log-sd
(1.645 × 0.198 = 0.33 at 90 %) — deliberately not tighter than that in a week when the growth rate itself is changing.

**Corrections to the published model's record**: the epiforecasts one-week-ahead forecast made 19 Sep for 20–26 Sep had a
median of **660** confirmed cases (90 % 452–927) and **289.5** deaths (227–377); realised **395 / 202** (ratios 0.60 / 0.70).
Its confirmed-case stream carries a published bias of **+0.30** (pooled) and relative CRPS skill of 6.59 against a
persistence baseline (i.e. worse than persistence). Its new forecast for the week ending 3 Oct is a median of **498**
(90 % 360–660); this run's +1 median is 354, **29 % below** it, for the same reason as last week: the model's confirmed-case
stream over-predicts and its Rt (0.79–0.93) already implies ~×0.93/week, not the ×1.30 its median would need.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = the latest fully observed week (383), `LEVEL_WEIGHTS = (1.0,)`. "Now" is the last reported
   week, not a smoothed average, because the regimes and the increments are defined on the reported series.
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × ½·log(383/572) = 0.5 × (−0.201) = −0.100`.
   - `SHRINK_TREND = 0.5`: the series' record is that the no-change null beat five of nine directional calls, so only half of
     the observed two-week slope is trusted as signal.
   - `G0_SD = 0.10`: the sd of the log step over weeks 31–39 is 0.12; the observed two-week slope is itself an average of two
     steps.
   - `PHI = 0.70`, `G_LONGRUN = −0.02`: mean reversion toward a gently declining long run (Rt slightly below 1 is the
     published model's central read; sustained deep declines in eastern-DRC Ebola outbreaks have historically stalled).
   - `G_INNOV_SD = 0.09`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic median path is therefore g = −0.076, −0.059, −0.047, −0.039 → cumulative factors 0.927, 0.874, 0.833,
   0.801 → **355, 335, 319, 307** expected cases; the simulated medians (354, 333, 318, 306) reproduce it.
3. **Observation noise.** Reported weekly counts are negative-binomial around the path mean with `NB_SIZE_CASES = 120`
   (CV ≈ 0.095 at 380/week; the observed within-plateau CV was 0.06–0.09 and week 39's daily counts ranged 40–78), and a
   **reporting-shock mixture**: with probability `P_SHOCK = 0.10` a week's reported count is multiplied by
   `exp(N(0, SHOCK_SD = 0.20))` — the 26 Sep Mandima dump, the 22 Jul WHO reconciliation batch and the 22 Aug incomplete
   reporting day are the precedents.
4. **Deaths.** Reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`, negative-binomial
   with `NB_SIZE_DEATHS = 90`, where `dcr` is logit-normal around `DCR_MEAN = 0.472` (the last four weeks' deaths divided by
   the same lagged mix: 0.492, 0.492, 0.436, 0.462) with `DCR_SD_LOGIT = 0.10` and no drift (`DCR_DRIFT_PER_WEEK = 0`).
   `DCR_LAG_WEIGHT = 0.35` because roughly a third of a week's confirmed deaths are deaths in care of cases confirmed
   earlier (community deaths, ~64 % of the total, are confirmed and counted as cases on the same day). No drift is imposed:
   the two compositional arguments cancel this week (Nord-Kivu, CFR 59 %, is losing share → ratio down; community-death share
   rose back to 64 % → ratio up).
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution, i.e. the bounds of
the central q % interval; `median` is the 0.5 quantile. Counts are rounded to integers after quantile extraction and the
ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 | 268 | 317 | **354** | 395 | 463 |
| cases | new | +2 | 222 | 282 | **333** | 393 | 497 |
| cases | new | +3 | 182 | 255 | **318** | 397 | 544 |
| cases | new | +4 | 154 | 231 | **306** | 403 | 600 |
| cases | cumulative | +1 | 8,384 | 8,433 | **8,470** | 8,511 | 8,579 |
| cases | cumulative | +2 | 8,629 | 8,727 | **8,806** | 8,895 | 9,046 |
| cases | cumulative | +3 | 8,832 | 8,993 | **9,127** | 9,284 | 9,562 |
| cases | cumulative | +4 | 9,002 | 9,235 | **9,436** | 9,683 | 10,133 |
| deaths | new | +1 | 127 | 152 | **171** | 192 | 227 |
| deaths | new | +2 | 107 | 136 | **160** | 189 | 236 |
| deaths | new | +3 | 89 | 122 | **152** | 188 | 255 |
| deaths | new | +4 | 74 | 112 | **146** | 190 | 279 |
| deaths | cumulative | +1 | 4,051 | 4,076 | **4,095** | 4,116 | 4,151 |
| deaths | cumulative | +2 | 4,175 | 4,220 | **4,257** | 4,298 | 4,366 |
| deaths | cumulative | +3 | 4,280 | 4,351 | **4,411** | 4,479 | 4,598 |
| deaths | cumulative | +4 | 4,367 | 4,471 | **4,559** | 4,664 | 4,858 |

(The CSV carries all nineteen quantile columns; the five shown are the ones a reader checks first.)

**Why this path.** Two consecutive ~19 % declines, both provinces moving together, positivity falling on rising sample
volume, Rt < 1 in the published model with P(Rt > 1) ≈ 0.25, and the operational indicators that moved the right way last
week (community-death share, swab coverage, alert investigation) mostly holding. Against a straight ×0.81 extrapolation
(→ 310 at +1, ~1,000 over four weeks): the shrinkage record above; contact follow-up *fell* to 74.7 % with Ituri's contact
list shrinking 30 % in a week (fewer contacts seen means fewer cases found early, not fewer cases); two security incidents
against burial and control teams in Nord-Kivu; the Mandima cluster shows detection is lumpy; and Nord-Kivu, at 59 % CFR and
still with patients outside standardised structures, has not shown that its decline is a controlled one. The four-week
increment median is **1,320** cases (90 % 886–2,017) against the previous run's 1,759 and the flat-at-383 null of 1,532.

**Interval width across horizons.** The 90 % band on new cases is ×0.76–1.31 of the median at +1 and ×0.50–1.96 at +4:
the growth-rate random walk compounds (sd of the cumulative log-growth grows roughly as √k × 0.09 on top of the g₀
uncertainty), while the observation-noise share of the width is roughly constant. For cumulative counts the *relative* width
narrows with the anchor in the denominator (8,384–8,579 at +1 is ±1.2 %; 9,002–10,133 at +4 is ±6 %) even as the absolute
width grows, because the anchor is known exactly. The bands are near-symmetric in log space; there is no imposed skew this
run (last run's upside skew for a capacity-pinned Ituri is retired now that Ituri is falling with the rest).

**Reported death-to-case relationship.** The implied cumulative CFR drifts 48.3 % → 48.3 % (4,559 / 9,436 at +4): the
weekly death/case ratio path (0.48 → 0.48) is held flat, inside the observed range 0.44–0.50 of the last four weeks.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases**: 572 → 475 → 383; log steps −0.186, −0.215; two-week slope **−0.20/week** (halving time ~3.5 weeks if
  sustained); the published model's growth rate at 26 Sep is −0.017 to −0.005 per day (30 % CrI), i.e. −0.12 to −0.04 per
  week, Rt 0.79–0.93. Positivity down, sample volume up, alerts and validated suspects roughly flat at 2,000/day and
  300–450/day. **Current regime: decline.**
- **New deaths**: 284 → 222 → 192; log steps −0.246, −0.145; two-week slope **−0.20/week**; the death series lags cases by
  roughly a week (35 % of a week's deaths are in-care deaths of earlier-confirmed cases) and is noisier (26 Sep: 49 deaths
  in one day). **Current regime: decline**, one week behind the case series.

`TP_CURRENT_REGIME = "decline"` for both metrics.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 simulated paths of the *new* reported series (never the cumulative) and
assigns the path at each horizon to exactly one regime by the **net log change at the end of +k relative to now**,
`r_k = log(new_+k / level_now)` with `level_now` = 383 (cases) / 192 (deaths):

| regime | rule (decline regime) | reading |
|---|---|---|
| `reacceleration` | `r_k > +TP_PLATEAU_BAND` (= +0.10) | net upward: the week ends materially above today's count |
| `plateau` | `|r_k| ≤ 0.10` | net near-zero change: the decline has stalled (includes down-then-back and up-then-down paths) |
| `continued_trend` | `r_k < −0.10` and `r_k ≥ k·g_trend − TP_TREND_TOL` (g_trend = median simulated growth −0.056/week; tol 0.35) | the decline persists, at roughly the expected pace or gentler |
| `peak_decline` | `r_k < k·g_trend − 0.35` | the turn accelerates into a collapse far steeper than the current trend |

`any_substantial_change = reacceleration + plateau + peak_decline`; `continued_trend = 1 − any_substantial_change`.
Components are rounded to two decimals first and the aggregates are formed from the rounded components, so the identities
hold exactly in the CSV. `TP_PLATEAU_BAND = 0.10`: a ±10 % net change over a week is inside the reported series' own noise
(weekly CV 0.06–0.10), so "near-zero" is defined at that scale. Probabilities are point-in-time (the classification is
re-done at each horizon), so they need not be monotone in k.

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.41 | 0.59 | 0.42 | 0.03 | 0.14 |
| cases | +2 | 0.47 | 0.53 | 0.27 | 0.10 | 0.16 |
| cases | +3 | 0.44 | 0.56 | 0.21 | 0.16 | 0.19 |
| cases | +4 | 0.42 | 0.58 | 0.17 | 0.20 | 0.21 |
| deaths | +1 | 0.48 | 0.52 | 0.36 | 0.05 | 0.11 |
| deaths | +2 | 0.50 | 0.50 | 0.25 | 0.13 | 0.12 |
| deaths | +3 | 0.48 | 0.52 | 0.19 | 0.19 | 0.14 |
| deaths | +4 | 0.44 | 0.56 | 0.16 | 0.23 | 0.17 |

**Reading.** At +1 the median path (354) is only 8 % below 383, so the plateau band and the continued-decline zone split
the mass almost evenly (0.42 / 0.41): one more week cannot distinguish "the decline goes on at ×0.92" from "the decline
stalls". `Reacceleration` (0.14 at +1 → 0.21 at +4) is the upside tail of the growth-rate walk plus the reporting-shock
mixture: a Mandima-type cluster week or a rebound in Nord-Kivu. `Peak_decline` grows with horizon (0.03 → 0.20) because
the collapse zone (`r_k < k·(−0.056) − 0.35`) is far from the median at +1 but the compounding random walk reaches it by
+3/+4 — paths on which Rt falls to ~0.7 and stays there. `Plateau` shrinks with horizon (0.42 → 0.17) as paths drift out of
the ±10 % band in either direction. Deaths show more `plateau` at +1 (0.36) and less `reacceleration` (0.11) because the
lagged mix pulls the +1 death week toward week 39's case load, and more `peak_decline` at +4 (0.23) because the death series
is noisier (smaller NB size) and its ratio uncertainty compounds with the case path.

**Against last run**: `any_substantial_change` for cases moves 0.40/0.46/0.50/0.53 → **0.59/0.53/0.56/0.58**; the
composition changes more than the total. Last run's largest change component was `reacceleration`; this run's is
`plateau` at +1 and `peak_decline`/`reacceleration` roughly tied at +4 — the arithmetic signature of a decline whose
continuation is genuinely uncertain in both directions.

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every Numbers path, a weekly importation hazard per neighbour and integrates it:

- **Base rate** `base = (SPILL_PRIOR_EVENTS + SPILL_OBS_EVENTS) / (SPILL_PRIOR_CASES + SPILL_OBS_CASES)` = (2 + 0) / (3,470 +
  5,800) = **2.16 × 10⁻⁴ export events per DRC confirmed case** — a Gamma-Poisson posterior mean. Prior: the Kivu 2018–20
  outbreak produced two export events to Uganda (June and August 2019, Kasese) in 3,470 cases. Likelihood: this outbreak has
  produced **zero** exports to any neighbour over the ~5,800 confirmed cases reported since Uganda's last imported case
  (discharge 16 July; cumulative ~2,300 then → 8,116 now). Uganda's own 2026 episode (15 imported + 5 local cases, May–July)
  is *not* counted in the likelihood because it was concurrent with the DRC declaration (day 0 seeding, not month-4 export)
  and is instead what defines Uganda's exposure of 1.0 and its onward-transmission probability.
- **Current weekly hazard** `H_i,now = base × level_cases × SPILL_EXPOSURE_i × SPILL_CONTROL_i`, so Uganda's is
  2.16e-4 × 383 × 1.0 × 0.55 = **0.045/week**. On each path the hazard scales with the simulated national weekly cases
  (`new_c / level_cases`), the provincial mix held at its current value (both big provinces are falling at the same rate,
  so the border-relevant share does not move; the current shares are Uganda 0.62, South Sudan 0.11, Rwanda 0.11, CAR 0.01,
  RoC 0.002, Burundi 0.015, Tanzania 0.03, Zambia 0.02, Angola 0.02 — see `BORDER_PROVINCES`).
- `P(imported by +k) = 1 − exp(−Σ_{j≤k} h_i(j))` per path; **`ANY_NEIGHBOUR` is computed per path as
  `1 − Π_i (1 − p_i,path)` and then averaged** — the stated dependence assumption is *conditional independence of neighbours
  given the DRC trajectory*, which the shared path makes positively dependent (a resurgent DRC week raises every hazard at
  once). This keeps `max_i p_i ≤ ANY ≤ Σ_i p_i` by construction; after rounding to three decimals the bounds are re-imposed
  on the rounded values (`emit_spread`).
- **Local transmission**: an importation observed by week j can yield a confirmed locally acquired case reported from week
  j + 1 (`SPILL_LOCAL_LAG_WEEKS = 1`, one generation interval ≈ 13.7 days per the published model, minus the fact that
  imported cases are often detected after onward exposure), with probability `SPILL_ONWARD_P_i`, plus 35 % credit
  (`same_week_w`) for an importation early in the week whose onward case is confirmed before the week ends.
  `local ≤ imported` is enforced per path.

Named per-neighbour parameters and what they rest on:

| neighbour | EXPOSURE | CONTROL | ONWARD_P | rests on |
|---|---|---|---|---|
| Uganda | 1.00 | 0.55 | 0.35 | the only neighbour with realised precedent (2019 ×2; 2026 ×15 imports → 5 local cases); Kasindi/Mpondwe the busiest crossing; Ituri's Lake Albert / Mahagi–Aru front (border zones Aru, Ariwara, Mahagi report zero cases in 21 days); CONTROL 0.55 for active PoE screening, "temporary travel bans to and from the DRC" (ECDC CDTR wk39) and a 10-week clean sheet during the Nord-Kivu surge; ONWARD 0.35 = 5 local cases from ~3 import clusters in 2026 |
| South Sudan | 0.25 | 1.00 | 0.45 | Dungu (Haut-Uélé) newly affected 18 Sep on the border; Watsa, Niangara, Poko on WHO's invasion-risk list; but 41 alerts all negative to 13 Sep, Haut-Uélé at 24 cases/week and falling; weak health system → higher onward risk if seeded |
| Central African Republic | 0.16 | 1.00 | 0.45 | Bas-Uélé (3 cases/week) and Sud-Ubangi (Bulu, 2nd case 22 Sep) front CAR; sparse population, river corridors; Priority 1B |
| Rwanda | 0.18 | 0.60 | 0.25 | Goma–Gisenyi is very high volume, but Goma HZ has zero cases in 21 days; Nord-Kivu falling; Rwanda denies entry to travellers who transited DRC in the prior 30 days (notice live), highest readiness (94 %), Marburg experience |
| Republic of the Congo | 0.12 | 1.00 | 0.40 | Sud-Ubangi / Ubangi river corridor (INSP "Corridor fluvial"); ~1,000/day screened at Bende-Bende; two cases in the fronting province |
| Burundi | 0.10 | 0.90 | 0.40 | Sud-Kivu has had no case since 29 May; 7 alerts all negative (to 13 Sep); Priority 1B |
| Tanzania | 0.06 | 1.00 | 0.35 | Priority 2; Lake Tanganyika route from a quiet Sud-Kivu |
| Zambia | 0.04 | 1.00 | 0.35 | Priority 2; two May suspects negative; long distance from any affected zone |
| Angola | 0.04 | 1.00 | 0.35 | Priority 2; no affected province within 1,000 km |

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.042 / 0.080 / 0.115 / 0.149 | 0.005 / 0.019 / 0.032 / 0.045 |
| South Sudan | 0.019 / 0.037 / 0.054 / 0.071 | 0.003 / 0.011 / 0.019 / 0.027 |
| Central African Republic | 0.012 / 0.024 / 0.035 / 0.046 | 0.002 / 0.007 / 0.013 / 0.018 |
| Rwanda | 0.008 / 0.016 / 0.024 / 0.031 | 0.001 / 0.003 / 0.005 / 0.007 |
| Republic of the Congo | 0.009 / 0.018 / 0.026 / 0.035 | 0.001 / 0.005 / 0.008 / 0.012 |
| Burundi | 0.007 / 0.014 / 0.020 / 0.026 | 0.001 / 0.004 / 0.006 / 0.009 |
| Tanzania | 0.005 / 0.009 / 0.013 / 0.018 | 0.001 / 0.002 / 0.004 / 0.005 |
| Zambia | 0.003 / 0.006 / 0.009 / 0.012 | 0.000 / 0.001 / 0.002 / 0.003 |
| Angola | 0.003 / 0.006 / 0.009 / 0.012 | 0.000 / 0.001 / 0.002 / 0.003 |
| **ANY_NEIGHBOUR** | **0.104 / 0.193 / 0.270 / 0.338** | **0.014 / 0.053 / 0.089 / 0.122** |

**How the DRC trajectory enters each neighbour's number.** Every hazard is proportional to the simulated national weekly
cases on that path, so the declining central path (×0.93, 0.87, 0.83, 0.80) lowers the four-week cumulative hazard by ~14 %
relative to a flat DRC, and the reacceleration tail (0.14–0.21 of paths) is exactly where most of the importation mass sits.
Uganda and Rwanda are driven by Nord-Kivu + Ituri; South Sudan and CAR by Haut-Uélé / Bas-Uélé (the only provinces where
the invasion-risk list and the geographic expansion point outward, which is why South Sudan holds the second place despite
a tenth of Uganda's flow); RoC and CAR carry the Sud-Ubangi river exposure. Since both big provinces fell at the same rate
in week 39, the mix — and with it the relative ordering — is unchanged from last run.

**What moved versus last run.** Uganda's `imported_case` rises (0.03/0.05/0.07/0.09 → 0.04/0.08/0.12/0.15) because the
base rate is now derived formally from the Kivu precedent rather than set by judgment, and the formal rate is higher than
last run's number; the CONTROL factor 0.55 is the deliberate offset for Uganda's screening and travel bans. Every other
neighbour is at or slightly above last run (South Sudan 0.06 → 0.07 at +4; CAR 0.05 → 0.05; Rwanda 0.05 → 0.03, down, on
Goma's 21-day zero and the entry ban). `ANY_NEIGHBOUR` imported_case at +4 is 0.34 (last run 0.33). **Drivers not
assessed**: neighbour-country alert counts after 13 Sep (WHO AFRO SitRep 19 dropped the table and SitRep 20 is not out);
Uganda's surveillance output (its MoH has published nothing since 28 Jul; X posts unreachable); IOM flow monitoring for
weeks 38–39 (week 37 is the latest: 5.8 % of Ituri travellers left the province); any effect of the Rwanda entry ban on
informal crossings. The only published per-country numbers (Gashema & Muvunyi, 25 Jun, 12-week horizon: Uganda 94 %,
South Sudan 69 %, Rwanda 9 %, Burundi 2 %) are exploratory, predate ten export-free weeks, and are not used.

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
| epiforecasts `p_drc` (confirmed-pipeline ascertainment) | 0.545 | 0.50 | 30 % CrI 0.49–0.60, 90 % 0.36–0.78; cumulative infections 15,976–19,059 (30 %) vs 8,067 confirmed at 26 Sep |
| epiforecasts onset-triangle ascertainment | 0.37 | 0.55 | "median modelled ascertainment" 30 % 0.34–0.40, 90 % 0.24–0.53 — the digitised onset curve vs modelled onsets |
| chain visibility | 0.40 | 0.60 | Africa CDC (25 Sep): ">80 % of new cases not on contact lists", ~30,000 contacts identified vs >400,000 expected; MMWR 75(35): 15–20 % of new cases were known contacts (target >90 %), 10.6 contacts per case (target ≥20) |
| alert cascade | 0.55 | 0.50 | MMWR: laboratory testing for 72 % of validated alerts (target >90 %) × ~0.75 share of true cases that raise an alert at all |
| CFR coherence | 0.65 | 0.50 | observed confirmed CFR 48.3 % vs a plausible true CFR of 33–45 % (HCW cohort 28.1 %, in-facility 28–35 %, epiforecasts structural CFR 38–60 %, historical BDBV 30–50 %), given death reporting ~0.8 |

**Deaths** (`UR_SIGNALS_DEATHS`):

| signal | implied rr | logit sd | rests on |
|---|---|---|---|
| epiforecasts `death_ascertainment` | 0.89 | 0.45 | 30 % 0.87–0.91, 90 % 0.79–0.95 |
| community-death capture | 0.72 | 0.50 | 60–65 % of confirmed deaths are community deaths; SDB after 86.5 % of death alerts (WHO AFRO wk38), Ituri 13–25 unswabbed corpses/day; an unswabbed or un-alerted community death is never counted (DRC reports zero probable deaths) |
| CFR coherence | 0.70 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ≈ 0.5 and true CFR 33–40 % |

Signals that could **not** be assessed: any serosurvey; health-service utilisation in September (ACAPS gives −42 % primary
care use in four Ituri zones for Apr–Jun, too old to enter as a current signal); the share of suspected cases never tested
after August (INSP prints validated suspects and investigations but not tests per suspect); deaths still pending among recent
cases (handled by the lag mix in Numbers, not here).

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.347 | 0.445 | **0.516** | 0.584 | 0.679 |
| cases | underreporting_rate | 0.321 | 0.416 | **0.484** | 0.555 | 0.653 |
| cases | underreporting_factor | 1.47 | 1.71 | **1.94** | 2.25 | 2.88 |
| deaths | reporting_rate | 0.659 | 0.750 | **0.802** | 0.847 | 0.896 |
| deaths | underreporting_rate | 0.104 | 0.153 | **0.198** | 0.250 | 0.341 |
| deaths | underreporting_factor | 1.12 | 1.18 | **1.25** | 1.33 | 1.52 |

Posterior logit mean/sd: cases +0.064 / 0.42; deaths +1.40 / 0.46 (printed by the script).

**Reading and reconciliation.** Both rates move up from last run (cases 0.415 → 0.516, deaths 0.650 → 0.802). The move is
led by the published model, whose case ascertainment has risen across three builds (0.49 → 0.55 → 0.545) while its death
ascertainment sits near 0.89, and by the field indicators that improved for a second week (positivity down on rising
volume; alerts flat while cases fell; investigation 95–100 %); it is held back by the chain-visibility signal (80 % of cases
off the contact lists is not a well-ascertained outbreak) and by the fall in contact follow-up to 74.7 %. Implied true burden
at the anchor: 8,116 / 0.516 ≈ **15,700 infections** (inside the model's 30 % CrI 15,976–19,059 once its later cut-off is
allowed for) and 3,924 / 0.802 ≈ **4,890 deaths**, an **implied true CFR of 31 %** — at the low end of the historical BDBV
range (30 % in 2007, 50 % in 2012) and consistent with the health-worker cohort's 28 %. The tension disclosed last run
persists in weaker form: the model's structural CFR (38–60 %) would want either a higher case rate or a lower death rate
than this pair; the pair adopted is the precision-weighted compromise and the CFR-coherence signals pull it toward the
model.

---

## 8. Late reporting (recent-week backfill, cohort = week 39 by onset / by date of death)

### 8.1 Method

`simulate_late` draws, for each of 40,000 scenarios, a delay distribution and simulates a cohort of 400 *eventually
reported* events whose occurrence dates are uniform over the seven days of the week; it then computes the share reported
by the week's end and by 7, 14, 21, 28 days after it. `unreported_this_week` = 1 − share reported by day 0;
`late_report_fraction_+k` = share arriving during week +k; `still_unreported_+k` = share not yet reported at the end of week
+k. On every scenario `unreported_this_week = Σ late_+k + still_+4` and `still_+k = unreported_this_week − Σ_{j≤k} late_+j`
hold exactly; the CSV quantiles are taken across scenarios, so the identities hold only approximately for the medians (the
script prints the gap: +0.003 for cases, +0.004 for deaths). Never-reported cases are excluded by construction — they belong
to §7.

Delay for **cases** (onset → confirmed report), all named parameters:

- Fast component: Gamma with mean `LR_CASE_DELAY_MEAN = 7.2` days (scenario-varied by `exp(N(0, 0.15))`) and shape
  `LR_CASE_DELAY_SHAPE = 2.2`. Rests on the published model's decomposition: onset-to-report Gamma shape ~1.09 × scale ~2.8
  (mean ≈ 3.0 days) plus report-to-laboratory-receipt mean **4.85** days (SD 3.8) — total ≈ 7.9 — shaded to 7.2 because
  INSP's own laboratory tables now show same-day resulting in every province (e.g. 27 Sep: 270 samples, 49 positives, all
  reconciling to that day's confirmed count) and because a Gamma with this mean and shape gives a 7-day share of ~0.53,
  matching the model's directly estimated **"share of eventual reports arriving within 7 days (median onset date)" = 0.50
  (30 % 0.50–0.52, 90 % 0.48–0.54)**.
- Backlog component: with scenario probability `LR_CASE_BACKLOG_P = 0.06` (varied ×`exp(N(0, 0.5))`) the delay is instead
  Gamma(2, mean `LR_CASE_BACKLOG_MEAN = 21` days): retrospective investigation of community clusters and data harmonisation
  (WHO DON 617 listed "reconciliation of previously unreported data" among drivers; ECDC: data "under continuous review and
  harmonisation"; OCHA's week-39 infographic footnotes retrospective harmonisation in week 30). Late confirmations enter the
  INSP series as *new* cases on the entry date, so they never revise the truncated week — the right-truncation is invisible
  on the report-date basis and must be read on the onset basis, which is what this block does.

Delay for **deaths** (death → confirmed-death report): fast Gamma mean `LR_DEATH_DELAY_MEAN = 3.0` (×`exp(N(0, 0.20))`), shape
1.6; backlog p = 0.05, mean 18 days. In-care deaths of confirmed cases (~36 % of deaths) are reported the next day; community
deaths are confirmed by post-mortem swab in 1–4 days, with the EDS tables' *"reports de la veille"* (Ituri carried 4–11
previous-day bodies each day this week; Nord-Kivu 17–23) as the visible queue. Deaths are therefore **faster** than cases:
a death is an event with a swab, an onset is a date recalled at investigation.

Signals not assessed: INSP's onset-basis curve carries no cumulative *n*, so the level of the onset triangle cannot be
measured from the primary source; the 14/21/28-day shares are not published by the model (only the 7-day share), so the
tail shape is this run's.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.672 | 0.728 | **0.762** | 0.797 | 0.838 |
| cases | late_report_fraction | +1 | 0.438 | 0.475 | **0.500** | 0.520 | 0.550 |
| cases | late_report_fraction | +2 | 0.112 | 0.152 | **0.182** | 0.212 | 0.250 |
| cases | late_report_fraction | +3 | 0.018 | 0.033 | **0.047** | 0.062 | 0.090 |
| cases | late_report_fraction | +4 | 0.003 | 0.010 | **0.015** | 0.022 | 0.035 |
| cases | still_unreported_fraction | +1 | 0.155 | 0.213 | **0.260** | 0.310 | 0.385 |
| cases | still_unreported_fraction | +2 | 0.035 | 0.055 | **0.078** | 0.103 | 0.145 |
| cases | still_unreported_fraction | +3 | 0.010 | 0.020 | **0.030** | 0.040 | 0.062 |
| cases | still_unreported_fraction | +4 | 0.002 | 0.007 | **0.015** | 0.020 | 0.035 |
| deaths | unreported_this_week | 0 | 0.328 | 0.392 | **0.438** | 0.488 | 0.557 |
| deaths | late_report_fraction | +1 | 0.288 | 0.343 | **0.380** | 0.415 | 0.460 |
| deaths | late_report_fraction | +2 | 0.010 | 0.022 | **0.032** | 0.047 | 0.075 |
| deaths | late_report_fraction | +3 | 0.002 | 0.005 | **0.010** | 0.015 | 0.025 |
| deaths | late_report_fraction | +4 | 0.000 | 0.002 | **0.005** | 0.010 | 0.015 |
| deaths | still_unreported_fraction | +1 | 0.022 | 0.040 | **0.057** | 0.078 | 0.118 |
| deaths | still_unreported_fraction | +2 | 0.007 | 0.015 | **0.022** | 0.032 | 0.055 |
| deaths | still_unreported_fraction | +3 | 0.002 | 0.007 | **0.012** | 0.020 | 0.032 |
| deaths | still_unreported_fraction | +4 | 0.000 | 0.002 | **0.007** | 0.010 | 0.020 |

**Reading.** Three-quarters of the week-39 onset cohort's eventual confirmed reports had not been made by Sunday 27 Sep —
because with a mean onset-to-confirmation delay of ~7 days an onset on the Thursday of the week has a 25 % chance of being
confirmed by Sunday and an onset on the Sunday almost none. Half the cohort arrives during the +1 week, another 18 % in +2;
1.5 % arrives after four weeks (the backlog component). Deaths are far less truncated (44 % unreported at week end, 6 % after
one more week). The right-truncation magnitude here is large in fraction terms but modest in *count* terms for the
report-date series the Numbers block forecasts, because the report-date series is by construction complete (see §9.4).

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points
Same 40,000 paths. The regime probabilities in §5 are the shares of paths whose *new* reported cases (deaths) at the end of
+k fall in each regime zone; the median is never classified alone. Check: at +1 the median case path (354) has
r = log(354/383) = −0.079, inside the ±0.10 plateau band, and the plateau probability (0.42) is indeed the largest single
component; at +4 the median (306) has r = −0.225, inside the continued-decline zone [4·(−0.056) − 0.35, −0.10) =
[−0.574, −0.10), and continued_trend (0.42) is the largest component.

### 9.2 Numbers ↔ Underreporting
The Numbers block forecasts *reported* counts under **stable ascertainment** over the four weeks: no trend is imposed on the
reporting rate and none is in the data (positivity is falling on rising volume, which is the signature of falling incidence
under constant-or-improving detection, not of a detection change large enough to move a four-week count). The
death-to-case ratio in Numbers (0.47–0.48) is the *reported* ratio, and it is consistent with the ascertainment pair: true
CFR × rr_d / rr_c = 0.311 × 0.802 / 0.516 = 0.483 — the reported ratio is reproduced from the underreporting pair (the two
blocks were built to agree on this identity).

### 9.3 Late reporting ↔ Underreporting
The two partition the cohort's missing reports: §7 covers reports that never arrive (48 % of true cases, 20 % of true
deaths at the median), §8 the delay among the 52 % / 80 % that do. Implied share of the week-39 cohort's **true** cases
reported by +k, `reporting_rate × (1 − still_unreported_+k)` at the medians: **0.38 / 0.48 / 0.50 / 0.51** (cases);
**0.76 / 0.78 / 0.79 / 0.80** (deaths). Plausible: by a month after the week the reported count of that week's onsets is
essentially its permanent value, about half of the true onsets; the deaths of that week are 80 % counted within a week.

### 9.4 Late reporting ↔ Numbers
The Numbers block is on the report-date basis, on which INSP's cumulative is complete every day (27 consecutive
zero-revision days now extend to 35). Backfill of week-39 onsets shows up in Numbers as *new* reports in the +1 and +2 weeks:
at the medians, 0.50 × (eventual week-39 onset reports) arrives in +1, i.e. a large share of the 354 forecast for +1 is
late confirmation of week-39 onsets — which is exactly why a two-week decline in the report-date series does not require
a collapse in onsets and why the plateau regime carries 0.42 at +1. The recent dip is read in this light: the report-date
week 39 (383) reflects onsets mostly from 14–24 Sep, so the decline is real for onsets in mid-September, and the +1 week's
reported count is largely determined by onsets that have already happened. The backlog assumption (6 % of cases confirmed
>2 weeks after onset) is the same one that motivates the reporting-shock mixture in Numbers (`P_SHOCK = 0.10`).

### 9.5 Spillover ↔ the rest
Same anchor (27 Sep), same paths, same hotspot read: Ituri 61 % / Nord-Kivu 30 % of the last two weeks' incidence, both
falling at ×0.81–0.82; Haut-Uélé/Bas-Uélé the outward-pointing salient; Sud-Ubangi the river exposure. The central decline
lowers every neighbour's four-week hazard by ~14 % relative to a flat DRC; the reacceleration tail of §5 is where the
importation mass concentrates. Uganda's local_transmission (0.045 at +4) sits below its imported_case (0.149) by the factor
ONWARD_P × lag structure, and ANY local (0.122) < ANY imported (0.338).

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** 16 rows; header exact; all 19 quantile columns non-decreasing within every row; non-negative integers;
  cumulative ≥ anchor at every quantile and non-decreasing across horizons; `+1` cumulative = anchor + `+1` new at every
  quantile (8,116 + 268 = 8,384 … 8,116 + 463 = 8,579; 3,924 + 127 = 4,051 … 3,924 + 227 = 4,151).
- **Turning points** 40 rows; `continued_trend + any_substantial_change = 1` and
  `any_substantial_change = plateau + peak_decline + reacceleration` exactly at every metric × horizon; regimes derived from
  the Numbers paths; non-monotone across horizons where the paths say so.
- **Spillover** 80 rows; non-decreasing in k; `local ≤ imported` everywhere; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at every
  event × horizon on the rounded values (e.g. imported +4: max 0.149 ≤ 0.338 ≤ 0.400).
- **Underreporting** 6 rows; each quantity's quantiles ordered; `underreporting_rate` = 1 − flipped `reporting_rate` and
  `underreporting_factor` = 1 / flipped `reporting_rate` within rounding; `reporting_rate` ∈ (0, 1].
- **Late reporting** 18 rows; fractions ∈ [0, 1]; `still_unreported` non-increasing in k and ≤ `unreported_this_week` at
  every quantile; identities exact on every scenario, median gaps +0.003 / +0.004.
- Shared frame: `forecast_date` 2026-09-30, `anchor_date` 2026-09-27, `days_from_anchor` 7/14/21/28, horizon dates
  identical across the four horizon-bearing CSVs; `current_week_ending` 2026-09-27; `country` = `DRC`,
  `source_countries` = `DRC`.

---

## 11. Limitations

1. **Two weeks are two weeks.** The strongest claim rests on two weekly observations plus a positivity series; the series has
   reverted before (0.880 and 0.917 in weeks 34–35 were followed by 1.136). Hence `SHRINK_TREND = 0.5` and the ±10 %
   plateau band carrying 0.42 at +1.
2. **Contact follow-up fell to 74.7 %** and Ituri's contact list shrank 30 % in a week; if that is detection weakening rather
   than fewer cases, part of the decline is artefact. Positivity falling on rising sample volume argues against, but does not
   exclude, this.
3. **The 27 Sep SitRep has editing artefacts** in its indicator text (placeholder, copied contact figures); its count tables
   are internally consistent and are the only thing used from it.
4. **No serosurvey.** Every underreporting signal is surveillance-derived and shares blind spots; `UR_EXTRA_SD` is the
   acknowledgement, not a measurement.
5. **The onset triangle's level is not measurable** from INSP; the late-reporting shape beyond 7 days is this run's.
6. **Spillover rests on a base rate** from one prior outbreak and ten export-free weeks; Uganda's clean sheet is attested by
   WHO/ECDC, not evidenced by Uganda, and neighbour alert data after 13 Sep do not exist in any published source.
7. **The published model's diagnostics are weak** this build (joint fit fails convergence checks: R-hat 1.09, ESS 23) and its
   confirmed-case stream is biased high; it is used as one signal among several, never as an anchor.
8. **Structural**: the late-reporting block and the underreporting block are linked only through the reconciliation in §9.3;
   the "recoverable" cohort is defined as eventually-reported, so `still_unreported_+4` is a pure delay tail (1.5 %), unlike
   the previous runs' construction which folded the permanent undercount into it.

---

## 12. Summary

Anchor Sunday 27 Sep 2026: **8,116 confirmed cases / 3,924 confirmed deaths** (INSP N-0136, fully observed, cross-validated
to the digit by WHO and ECDC). Week 39 printed 383 / 192, a second consecutive ~19 % fall that this time came from Ituri and
Nord-Kivu together on rising sample volume and falling positivity, so the central path continues the decline while
decelerating: +1 median 354 new cases (90 % 268–463), 4-week cumulative median 9,436 (9,002–10,133); deaths 171 at +1 and
4,559 cumulative at +4. The turning-point block, read off the same 40,000 paths, splits +1 almost evenly between a
persisting decline (0.41) and a stall into a plateau (0.42), with reacceleration 0.14 rising to 0.21 by +4. Spillover stays
small — ANY_NEIGHBOUR imported case 0.10 → 0.34 across the four weeks, Uganda 0.04 → 0.15, every other neighbour ≤ 0.07 —
under a Kivu-2019 base rate updated with ten export-free weeks. Case reporting is nowcast at 0.52 and death reporting at
0.80 (implied true CFR 31 %), and 76 % of week 39's eventually-reported cases (44 % of deaths) were still unreported at the
anchor, almost all arriving within two weeks. The five deliverables share one anchor, one path set and one ascertainment
pair, and every identity between them is checked in code.
