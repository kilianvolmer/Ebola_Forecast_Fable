# BDBV 2026 DRC outbreak — full forecast, run 2026-10-07

**`forecast_date` 2026-10-07 (Wednesday, ISO week 41) · `anchor_date` 2026-10-04 (Sunday, end of epi week 40) ·
`current_week_ending` 2026-10-04 · horizons +1…+4 = 2026-10-11, 10-18, 10-25, 11-01 (`days_from_anchor` 7, 14, 21, 28) ·
`country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central African
Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Eleventh weekly run of this series (previous runs are indexed in `forecasts/all/METHODS.md`). All five CSVs are produced
by **`reasoning/code/forecast_2026-10-07.py`** (numpy only, fixed seed 20261007, 40,000 Monte-Carlo paths);
`python3 reasoning/code/forecast_2026-10-07.py --check` rebuilds them byte for byte and runs the structural self-checks.
Every number in the CSVs is traceable to a `DATA` row or a named parameter in the `P = dict(...)` block of that script; this
document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-10-07_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-10-07_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-10-07_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-10-07_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-10-07_full.csv` | 18 |

---

## 0. Headline

**The two-week decline was interrupted.** Weekly-new confirmed cases: 572 (wk37) → 475 (wk38) → 383 (wk39) → **487** (wk40),
a ×1.27 step; confirmed deaths 284 → 222 → 192 → **224**. The rebound is led by **Nord-Kivu (116 → 188, ×1.62)**, which
overtook Ituri in daily cases on 2 and 4 October and now carries ~40 % of new cases (24 % at end-August); Ituri rose
235 → 268 (×1.14) with a resurgence in Mandima/Biakato (56 cases in the week, 18 burials on 3–4 Oct, no laboratory within
100 km); a 64th health zone (Alimbongo, southern Lubero, M23-administered) reported its first cases on 2 Oct. The
published real-time model (epiforecasts, data cut 27 Sep — *before* the rebound) puts Rt at 0.74–0.86 (30 % CrI), but
Mandima at R 1.06–2.16 (P > 1 = 0.97); the Ministry of Health declared on 2 Oct that "the peak is behind us" (Rt 0.97)
while MSF (5 Oct) described a "megafire" in Nord-Kivu with Butembo's treatment capacity saturated.

**The anchor is fully observed**: INSP SitRep N-0143 (reporting date Sunday 4 Oct, uploaded 6 Oct 09:23 UTC) gives
**8,603 confirmed cases / 4,148 confirmed deaths**, CFR 48.2 %. One day inside the week — Saturday 3 Oct, SitRep N-0142 —
was never published; its values (8,544 / 4,114; +102 / +34) are derived as N-0143's cumulative minus N-0143's own stated
24-hour count, reconcile at province and health-zone level, and equal the INSP 3 Oct figures relayed by RT en français
(5 Oct) and CIDRAP (6 Oct). ECDC (6 Oct) and US CDC (5 Oct) reproduce the 4 Oct anchor to the digit.

**First export of the outbreak beyond Uganda**: a Kenyan resident of the DRC, ill for about a month, travelled by road
through Beni to Kampala on 2 Oct, flew Entebbe → Nairobi on 3 Oct, was confirmed BDBV-positive in Kenya on 6 Oct and died
on 5 Oct night (WHO AFRO, Kenya MoH, Africa CDC, 6 Oct). Kenya is not a DRC land neighbour, but the case transited Uganda
symptomatic and undetected; Uganda's MoH (6 Oct) reports no Ugandan contacts or cases.

**The previous run (2026-09-30) missed.** Its +1 median of 354 new cases (90 % 268–463) was refuted by 487 (ratio
1.38, outside the 90 % band — the first 90 % miss of the series); deaths 171 (127–227) vs 224 (ratio 1.31, inside at the
edge); its turning-point block gave the realised regime (`reacceleration`) 0.14 for cases and 0.11 for deaths. §3 scores
this and §4.1 states what changed as a result: the current regime is now read as a **volatile plateau around ~456
cases/week** rather than a decline, the growth prior is centred near zero with wider uncertainty, and the weekly noise
parameters are widened to the series' measured volatility.

**Central path**: +1 median **452** new cases (90 % 327–620), then 449, 444, 438; deaths 218, 212, 209, 207; four-week
cumulative median **10,401** cases (9,735–11,565) and **5,003** deaths (4,712–5,500). Turning points (plateau regime, ±15 %
band): continued plateau 0.57 at +1 falling to 0.18 at +4, `peak_decline` 0.23 → 0.41, `reacceleration` 0.20 → 0.34.
Spillover: `ANY_NEIGHBOUR` imported case 0.14 → 0.45 across +1…+4, Uganda 0.09 → 0.33 (including a 0.08 chance that the
Kampala transit seeds a Uganda-confirmed case), every other neighbour ≤ 0.06. Case reporting is nowcast at **0.51**
(90 % 0.34–0.67), death reporting at **0.80** (0.66–0.90); 79 % of week 40's eventually-reported cases (48 % of deaths) were
still unreported at the anchor, almost all arriving within two weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (retrieved 2026-10-07 00:05–01:30 UTC, i.e. at or before the information cutoff).

### 1.1 Primary: INSP daily situation reports (national MoH / Institut National de Santé Publique)

| SitRep | reporting date | uploaded (UTC, WordPress media API `date_gmt`) | URL |
|---|---|---|---|
| N-0136 | 2026-09-27 | 2026-09-29 11:58 | https://insp.cd/wp-content/uploads/2026/09/SitRep_MVEBDB_136_27_09_2026.pdf |
| N-0137 | 2026-09-28 | 2026-10-01 04:42 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_137_28_09_2026.pdf |
| N-0138 | 2026-09-29 | 2026-10-01 04:43 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_138_29_09_2026.pdf |
| N-0139 | 2026-09-30 | 2026-10-02 22:30 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_139_30_09_2026.pdf |
| N-0140 | 2026-10-01 | 2026-10-02 22:32 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_140_01_10_2026.pdf |
| N-0141 | 2026-10-02 | 2026-10-04 09:20 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_141_02_10_2026.pdf |
| N-0142 | 2026-10-03 | **never uploaded** | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_142_03_10_2026.pdf → 404 |
| **N-0143** | **2026-10-04** | 2026-10-06 09:23 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_143_04_10_2026.pdf |

N-0142 does not exist on insp.cd: every filename variant (`-1`, `-2`, `_VF`, `-final`, `-scaled`, alternative date
formats) returns the WordPress 404 page; the media API (`https://insp.cd/wp-json/wp/v2/media?per_page=60&orderby=date&order=desc&media_type=application`,
queried 7 Oct 00:07 UTC; `search=142`, `search=SitRep`) jumps from N-0143 (id 25679) to N-0141 (id 25659) with ids
25660–25671 empty; the posts API has no post for 142. N-0144 (5 Oct) and N-0145 (6 Oct) are likewise absent, so **the +1
window has no observed days** (`OBSERVED_IN_WINDOW = []`). Publication lag this week was 1.3–3.0 days after the reporting
date. The weekly "Répartition hebdomadaire … SE38" PDF (uploaded 5 Oct, three identical copies) is the all-disease CNC
deck of 30 Sep and carries no health-zone weekly table; it is used only for its laboratory-coverage remark (§2.4).

Earlier days in the `DATA` block (30 Aug – 27 Sep, N-0108…N-0136) are carried from the previous runs' primary-sourced
tables and are reproduced identically by the epiforecasts observations file (`observations.toml`, data cut 27 Sep).

### 1.2 Cross-validation, modelling inputs and context

| source | published | data cut | URL |
|---|---|---|---|
| ECDC live outbreak page (4 Oct provincial table digit-identical to N-0143) | 2026-10-06 16:25 | 2026-10-04 | https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda |
| ECDC Communicable Disease Threats Report week 40 | 2026-10-02 | 2026-09-29 | https://www.ecdc.europa.eu/sites/default/files/documents/communicable-disease-threats-report-week-40-2026.pdf |
| US CDC situation summary (8,603 / 4,148; Kenya 1/1; Uganda 20+1 probable, last case 16 Jul) | 2026-10-05 | 2026-10-04 | https://www.cdc.gov/ebola/situation-summary/index.html |
| UKHSA Outbreaks under monitoring, week 39 | 2026-10-01 | 2026-09-27 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-39-week-ending-27-september-2026 |
| WHO AFRO Weekly External SitRep 19 (latest; 20 and 21 not published) | 2026-09-22 | 2026-09-20 | https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-4 |
| WHO Disease Outbreak News 618 (latest; DON API lists nothing after it) | 2026-09-25 | 2026-09-23 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON618 |
| WHO AFRO: Kenya confirms first imported BDBV case | 2026-10-06 | — | https://afro.who.int/countries/kenya/news/kenya-confirms-first-imported-bundibugyo-virus-disease-case-who-supports-control-efforts |
| Africa CDC: solidarity with Kenya; ">70 % of new cases detected in the community without prior contact identification" | 2026-10-06 | — | https://africacdc.org/news-item/africa-cdc-expresses-solidarity-with-kenya-and-calls-for-stronger-regional-ebola-preparedness |
| Africa CDC: financial tracking mechanism | 2026-10-04 | — | https://africacdc.org/news-item/africa-cdc-supports-the-government-of-the-democratic-republic-of-the-congo-in-strengthening-transparency-and-accountability-in-ebola-response-funding/ |
| Uganda MoH (Prof. Olaro): "Uganda remains free of Ebola", transit < 24 h, no contacts announced | 2026-10-06 | — | https://chimpreports.com/ministry-of-health-uganda-remains-ebola-free-despite-outbreak-report-in-kenya/ · https://www.monitor.co.ug/uganda/news/national/uganda-calls-for-calm-as-kenyan-ebola-patient-passes-through-kampala-5622274 |
| Kenya MoH statement (28 contacts, 23 passengers + 4 crew; 652,584 travellers screened, 267 tested) | 2026-10-06 | — | https://www.kenyans.co.ke/news/127622-kenya-confirms-first-ebola-case-cs-duale-announces · https://www.cidrap.umn.edu/ebola/kenya-reports-its-first-ebola-case-man-who-died-after-arriving-dr-congo |
| epiforecasts *BVDOutbreakSize* real-time joint model, stable build v3.0.0 (dev re-fit 6 Oct, same data cut) | 2026-10-01 (dev 2026-10-06) | 2026-09-27 | https://epiforecasts.io/BVDOutbreakSize/stable/ (summary, national estimates, forecasts, forecast evaluation, methods); release files `observations.toml`, `forecast.csv`, `forecast_validation.csv`, `posterior_summary.csv`, `posterior_draws.csv` at https://github.com/epiforecasts/BVDOutbreakSize/releases/latest |
| Verheyden, Mudogo & Jacquet, hierarchical Bayesian Rt (medRxiv v2; Rt 0.94 at 26 Aug) | 2026-09-11 | 2026-08-26 | https://www.medrxiv.org/content/10.64898/2026.08.19.26360792v2.full |
| MoH weekly press point (Minister Kamba: "peak behind us", Rt 0.97, 20/63 HZ silent ≥ 22 days) | 2026-10-03 | 2026-09-29 | https://www.radiookapi.net/2026/10/03/actualite/sante/ebola-baisse-du-nombre-de-nouveaux-cas-assure-le-ministre-de-la-sante |
| INSP via Actualite.cd (4,018 deaths; figures "may be adjusted after consolidation") | 2026-10-02 | 2026-09-30 | https://actualite.cd/2026/10/02/rdc-ebola-le-bilan-depasse-les-4-000-morts-selon-linstitut-national-de-sante-publique |
| INSP 3 Oct figures relayed (8,544 / 4,114) | 2026-10-05 / 10-06 | 2026-10-03 | https://rtenfrancais.tv/afrique/138718-ebola-autorites-medicales-congolaises-font-etat-plus-8500-cas-confirmes-et-plus-4100-morts · CIDRAP 6 Oct (above) |
| MSF: Nord-Kivu "megafire", NK ≈ 40 % of new cases, Butembo CTEs saturated, 34 % of confirmed patients in unequipped facilities, > 60 % community deaths | 2026-10-05 | — | https://www.msf.fr/actualites/nord-kivu-face-a-des-foyers-d-ebola-qui-se-multiplient-les-centres-de-traitement-au-bord-de-la-saturation |
| MSF: 68 % of deaths outside facilities; contact tracing hampered | 2026-09-30 | — | https://www.msf.org/what-will-it-take-end-ebola-disease-outbreak-drc |
| MSF staff member positive (Beni), evacuated to Leiden | 2026-10-01 | — | https://www.msf.org/msf-staff-tests-positive-ebola-disease-and-medically-evacuated |
| Radio Okapi: 18 Ebola burials in Biakato (Mandima) in two days; no fuel, no mobile lab, samples > 100 km to Komanda; WHO RRT for Mambasa/Mandima | 2026-10-05 | — | https://www.radiookapi.net/2026/10/05/actualite/sante/ebola-en-ituri-18-nouveaux-deces-enregistres-en-deux-jours-biakato |
| Alimbongo first cases, Kayna resurgence, all 7 Lubero HZ affected | 2026-10-03 / 10-04 | — | https://congorassure.cd/sante/2026/10/03/nord-kivuebola-lepidemie-frappe-desormais-toutes-les-zones-de-sante-de-lubero · https://www.mediacongo.net/article-actualite-168051_nord_kivu_l_epidemie_d_ebola_touche_desormais_100_du_territoire_de_lubero_avec_six_nouveaux_cas_dans_le_sud.html |
| Beni city: "significant increase" in confirmed cases | 2026-10-04 | — | https://www.mediacongo.net/article-actualite-168037_beni_des_controles_annonces_dans_les_ecoles_pour_lutter_contre_ebola.html |
| UN News / OCHA: Djugu fighting (> 5,000 displaced), Drodro RCCE suspended, Fataki → Bunia sample transfers delayed, two responders killed in Lubero | 2026-10-01 | — | https://news.un.org/fr/story/2026/10/1159585 |
| UN News: Kigonze IDP site (Bunia, ~19,000) dispersing; contact tracing compromised | 2026-09-28 | — | https://news.un.org/fr/story/2026/09/1159562 |
| Kigonze Ebola transit centre burned down (30 Sep) | 2026-10-02 | — | https://abcnews.com/Health/wireStory/congos-ebola-outbreak-recorded-4000-deaths-authorities-struggle-136943057 |
| Ituri orders relocation of Kigonze and ISP IDP sites (~32,000 people) | 2026-10-02 | — | http://www.radiookapi.net/2026/10/02/actualite/securite/les-autorites-de-lituri-delocalisent-les-sites-de-deplaces-de-kigonze |
| Sud-Ubangi: 2 confirmed cases amid doctors' strike | 2026-10-01 | — | https://www.radiookapi.net/2026/10/01/actualite/sante/sud-ubangi-deux-cas-debola-confirmes-sur-fond-de-greve-des-medecins |
| Mahagi (Uganda border): no new case for ~2 months; motorbike checkpoint evasion | 2026-10-02 | — | https://www.radiookapi.net/2026/10/02/actualite/sante/ebola-en-ituri-24-deces-mahagi-aucun-nouveau-cas-depuis-pres-de-deux-mois |
| Biakato: FARDC soldier fires on civilians (30 Sep) | 2026-10-01 | — | https://actualite.cd/2026/10/01/mambasa-un-militaire-ouvre-le-feu-sur-des-civils-biakato-plusieurs-victimes-signalees |
| ADF attacks at Nduye (Mambasa), 1 and 4 Oct | 2026-10-02 / 10-05 | — | https://radiookapi.net/2026/10/02/actualite/securite/un-ecogarde-tue-et-une-sous-station-de-la-reserve-de-faune-okapis · https://www.radiookapi.net/2026/10/05/actualite/securite/mambasa-6-corps-de-civils-decouverts-nduye-apres-une-attaque-attribuee |
| Butembo: UDPS cadre beaten to death after promoting Ebola prevention | 2026-09-28 / 10-01 | — | https://www.aljazeera.com/news/2026/9/28/ebola-cases-surpass-8000-as-drc-struggles-to-control-outbreak · https://www.aljazeera.com/news/2026/10/1/dr-congo-official-beaten-to-death-after-defending-ebola-response-is-buried |
| IOM: multinational plan 27 % funded; 141 MoH agents at 27 Ugandan entry points | 2026-10-05 | — | https://actualite.cd/2026/10/05/ebola-le-plan-de-loim-finance-seulement-27-des-besoins-pour-maintenir-la-surveillance |
| IOM DTM Ituri flow monitoring, week 37 (latest; 5.8 % of travellers leave Ituri) | 2026-09-25 | 7–13 Sep | https://dtm.iom.int/reports/drc-ituri-population-flow-monitoring-dashboard-context-ebola-virus-disease-evd-response-2 |
| World Bank in Bunia: "very promising signs … still far from completely under control" | 2026-10-06 | — | https://www.radiookapi.net/2026/10/06/actualite/sante/ebola-en-rdc-la-banque-mondiale-reaffirme-son-soutien-la-riposte-et |
| UNICEF (UN Geneva briefing): 2,076 paediatric cases, 1,162 child deaths to 29 Sep | 2026-10-06 | 2026-09-29 | https://www.unognewsroom.org/story/en/3288/un-geneva-press-briefing-06-october-2026 |
| Rwanda entry restriction (live): travellers who were in / transited DRC ≤ 30 days denied entry | 2026-05-22 | — | https://rbc.gov.rw/info-note-for-travelers/ · https://www.moh.gov.rw/news-detail/notice-on-enhanced-ebola-prevention-measures |
| WHO IHR EC second meeting report (no third meeting; RRA v4 of 20 Aug is the latest) | 2026-08-28 | — | https://www.who.int/news/item/28-08-2026-second-meeting-of-the-ihr-emergency-committee-on-the-epidemic-of-ebola-bundibugyo-virus-disease-in-the-democratic-republic-of-the-congo---meeting-report |
| CDC MMWR 75(35), operational indicators 31 Jul–21 Aug (alert testing 72 %, 15–20 % of new cases known contacts) | 2026-09-10 | 2026-08-21 | cited via `forecasts/all/methods/2026-09-22.md` §6 |
| Damas HZ suspension (13 Sep; no resumption reported) · Beni relays strike (21 Sep; unresolved) | 2026-09-14 · 2026-09-23 | — | https://www.radiookapi.net/2026/09/14/actualite/sante/ituri-les-activites-de-riposte-contre-ebola-suspendues-dans-la-zone-de · https://actualite.cd/2026/09/23/nord-kivu-beni-des-prestataires-de-la-riposte-contre-ebola-en-greve-depuis-deux-jours |

Searched and **not found** at the cutoff: WHO AFRO SitReps 20 and 21 (AFRO publication pages `-5`…`-8`, IRIS, AFRO
bulletins weeks 39–40); any WHO DON after 618; ECDC CDTR week 41 (due 9 Oct); UKHSA week 40; any Africa CDC BVD
situation report or Epidemic Intelligence issue after 20 Sep; any WHO RRA v5 or third IHR EC meeting; any
neighbour-country alerts-tested figure for September–October (latest: South Sudan 13 negatives by 29 Jul, Tanzania 64
alerts / 11 suspects negative mid-June, Zambia 2 negatives 30 May, CAR 16 / 14 negatives undated); any Uganda MoH
publication since 28 Jul other than the 6 Oct statements; IOM DTM dashboards for weeks 38–40; any confirmed, probable or
published suspected BDBV case in any of the nine neighbours between 27 Sep and 7 Oct.

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| date | SitRep | cum cases | cum deaths | 24 h cases (by province) | 24 h deaths (community + CTE) | Δ check |
|---|---|---|---|---|---|---|
| Sun 27 Sep | N-0136 | 8,116 | 3,924 | 49 (It 27, NK 18, HU 4) | 23 = 18 + 5 | ✓ (previous anchor) |
| Mon 28 Sep | N-0137 | 8,171 | 3,954 | 55 (It 36, NK 12, HU 5, Tshopo 2) | 30 = 17 + 13 | ✓ |
| Tue 29 Sep | N-0138 | 8,224 | 3,982 | 53 (It 32, NK 17, HU 4) | 28 = 22 + 6 | ✓ |
| Wed 30 Sep | N-0139 | 8,300 | 4,018 | 76 (It 43, NK 31, HU 2) | 36 = 28 + 8 | ✓ |
| Thu 1 Oct | N-0140 | 8,376 | 4,042 | 76 (It 49, NK 23, HU 3, Tshopo 1) | 24 = 19 + 5 | ✓ |
| Fri 2 Oct | N-0141 | 8,442 | 4,080 | 66 (It 28, NK 33, HU 3, Tshopo 2) | 38 = 22 + 16 | ✓ (Alimbongo new HZ, 4 cases) |
| Sat 3 Oct | *(N-0142 unpublished)* | *8,544* | *4,114* | *102 (It 57, NK 39, HU 5, Tshopo 1)* | *34 (It 19, NK 13, HU 2); split unknown* | derived = cum(143) − cum(141) − 24 h(143) |
| **Sun 4 Oct** | **N-0143** | **8,603** | **4,148** | 59 (It 23, NK 33, HU 2, Tshopo 1) | 34 = 23 + 11 | ✓ |

"Δ check" = the change in the cumulative equals the SitRep's stated 24-hour count, for both metrics, nationally and per
province (verified 136 → 141 and for the two-day step 141 → 143: +161 / +68 = 3 Oct derived + 4 Oct stated). No
"réconciliation", "validation", "mise à jour" or retrospective addition appears in any SitRep 137–143. The derived 3 Oct
day is the largest of the week: by health zone it is Mandima +20, Katwa +15, Bunia 10, Beni 9, Rwampara 8 — the Biakato
burials (Mandima) and the Butembo-axis zones, i.e. post-mortem confirmations of community deaths whose samples travel far
to a laboratory, not a data-reconciliation batch (N-0143 p.8 corroborates "23 cas confirmés sur 57 … de la veille" for
Ituri). **Week 40 (28 Sep – 4 Oct) = 487 cases / 224 deaths**; on the six reported days 131 of 190 deaths (69 %) were
community deaths (the 3 Oct split is unknown).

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
| **2026-10-04 (wk40)** | **487** | **224** | **1.272** | **8,603** | **4,148** |

Weeks 30–37 are the corrected series from the previous runs' corrections registers (WHO reconciliation batch of 22 Jul and
two silent retrospective death additions stripped; raw values 839/470, 304, 367). Weeks 38–40 are computed from the daily
table. The sd of the weekly log step over weeks 31–40 is **0.15** (it was 0.12 over weeks 31–39): the series is more
volatile than any run so far has assumed, and that number sets several parameters below.

### 2.3 Provincial structure

| province | cum 4 Oct (cases / deaths) | wk37 | wk38 | wk39 | **wk40** | wk40/wk39 | CFR |
|---|---|---|---|---|---|---|---|
| Ituri | 6,450 / 2,968 | 294 | 288 | 235 | **268** | 1.14 | 46.0 % |
| Nord-Kivu | 1,729 / 1,005 | 242 | 144 | 116 | **188** | 1.62 | 58.1 % |
| Haut-Uélé | 359 / 152 | 28 | 30 | 24 | **24** | 1.00 | 42.3 % |
| Tshopo | 50 / 17 | 6 | 11 | 4 | 7 | — | 34.0 % |
| Bas-Uélé | 10 / 4 | 1 | 2 | 3 | 0 | — | — |
| Sud-Kivu | 3 / 1 | 0 | 0 | 0 | 0 | no case since 29 May | — |
| Sud-Ubangi | 2 / 1 | 0 | 0 | 1 | 0 | no case since 22 Sep | — |

64 of 167 health zones affected (Alimbongo, Nord-Kivu, added 2 Oct). Week-40 health-zone increments: Bunia +74,
Beni +56, Mandima +56 (cumulative 120 → 176), Katwa +41, Rwampara +35, Butembo +23, Mangala +19. Ituri's share of daily new
cases fell from 65 % (28 Sep) to 39 % (4 Oct). The last two weeks' provincial mix (descriptive hotspot read used in §6) is
Ituri 58 %, Nord-Kivu 35 %, Haut-Uélé 6 %, others 1 %.

### 2.4 Operational indicators, week 40 (INSP N-0137…N-0143)

- **Laboratory**: samples / positives per day, national — 28 Sep 380/55 (14.5 %), 29 Sep 328/53 (16.2 %), 30 Sep 474/76
  (16.0 %), 1 Oct 452/76 (16.8 %), 2 Oct 323/66 (20.4 %), 4 Oct 331/59 (17.8 %); 3 Oct unknown. Nord-Kivu positivity
  8.6 → 28.4 → 20.5 %; Ituri 15.8–20.6 %. Sample volume roughly flat on week 39 (≈ 2,300 over six days) while positives
  rose: positivity is **up** (week 39: 9–18 %). The CNC deck (30 Sep) notes test coverage "< 75 % over the last 21 days,
  Nord-Kivu not reaching a quarter of suspects tested".
- **Alerts**: 1,971–2,688 per day; verification 58–100 % (30 Sep: only 58 %, ~800 Ituri alerts unverified; 29 Sep:
  Haut-Uélé reported none); validated suspects 256–514/day, 96–100 % investigated.
- **Contacts**: under follow-up 30,159–32,654; followed 82.0 % (28 Sep) → 73.1 % (2 Oct; **Nord-Kivu 60.2 %**) → 79.7 %
  (4 Oct). Haut-Uélé's denominator swings 976–2,082 day to day.
- **Community deaths**: 58–69 % of daily confirmed deaths; Ituri left 10–27 corpses per day unswabbed ("faute d'intrants et
  d'équipes à Mandima", refusals at Mangala, Fataki, Nizi); **EDS/PCI teams on strike in Bunia on 2 Oct**, no teams at
  Komanda, Mangala, Mandima; Nord-Kivu carried **44 EDS alerts over to 4 Oct** (gaps at Katwa, Beni, Mabalako).
- **Beds**: Ituri 36–39 % occupancy; Nord-Kivu 63–72 %, 103–142 patients outside standardised structures; MSF (5 Oct):
  Butembo capacity saturated, confirmed patients redirected. National 896 in isolation on 4 Oct (817 on 27 Sep).
  Recoveries 2,088 → 2,235.
- **Security / access**: Nizi activities suspended for insecurity (28 Sep); screening at PoC Zunguluka (Mambasa) halted
  from 3 Oct 15:00 after an ADF attack; PoC Butuhe closed since the 26 Sep shooting; arson attempt on PoC Maboya; threats
  against all PoC staff on the Butembo axis; CODECO/CRP/FARDC fighting in Djugu from 27 Sep (Drodro RCCE suspended, Lita
  staff fled, Fataki → Bunia samples delayed); Kigonze transit centre burned 30 Sep and ~32,000 IDPs ordered relocated;
  two responders killed in Lubero 27–28 Sep; a FARDC soldier fired on civilians in Biakato 30 Sep.
- **Vaccination** (research / frontline-worker use only): Ituri 817 cumulative then **suspended from 30 Sep for Ervebo
  stock-out** (still suspended 4 Oct); Tshopo stock-out until 600 doses arrived 4 Oct; Bas-Uélé 1,280 (9.7 % of target).
  No ring vaccination of contacts. Nothing here bends the forecast.
- **Points of control**: 235,000–275,000 travellers screened per day in DRC; 3–8 PoC alerts/day, validated suspects
  travelling Musienene → Mambasa and Beni → Mambasa; 2.4 % of travellers refused screening in Nord-Kivu.

### 2.5 Response context, 27 Sep – 7 Oct (what could move *reported* counts in the window)

- **Detection-suppressing** (argue for an artefact share in any further dip and for lumpy catch-up later): Damas HZ
  suspension (13 Sep) and the Beni community-relay strike (21 Sep) both unresolved; the Bunia EDS strike (2 Oct); the
  Sud-Ubangi doctors' strike; Djugu-north zones cut off (Fataki, Drodro, Lita); Kigonze/ISP dispersal (contact lists
  invalidated); Nord-Kivu contact follow-up 60 % on 2 Oct; Zunguluka and Butuhe PoCs closed; IOM's PoE plan 27 % funded;
  Butembo denial after the Karondwa killing. These are the reasons `P_SHOCK` rises to 0.12 and the weekly noise is widened.
- **Detection-raising**: WHO rapid-response team announced for Mambasa/Mandima (5 Oct) and drugs/PPE delivered to Mandima;
  the Biakato cluster's deaths are being confirmed with a lag (3 Oct +20 in Mandima); a new CTE planned at Mangina
  (Mabalako); Kenya's case triggers heightened regional testing. None is large enough to impose an ascertainment trend
  (§9.2).
- **Transmission-raising**: Nord-Kivu resurgence (Beni "strong increase", Katwa, Butembo saturated, 34 % of confirmed
  patients in unequipped facilities → nosocomial risk; MSF doctor infected in Beni); southern Lubero (Kayna, Alimbongo) in
  M23-administered territory where the Kinshasa-led response is weakest; Mandima/Biakato with no laboratory and no
  ambulance fuel; ~32,000 IDPs moving around Bunia; > 70 % of cases off contact lists (Africa CDC, 6 Oct).
- **Transmission-lowering / neutral**: Mahagi (Uganda border) two months silent; Sud-Kivu silent since 29 May; 20 of 63
  health zones silent ≥ 22 days (MoH, 2 Oct); US$ 2.9 bn pledged, Africa CDC/MoH pivoting to financial accountability
  (risk of further premium-driven stoppages before money reaches frontline staff).
- **Nothing pharmaceutical**: Ervebo research vaccination is suspended for stock-out in Ituri; no ring vaccination; no
  efficacy readout from PARTNERS or EBO-PEP.

---

## 3. Corrections register and evaluation of the previous run (2026-09-30)

**No corrections to the series.** The 2026-09-30 anchor (8,116 / 3,924) was fully observed and is confirmed by UKHSA
(1 Oct) and the epiforecasts observations file; every daily delta since reconciles.

**Scoring the 2026-09-30 forecast against week 40 (realised 487 / 224):**

| | forecast median | realised | ratio | 50 % band | 90 % band |
|---|---|---|---|---|---|
| +1 new cases | 354 | 487 | **1.376** | 317–395 (missed, above) | 268–463 (**missed, above**) |
| +1 new deaths | 171 | 224 | **1.310** | 152–192 (missed, above) | 127–227 (inside, at the edge) |
| +1 cumulative cases | 8,470 | 8,603 | — | 8,433–8,511 (missed) | 8,384–8,579 (missed by 24) |
| +1 cumulative deaths | 4,095 | 4,148 | — | 4,076–4,116 (missed) | 4,051–4,151 (inside) |
| turning point, cases +1 | continued 0.41 / plateau 0.42 / reacc **0.14** / peak 0.03 | r = log(487/383) = +0.24 → `reacceleration` | | | |
| turning point, deaths +1 | continued 0.48 / plateau 0.36 / reacc **0.11** / peak 0.05 | r = log(224/192) = +0.15 → `reacceleration` | | | |
| spillover +1 | ANY imported 0.104, Uganda 0.042 | no confirmed case in any neighbour; one export to Kenya (non-neighbour) via Uganda | | | |

That run argued that two consecutive ~19 % declines on falling positivity and an Rt < 1 justified trusting half of the
observed slope; the series then did what it had done in weeks 34–36 (0.880, 0.917 → 1.136) and reverted, harder. Three
lessons enter this run (§4.1): (i) **the current regime is read as a volatile plateau**, not a decline — the net two-week
change is +2.5 % and the ten-week range is 383–640; (ii) **the growth prior is centred near zero** (shrunk two-week slope
+0.006) with `G0_SD` widened to 0.13 and `G_INNOV_SD` to 0.10; (iii) **the weekly noise is widened** to the measured
volatility (`NB_SIZE_CASES` 120 → 80, `P_SHOCK` 0.10 → 0.12), and the turning-point band is re-tied to the measured
one-step noise (0.10 → 0.15, §5.2). The published model's one-week forecast for the same week (median 446, 90 % 312–615,
made from the 27 Sep cut) contained the outcome; its central read of a slow decline (Rt 0.79) is kept only as the
long-run attractor (`G_LONGRUN = −0.02`).

### Track record at +1, weekly-new cases, now ten runs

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
| **wk40** | **487** | **354** | **1.38** |

Geometric-mean realised/forecast **0.954**, log-sd **0.224** (was 0.915 / 0.198). The 90 % bands have contained 9/10 at +1
and the 50 % bands 6/10. The empirical log-sd implies a 90 % half-width of 1.645 × 0.224 = 0.37 in log space; this run's
model-based +1 band is ×0.72–1.37 of the median (log half-width ≈ 0.32–0.33), i.e. close to the empirical error and
wider than last run's ×0.76–1.31. Directionally, the no-change null has now beaten six of ten calls.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = 0.7 × 487 + 0.3 × 383 = **455.8** (`LEVEL_WEIGHTS = (0.7, 0.3)`); `level_deaths` = 0.7 × 224
   + 0.3 × 192 = 214.4. Judgment call: "now" is a blend rather than the latest week because week 40 contains the
   unpublished 3 Oct day (102, Mandima/Katwa post-mortem confirmations) and week 39 was depressed by strikes and a 30 %
   contraction of Ituri's contact list; neither week alone is the current level. The Mon–Fri average of week 40 (65/day)
   annualises to 455/week, which is where the blend sits.
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × ½·log(487/475) = 0.5 × 0.0125 = +0.006`.
   - `SHRINK_TREND = 0.5`: the no-change null has beaten six of ten directional calls.
   - `G0_SD = 0.13`: the sd of the weekly log step over weeks 31–40 is 0.15; the two-week slope averages two steps.
   - `PHI = 0.70`, `G_LONGRUN = −0.02`: gentle reversion toward a slow decline — the published model's Rt at 27 Sep is
     0.74–0.86 (30 %) and Ituri outside Mandima is falling, against Nord-Kivu rising; the two are not allowed to cancel
     exactly, so the long run leans slightly down.
   - `G_INNOV_SD = 0.10`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic median path is g = −0.002, −0.007, −0.011, −0.014 → cumulative factors 0.998, 0.991, 0.980, 0.967 →
   **455, 452, 447, 441** expected cases; the simulated medians (452, 449, 444, 438) reproduce it to within the
   negative-binomial skew.
3. **Observation noise.** Reported weekly counts are negative-binomial around the path mean with `NB_SIZE_CASES = 80`
   (CV ≈ 0.11 at 450/week; week-40 daily counts ranged 53–102, and the weekly steps of the last three weeks were −0.19,
   −0.21, +0.24), and a **reporting-shock mixture**: with probability `P_SHOCK = 0.12` a week's reported count is multiplied
   by `exp(N(0, SHOCK_SD = 0.22))` — the 22 Jul WHO batch, the 22 Aug incomplete day, the 26 Sep Mandima dump, the
   unpublished 3 Oct day and INSP's 2 Oct caveat that figures "may be adjusted after consolidation" are the precedents.
4. **Deaths.** Reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`, negative-binomial
   with `NB_SIZE_DEATHS = 60`, where `dcr` is logit-normal around `DCR_MEAN = 0.472` (the last four weeks' deaths divided by
   the same lagged mix: 0.492, 0.436, 0.462, 0.497) with `DCR_SD_LOGIT = 0.12` and no drift. `DCR_LAG_WEIGHT = 0.35`
   because roughly a third of a week's confirmed deaths are in-care deaths of cases confirmed earlier (community deaths,
   58–69 % of the total, are confirmed and counted as cases on the same day). No drift: Nord-Kivu (CFR 58 %) gaining share
   pushes the ratio up, the falling community-death share pushes it down.
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution; `median` is the
0.5 quantile. Counts are rounded to integers after quantile extraction and ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 | 327 | 397 | **452** | 514 | 620 |
| cases | new | +2 | 279 | 371 | **449** | 544 | 717 |
| cases | new | +3 | 239 | 343 | **444** | 574 | 828 |
| cases | new | +4 | 202 | 319 | **438** | 601 | 943 |
| cases | cumulative | +1 | 8,930 | 9,000 | **9,055** | 9,117 | 9,223 |
| cases | cumulative | +2 | 9,242 | 9,388 | **9,509** | 9,649 | 9,893 |
| cases | cumulative | +3 | 9,509 | 9,747 | **9,958** | 10,213 | 10,671 |
| cases | cumulative | +4 | 9,735 | 10,084 | **10,401** | 10,805 | 11,565 |
| deaths | new | +1 | 155 | 190 | **218** | 249 | 302 |
| deaths | new | +2 | 132 | 175 | **212** | 255 | 334 |
| deaths | new | +3 | 114 | 163 | **209** | 268 | 382 |
| deaths | new | +4 | 98 | 153 | **207** | 281 | 433 |
| deaths | cumulative | +1 | 4,303 | 4,338 | **4,366** | 4,397 | 4,450 |
| deaths | cumulative | +2 | 4,459 | 4,526 | **4,580** | 4,642 | 4,750 |
| deaths | cumulative | +3 | 4,595 | 4,702 | **4,792** | 4,902 | 5,099 |
| deaths | cumulative | +4 | 4,712 | 4,867 | **5,003** | 5,177 | 5,500 |

(The CSV carries all nineteen quantile columns; the five shown are the ones a reader checks first.)

**Why this path.** Three weeks that went −19 %, −19 %, +27 % on flat sample volume and rising positivity; a published
Rt below 1 that was estimated before the rebound and already under-predicted it; Nord-Kivu at ×1.62 with saturated beds and
a new southern front; Mandima at R > 1 with its deaths being confirmed late; and, on the other side, Ituri's big zones
(Bunia, Rwampara, Nizi) falling from their August peaks, 20 health zones silent, and a cluster of detection-suppressing
strikes and closures that can hold *reported* counts down for a week or two. Net: flat, with the uncertainty of a series
whose weekly log step has sd 0.15. The four-week increment median is **1,798** cases (90 % 1,132–2,962) against last run's
1,320, the flat-at-487 null of 1,948 and the published model's 1,726 (90 % 1,163–2,792, made 27 Sep).

**Interval width across horizons.** The 90 % band on new cases is ×0.72–1.37 of the median at +1 and ×0.46–2.15 at +4:
the growth-rate random walk compounds (sd of the cumulative log-growth grows roughly as √k × 0.10 on top of the g₀
uncertainty of 0.13), while the observation-noise share of the width is roughly constant. For cumulative counts the
*relative* width narrows with the anchor in the denominator (8,930–9,223 at +1 is ±1.6 %; 9,735–11,565 at +4 is ±9 %) even
as the absolute width grows, because the anchor is known exactly. The bands are near-symmetric in log space, which makes
them right-skewed in counts (hi90 − median > median − lo90), the natural shape for a count that can double but not go
below zero.

**Reported death-to-case relationship.** The implied cumulative CFR stays at 48.1–48.2 % (5,003 / 10,401 at +4): the
weekly death/case ratio path is held at 0.47, inside the observed range 0.44–0.50 of the last four weeks.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases**: 572 → 475 → 383 → 487; log steps −0.19, −0.21, **+0.24**; two-week slope **+0.006/week** (net change
  +2.5 %), three-week slope −0.054/week, ten-week range 383–640 with no sustained direction (five rises, five falls since
  week 31). Published model (cut 27 Sep): Rt 0.74–0.86 (30 %), growth −0.021 to −0.012/day, halving time 33–59 days; but
  Mandima R 1.06–2.16 and the MoH's own Rt 0.97. Positivity up (14.5 → 20.4 %) on flat sample volume; alerts flat at
  2,000–2,700/day. **Current regime: plateau** — a level of ~456/week with one-step noise sd 0.15 — because neither
   a decline nor a growth phase can be read from the net two-week change, and the one-week rebound is of the same size as
   the series' own volatility.
- **New deaths**: 284 → 222 → 192 → 224; log steps −0.25, −0.15, **+0.15**; two-week slope +0.004/week. The death series
  lags cases by roughly a week and is noisier (daily deaths/cases 0.32–0.58 within week 40). **Current regime: plateau**,
  level ~214/week.

`TP_CURRENT_REGIME = "plateau"` for both metrics.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 simulated paths of the *new* reported series (never the cumulative) and
assigns the path at each horizon to exactly one regime by the **net log change at the end of +k relative to now**,
`r_k = log(new_+k / level_now)` with `level_now` = 455.8 (cases) / 214.4 (deaths):

| regime | rule (plateau regime) | reading |
|---|---|---|
| `reacceleration` | `r_k > +TP_PLATEAU_BAND` (= +0.15, i.e. the week ends above 530 cases / 249 deaths) | net upward: the plateau breaks upward |
| `peak_decline` | `r_k < −0.15` (below 392 cases / 185 deaths) | net downward: the plateau breaks into a decline |
| `plateau` | `|r_k| ≤ 0.15` **and** some intermediate week j < k had `|r_j| > TP_EXCURSION_BAND` (= 0.30) | up-then-down or down-then-up: the series left the plateau by more than two noise sds and came back (net near-zero change) |
| `continued_trend` | `|r_k| ≤ 0.15` and no such excursion | the plateau simply persists |

`any_substantial_change = reacceleration + plateau + peak_decline`; `continued_trend = 1 − any_substantial_change`.
Components are rounded to two decimals first and the aggregates formed from the rounded components, so the identities
hold exactly in the CSV.

- `TP_PLATEAU_BAND = 0.15`: as in every previous run, the band is tied to the reported series' own one-step noise, which
  is now 0.15 (it was 0.06–0.10 when the band was 0.10); a net change inside ±15 % is not distinguishable from noise.
- `TP_EXCURSION_BAND = 0.30`: an intermediate week counts as an excursion only if it left ±30 % of the current level (two
  noise sds; week 40's own step was +0.24). Without this wider band, ordinary weekly noise would classify almost every
  path as an "excursion" and `continued_trend` would vanish by +3 for arithmetic rather than epidemiological reasons.
- At +1 there is no intermediate horizon, so `plateau` is 0 by construction and every inside-band path is
  `continued_trend`; from +2 on, `plateau` is the up-then-down / down-then-up share.
- Probabilities are point-in-time (the classification is re-done at each horizon), so they need not be monotone in k.

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.57 | 0.43 | 0.00 | 0.23 | 0.20 |
| cases | +2 | 0.37 | 0.63 | 0.03 | 0.32 | 0.28 |
| cases | +3 | 0.25 | 0.75 | 0.05 | 0.38 | 0.32 |
| cases | +4 | 0.18 | 0.82 | 0.07 | 0.41 | 0.34 |
| deaths | +1 | 0.54 | 0.46 | 0.00 | 0.21 | 0.25 |
| deaths | +2 | 0.37 | 0.63 | 0.04 | 0.31 | 0.28 |
| deaths | +3 | 0.23 | 0.77 | 0.08 | 0.37 | 0.32 |
| deaths | +4 | 0.15 | 0.85 | 0.11 | 0.40 | 0.34 |

**Reading.** At +1 the median path (452) is 1 % below the level, so the ±15 % band holds 0.57 of the paths; the
remainder splits almost evenly between a break downward (0.23: the published Rt < 1 asserting itself, or a strike week)
and a break upward (0.20: Nord-Kivu and Mandima compounding, or a Biakato-type catch-up). From +2 on, the compounding
growth-rate walk carries paths out of the band in both directions: `peak_decline` edges ahead of `reacceleration`
(0.41 vs 0.34 at +4) only because the long-run attractor is −0.02/week; `plateau` (an excursion beyond ±30 % followed by
a return inside ±15 %) is small (≤ 0.07 for cases) because a ≥ 30 % move rarely reverses fully within the horizon.
Deaths show more `reacceleration` at +1 (0.25 vs 0.20) because the lagged mix pulls the +1 death week toward week 40's
higher case load (487 vs the 456 level), and more `plateau` at +4 (0.11) because the death series is noisier (smaller NB
size), so excursions and returns are more frequent.

**Against last run**: `any_substantial_change` for cases moves 0.59/0.53/0.56/0.58 → **0.43/0.63/0.75/0.82**, and the
reference regime changes from "decline" to "plateau", so the *meaning* of `continued_trend` changes with it: last run's
0.41 meant "the decline persists", this run's 0.57 means "the plateau persists". The +1 value is lower than last run's
because the band is wider (0.15 vs 0.10) and because a plateau's continuation is a single zone, whereas last run's
"continued decline" and "plateau" together covered 0.83 of the paths.

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every Numbers path, a weekly importation hazard per neighbour and integrates it:

- **Base rate** `base = (SPILL_PRIOR_EVENTS + SPILL_OBS_EVENTS) / (SPILL_PRIOR_CASES + SPILL_OBS_CASES)` = (2 + **1**) /
  (3,470 + **6,300**) = **3.07 × 10⁻⁴ export events (to any destination) per DRC confirmed case** — a Gamma-Poisson
  posterior mean. Prior: the Kivu 2018–20 outbreak produced two export events (June and August 2019, both Uganda) in 3,470
  cases. Likelihood: this outbreak has produced **one** export event — the Kenyan traveller (Beni → Kampala 2 Oct → Nairobi
  3 Oct, confirmed 6 Oct) — over the ~6,300 confirmed cases reported since Uganda's last imported case (~2,300 on 16 July →
  8,603). Uganda's own May–July episode (15 imported + 5 local cases) is not counted in the likelihood because it was
  concurrent with the DRC declaration (day-0 seeding); it defines Uganda's destination share and onward-transmission
  probability. Last run's base rate (2.16 × 10⁻⁴) rises by 42 % on one observed event.
- **Destination shares** (`SPILL_DEST_SHARE`, new structure this run): the base rate is the rate of export events to *any*
  destination, so each neighbour receives a share of it, P(the exported case is confirmed in country i | an export
  event), with the shares summing to 1 over the nine neighbours plus "other" (Kenya, overseas medevacs). Last run's
  `EXPOSURE × CONTROL` weights summed to 1.4, which over-predicted neighbour events against the clean sheet; the present
  shares give 0.915 to the neighbours and 0.085 to other destinations, so that the expected number of neighbour-confirmed
  events over the 11 export-free weeks since mid-July is 3.07e-4 × 550 × 0.915 × 11 ≈ 1.7 (P(zero) ≈ 0.18 — consistent
  with, not contradicted by, the observed zero).
- **Current weekly hazard** `H_i,now = base × level_cases × share_i`, so Uganda's is 3.07e-4 × 455.8 × 0.55 =
  **0.077/week** (South Sudan 0.014, Rwanda 0.010, CAR 0.008, RoC and Burundi 0.006, Tanzania 0.0035, Zambia and Angola
  0.002). On each path the hazard scales with the simulated national weekly cases (`new_c / level_cases`); the provincial
  mix is held at its current value (Ituri 58 % / Nord-Kivu 35 %), which is the hotspot read of §2.3.
- `P(imported by +k) = 1 − exp(−Σ_{j≤k} h_i(j))` per path; **`ANY_NEIGHBOUR` is computed per path as
  `1 − Π_i (1 − p_i,path)` and then averaged** — the stated dependence assumption is *conditional independence of neighbours
  given the DRC trajectory*, which the shared path makes positively dependent (a resurgent DRC week raises every hazard at
  once). This keeps `max_i p_i ≤ ANY ≤ Σ_i p_i` by construction; after rounding to three decimals the bounds are re-imposed
  on the rounded values (`emit_spread`).
- **Uganda's realised exposure** (`UG_KAMPALA_CHAIN_P = 0.08`, timing `UG_KAMPALA_CHAIN_CUM = (0.20, 0.65, 0.90, 1.00)`):
  the Kenyan traveller was symptomatic (ill ~1 month, died 5 Oct) while transiting Kampala for < 24 h on 2–3 Oct (road
  from Kasindi, overnight, Entebbe departure with a normal exit temperature). A Uganda-acquired case from that exposure
  would be confirmed in Uganda and counts for `imported_case` (any origin) *and* `local_transmission`. The total is set
  at 0.08: a brief transit by a late-stage case with no identified Ugandan contacts (MoH, 6 Oct) is far less exposure than
  the 2014 Lagos or Dallas precedents, but not zero. Timing: incubation mean 6.3 d (sd 3.5) plus 3–5 days to confirmation
  → onsets 5–16 Oct, confirmations mostly 9–20 Oct, hence 20 % by +1, 65 % by +2, 90 % by +3. It is combined with the
  path-dependent hazard as `1 − (1 − p_hazard)(1 − chain_k)`.
- **Local transmission**: an importation observed by week j can yield a confirmed locally acquired case reported from week
  j + 1 (`SPILL_LOCAL_LAG_WEEKS = 1`, one generation interval ≈ 14 days per the published model, minus the fact that
  imported cases are often detected after onward exposure), with probability `SPILL_ONWARD_P_i`, plus 35 % credit
  (`same_week_w`) for an importation early in the week whose onward case is confirmed before the week ends.
  `local ≤ imported` is enforced per path.

Named per-neighbour parameters and what they rest on:

| neighbour | DEST_SHARE | ONWARD_P | rests on |
|---|---|---|---|
| Uganda | 0.55 | 0.35 | the only neighbour with realised precedent (2019 ×2; 2026 ×15 imports → 5 local cases); Kasindi/Mpondwe and the Beni–Kampala road are the busiest corridors and the one realised export used them; Ituri's Mahagi–Aru front two months silent; shaded by entry bans and PoE screening (which did not stop the 2 Oct transit) and by the destination evidence that 1 of 1 realised events went beyond Uganda; ONWARD 0.35 = 5 local cases from ~3 import clusters in 2026 |
| South Sudan | 0.10 | 0.45 | Dungu (Haut-Uélé) on the border since 18 Sep (1 case, unchanged); Watsa, Niangara, Poko on WHO's invasion-risk list; Haut-Uélé flat at 24/week; INSP's daily key message singles out "surveillance transfrontalière avec le Soudan du Sud"; weak health system → higher onward risk if seeded |
| Rwanda | 0.07 | 0.25 | up from last run (exposure 0.18 × control 0.60): Nord-Kivu now 35–40 % of new cases and the southern-Lubero front (Kayna, Alimbongo) points down the Goma axis; held by Goma's single case, Rutshuru/Nyiragongo/Karisimbi still unaffected, and the 30-day entry ban; highest readiness among neighbours |
| Central African Republic | 0.06 | 0.45 | Bas-Uélé (0 cases this week) and Sud-Ubangi (Bulu, 2 cases, none since 22 Sep) front CAR; river corridors; Priority 1B |
| Republic of the Congo | 0.04 | 0.40 | Sud-Ubangi / Ubangi river corridor ("Corridor fluvial" in INSP's key messages); ~1,000/day screened at Bende-Bende |
| Burundi | 0.04 | 0.40 | Sud-Kivu has had no case since 29 May; Priority 1B |
| Tanzania | 0.025 | 0.35 | Priority 2; Lake Tanganyika route from a quiet Sud-Kivu |
| Zambia | 0.015 | 0.35 | Priority 2; long distance from any affected zone |
| Angola | 0.015 | 0.35 | Priority 2; no affected province within 1,000 km |
| other (not emitted) | 0.085 | — | Kenya (1 realised event), air travel, medevacs |

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.089 / 0.189 / 0.267 / 0.329 | 0.025 / 0.085 / 0.126 / 0.154 |
| South Sudan | 0.014 / 0.028 / 0.042 / 0.056 | 0.002 / 0.009 / 0.015 / 0.021 |
| Central African Republic | 0.008 / 0.017 / 0.026 / 0.034 | 0.001 / 0.005 / 0.009 / 0.013 |
| Rwanda | 0.010 / 0.020 / 0.030 / 0.040 | 0.001 / 0.003 / 0.006 / 0.008 |
| Republic of the Congo | 0.006 / 0.011 / 0.017 / 0.023 | 0.001 / 0.003 / 0.005 / 0.008 |
| Burundi | 0.006 / 0.011 / 0.017 / 0.023 | 0.001 / 0.003 / 0.005 / 0.008 |
| Tanzania | 0.004 / 0.007 / 0.011 / 0.014 | 0.000 / 0.002 / 0.003 / 0.004 |
| Zambia | 0.002 / 0.004 / 0.006 / 0.009 | 0.000 / 0.001 / 0.002 / 0.003 |
| Angola | 0.002 / 0.004 / 0.006 / 0.009 | 0.000 / 0.001 / 0.002 / 0.003 |
| **ANY_NEIGHBOUR** | **0.135 / 0.268 / 0.371 / 0.453** | **0.031 / 0.109 / 0.166 / 0.209** |

**How the DRC trajectory enters each neighbour's number.** Every hazard is proportional to the simulated national weekly
cases on that path, so the flat central path leaves the four-week cumulative hazard at ~4 × the current weekly hazard,
while the reacceleration tail (0.20–0.34 of paths) is where the importation mass concentrates and the peak_decline tail
(0.23–0.41) where it thins. Uganda and Rwanda are driven by Nord-Kivu + Ituri (Nord-Kivu's rising share is why Rwanda's
share rose); South Sudan and CAR by Haut-Uélé / Bas-Uélé (flat / zero this week); RoC and CAR carry the Sud-Ubangi river
exposure (no case since 22 Sep).

**What moved versus last run.** Uganda's `imported_case` rises from 0.04/0.08/0.12/0.15 to **0.09/0.19/0.27/0.33**: the base
rate is up 42 % on the first realised export, the Kampala-transit chain adds up to 0.08, and the destination share (0.55)
replaces exposure × control (0.55) one for one. `ANY_NEIGHBOUR` imported at +4 rises 0.34 → **0.45**; every other
neighbour *falls* (South Sudan 0.07 → 0.06, CAR 0.05 → 0.03, Rwanda 0.03 → 0.04 is the exception) because the destination
shares now sum to one. **Drivers not assessed**: neighbour alert counts after July (no country has published a
September–October figure; WHO AFRO SitRep 19 dropped the table and SitReps 20–21 are not out); whether any of the Kenyan
traveller's Kampala contacts have been listed (Uganda's MoH says none; its surveillance output is otherwise unpublished
since 28 Jul); IOM flow monitoring for weeks 38–40; the effect of the Rwanda entry ban on informal crossings; the
Kayna/Alimbongo front's connection to Goma under M23 administration.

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
| epiforecasts `p_drc` (confirmed-pipeline ascertainment) | 0.53 | 0.50 | 30 % CrI 0.47–0.58 (stable page) / 0.49–0.59 (release files), 90 % 0.35–0.80; cumulative infections 16,300–19,700 (30 %) vs 8,116 confirmed at 27 Sep |
| epiforecasts onset-triangle ascertainment | 0.35 | 0.55 | "median modelled ascertainment" 30 % 0.32–0.39, 90 % 0.25–0.52 |
| chain visibility | 0.38 | 0.60 | Africa CDC (6 Oct): "> 70 % of new cases detected in the community without prior contact identification"; (25 Sep) "> 80 % not on contact lists", ~30,000 contacts vs > 400,000 expected; Nord-Kivu contact follow-up 60–77 % in week 40; MMWR 75(35): 15–20 % of new cases were known contacts |
| alert cascade | 0.55 | 0.50 | MMWR: laboratory testing for 72 % of validated alerts × ~0.75 share of true cases that raise an alert; 30 Sep only 58 % of alerts verified; Mandima/Biakato with no laboratory; CNC deck: Nord-Kivu tests < ¼ of suspects |
| CFR coherence | 0.65 | 0.50 | observed confirmed CFR 48.2 % vs a plausible true CFR of 33–45 % (HCW cohort 28 %, in-facility 28–35 %, historical BDBV 30–50 %; the model's structural CFR 46–52 % is the high end), given death reporting ~0.8 |

**Deaths** (`UR_SIGNALS_DEATHS`):

| signal | implied rr | logit sd | rests on |
|---|---|---|---|
| epiforecasts `death_ascertainment` | 0.895 | 0.45 | 30 % 0.875–0.914, 90 % 0.78–0.95 |
| community-death capture | 0.70 | 0.50 | 58–69 % of confirmed deaths are community deaths (INSP week 40; MSF 30 Sep: 68 %); 10–27 of ~80 Ituri death alerts/day unswabbed, Bunia EDS strike (2 Oct), Nord-Kivu 44 carried-over EDS alerts (4 Oct), Biakato's 18 burials of 3–4 Oct awaiting confirmation; an unswabbed or un-alerted community death is never counted (DRC reports zero probable deaths) |
| CFR coherence | 0.70 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ≈ 0.5 and true CFR 33–40 % |

Posterior logit mean / sd (printed by the script's arithmetic): cases **+0.020 / 0.42** → median 0.505; deaths
**+1.393 / 0.46** → median 0.801.

Signals that could **not** be assessed: any serosurvey; health-service utilisation in September–October; the share of
suspected cases never tested after August (INSP prints validated suspects and investigations but not tests per suspect;
the CNC deck's "< 75 % coverage" is the only pointer); deaths still pending among recent cases (handled by the lag mix in
Numbers, not here); the Kigonze/ISP dispersal's effect on case finding in Bunia.

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.338 | 0.434 | **0.505** | 0.575 | 0.671 |
| cases | underreporting_rate | 0.329 | 0.425 | **0.495** | 0.566 | 0.662 |
| cases | underreporting_factor | 1.49 | 1.74 | **1.98** | 2.31 | 2.96 |
| deaths | reporting_rate | 0.656 | 0.747 | **0.801** | 0.845 | 0.895 |
| deaths | underreporting_rate | 0.105 | 0.155 | **0.199** | 0.253 | 0.344 |
| deaths | underreporting_factor | 1.12 | 1.18 | **1.25** | 1.34 | 1.53 |

**Reading and reconciliation.** Both rates are essentially unchanged from last run (cases 0.516 → 0.505, deaths 0.802 →
0.801): the published model's ascertainment moved marginally down (p_drc 0.545 → 0.53, onset-triangle 0.37 → 0.35) and
the chain-visibility signal was lowered (0.40 → 0.38) on Africa CDC's 6 Oct figure and Nord-Kivu's 60 % follow-up; the
field indicators of week 40 (positivity up on flat volume, alerts flat, EDS strike, unswabbed corpses) are detection
*gaps* that were already in the signals. Implied true burden at the anchor: 8,603 / 0.505 ≈ **17,000 infections** (inside
the model's 30 % CrI 16,300–19,700 once its earlier cut-off is allowed for) and 4,148 / 0.801 ≈ **5,180 deaths**, an
**implied true CFR of 30 %** — at the low end of the historical BDBV range (30 % in 2007, 50 % in 2012) and consistent with
the health-worker cohort's 28 %; the model's structural CFR (46–52 %) would want a higher case rate or a lower death rate
than this pair, and the pair adopted is the precision-weighted compromise.

---

## 8. Late reporting (recent-week backfill, cohort = week 40 by onset / by date of death)

### 8.1 Method

`simulate_late` draws, for each of 40,000 scenarios, a delay distribution and simulates a cohort of 400 *eventually
reported* events whose occurrence dates are uniform over the seven days of the week; it then computes the share reported
by the week's end and by 7, 14, 21, 28 days after it. `unreported_this_week` = 1 − share reported by day 0;
`late_report_fraction_+k` = share arriving during week +k; `still_unreported_+k` = share not yet reported at the end of week
+k. On every scenario `unreported_this_week = Σ late_+k + still_+4` and `still_+k = unreported_this_week − Σ_{j≤k} late_+j`
hold exactly; the CSV quantiles are taken across scenarios, so the identities hold only approximately for the medians (the
script prints the gap: +0.005 for cases, +0.004 for deaths). Never-reported cases are excluded by construction — they belong
to §7.

Delay for **cases** (onset → confirmed report), all named parameters:

- Fast component: Gamma with mean `LR_CASE_DELAY_MEAN = 7.6` days (scenario-varied by `exp(N(0, 0.15))`) and shape
  `LR_CASE_DELAY_SHAPE = 2.2`. **Calibration**: mixed with the backlog component below, this gives an overall share of
  eventual reports arriving within 7 days of onset of **0.515** (checked by simulation: fast component alone 0.54, mixture
  0.51), matching the published model's directly estimated "share of eventual reports arriving within 7 days (median
  onset date)" of **0.507–0.520 (30 %), 0.481–0.541 (90 %)**. (Last run's mean of 7.2 gave 0.56 for the fast component,
  slightly too fast; the correction is small.) The model's decomposition — onset-to-report Gamma mean ≈ 2.6 d plus
  report-to-laboratory-receipt mean 4.6–5.2 d — sums to ≈ 7.5 d, consistent.
- Backlog component: with scenario probability `LR_CASE_BACKLOG_P = 0.08` (varied ×`exp(N(0, 0.5))`; last run 0.06) the
  delay is instead Gamma(2, mean `LR_CASE_BACKLOG_MEAN = 21` days): retrospective investigation of community clusters and
  data harmonisation (ECDC: data "under continuous review and harmonisation"; INSP 2 Oct: figures "may be adjusted after
  consolidation"), raised this run for Mandima/Biakato samples travelling > 100 km to Komanda, Fataki → Bunia sample
  transfers blocked by the Djugu fighting, and the unpublished 3 Oct day. Late confirmations enter the INSP series as
  *new* cases on the entry date, so they never revise the truncated week — the right-truncation is invisible on the
  report-date basis and must be read on the onset basis, which is what this block does.

Delay for **deaths** (death → confirmed-death report): fast Gamma mean `LR_DEATH_DELAY_MEAN = 3.3` (×`exp(N(0, 0.20))`;
last run 3.0), shape 1.6; backlog p = 0.07 (last run 0.05), mean 18 days. In-care deaths of confirmed cases (~31–42 % of
deaths this week) are reported the next day; community deaths are confirmed by post-mortem swab in 1–4 days, with the EDS
tables' carried-over bodies as the visible queue — which grew this week (Ituri 4–10 "reports" per day; Nord-Kivu 44 on
4 Oct; Biakato's 18 burials). Deaths remain **faster** than cases: a death is an event with a swab, an onset is a date
recalled at investigation.

Signals not assessed: INSP's onset-basis curve carries no cumulative *n*, so the level of the onset triangle cannot be
measured from the primary source; the 14/21/28-day shares are not published by the model (only the 7-day share), so the
tail shape is this run's; the 3 Oct community/CTE split is unrecoverable.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.698 | 0.750 | **0.785** | 0.815 | 0.855 |
| cases | late_report_fraction | +1 | 0.417 | 0.460 | **0.485** | 0.510 | 0.540 |
| cases | late_report_fraction | +2 | 0.128 | 0.168 | **0.198** | 0.225 | 0.262 |
| cases | late_report_fraction | +3 | 0.025 | 0.042 | **0.057** | 0.075 | 0.105 |
| cases | late_report_fraction | +4 | 0.005 | 0.013 | **0.020** | 0.027 | 0.042 |
| cases | still_unreported_fraction | +1 | 0.185 | 0.245 | **0.295** | 0.348 | 0.422 |
| cases | still_unreported_fraction | +2 | 0.045 | 0.073 | **0.098** | 0.125 | 0.177 |
| cases | still_unreported_fraction | +3 | 0.015 | 0.027 | **0.037** | 0.052 | 0.080 |
| cases | still_unreported_fraction | +4 | 0.005 | 0.012 | **0.020** | 0.027 | 0.045 |
| deaths | unreported_this_week | 0 | 0.365 | 0.432 | **0.480** | 0.530 | 0.600 |
| deaths | late_report_fraction | +1 | 0.312 | 0.363 | **0.398** | 0.430 | 0.470 |
| deaths | late_report_fraction | +2 | 0.017 | 0.032 | **0.045** | 0.065 | 0.097 |
| deaths | late_report_fraction | +3 | 0.003 | 0.010 | **0.015** | 0.022 | 0.035 |
| deaths | late_report_fraction | +4 | 0.000 | 0.005 | **0.008** | 0.012 | 0.022 |
| deaths | still_unreported_fraction | +1 | 0.035 | 0.057 | **0.080** | 0.108 | 0.160 |
| deaths | still_unreported_fraction | +2 | 0.010 | 0.022 | **0.032** | 0.047 | 0.075 |
| deaths | still_unreported_fraction | +3 | 0.005 | 0.010 | **0.017** | 0.025 | 0.045 |
| deaths | still_unreported_fraction | +4 | 0.002 | 0.005 | **0.010** | 0.015 | 0.025 |

**Reading.** Four-fifths of the week-40 onset cohort's eventual confirmed reports had not been made by Sunday 4 Oct — with
a mean onset-to-confirmation delay of ~7.6 days an onset on the Thursday has roughly a one-in-four chance of being
confirmed by Sunday and an onset on the Sunday almost none. Half the cohort arrives during the +1 week, another fifth in
+2; 2 % arrives after four weeks (the backlog component). Deaths are far less truncated (48 % unreported at week end, 8 %
after one more week), slightly more than last run (44 % / 6 %) because of the longer visible queue. The right-truncation
magnitude is large in fraction terms but modest in *count* terms for the report-date series the Numbers block forecasts,
because the report-date series is by construction complete (see §9.4).

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points
Same 40,000 paths. The regime probabilities in §5 are the shares of paths whose *new* reported cases (deaths) at the end of
+k fall in each regime zone; the median is never classified alone. Check: at +1 the median case path (452) has
r = log(452/455.8) = −0.008, inside the ±0.15 band, and `continued_trend` (0.57) is indeed the largest component; at +4 the
median (438) has r = −0.040, still inside the band, yet `continued_trend` is only 0.18 — because by +4 the 90 % band of
the paths (202–943) spans ×0.44–2.07 of the level and most paths have left ±15 % in one direction or the other. The
near-symmetry of `peak_decline` and `reacceleration` is the near-symmetry of the Numbers band in log space.

### 9.2 Numbers ↔ Underreporting
The Numbers block forecasts *reported* counts under **stable ascertainment** over the four weeks: no trend is imposed on
the reporting rate. The evidence cuts both ways — detection-suppressing strikes and closures against the Mandima RRT and
a Biakato catch-up — and neither is large enough to move a four-week count by more than the noise already in the model;
the reporting-shock mixture (`P_SHOCK`) is where both live. The death-to-case ratio in Numbers (0.47) is the *reported*
ratio, and it is consistent with the ascertainment pair: true CFR × rr_d / rr_c = 0.30 × 0.801 / 0.505 = 0.476 — the
reported ratio is reproduced from the underreporting pair (the two blocks were built to agree on this identity).

### 9.3 Late reporting ↔ Underreporting
The two partition the cohort's missing reports: §7 covers reports that never arrive (49.5 % of true cases, 20 % of true
deaths at the median), §8 the delay among the 50.5 % / 80 % that do. Implied share of the week-40 cohort's **true** cases
reported by +k, `reporting_rate × (1 − still_unreported_+k)` at the medians: **0.36 / 0.46 / 0.49 / 0.50** (cases);
**0.74 / 0.78 / 0.79 / 0.79** (deaths). Plausible: by a month after the week the reported count of that week's onsets is
essentially its permanent value, about half of the true onsets; the deaths of that week are ~78 % counted within a week.

### 9.4 Late reporting ↔ Numbers
The Numbers block is on the report-date basis, on which INSP's cumulative is complete every day (the zero-revision run
now extends to 42 days, the unpublished 3 Oct day included by subtraction). Backfill of week-40 onsets shows up in
Numbers as *new* reports in the +1 and +2 weeks: at the medians, 0.485 × (eventual week-40 onset reports) arrives in +1,
i.e. a large share of the 452 forecast for +1 is late confirmation of week-40 onsets. **The recent dip and rebound are
read in this light**: week 39's 383 reflected onsets mostly from 14–24 Sep, when Nord-Kivu's post-peak decline and the
contact-list contraction coincided; week 40's 487 reflects onsets from ~21 Sep–1 Oct, when Beni, Katwa and Mandima
turned up, plus the lagged confirmation of community deaths from Biakato. The +1 week's reported count is therefore
largely determined by onsets that have already happened, in zones that were rising — which is why the central path is
flat rather than declining despite the published Rt < 1. The backlog assumption (8 % of cases confirmed > 2 weeks after
onset) is the same one that motivates the reporting-shock mixture in Numbers (`P_SHOCK = 0.12`).

### 9.5 Spillover ↔ the rest
Same anchor (4 Oct), same paths, same hotspot read: Ituri 58 % / Nord-Kivu 35 % of the last two weeks' incidence, with
Nord-Kivu rising and extending south (Kayna, Alimbongo) — the reason Rwanda's share rose and the Uganda corridor (which
the Kenyan traveller used from Beni) stays dominant; Haut-Uélé flat, Sud-Ubangi quiet. The flat central path leaves every
neighbour's four-week hazard at ~4 × the current weekly hazard; the reacceleration tail of §5 is where the importation
mass concentrates. Uganda's `local_transmission` (0.154 at +4) sits below its `imported_case` (0.329) by the factor
ONWARD_P × lag structure (the Kampala chain contributes equally to both), and ANY local (0.209) < ANY imported (0.453).

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** 16 rows; header exact; all 19 quantile columns non-decreasing within every row; non-negative integers;
  cumulative ≥ anchor at every quantile and non-decreasing across horizons; `+1` cumulative = anchor + `+1` new at every
  quantile (8,603 + 327 = 8,930 … 8,603 + 620 = 9,223; 4,148 + 155 = 4,303 … 4,148 + 302 = 4,450).
- **Turning points** 40 rows; `continued_trend + any_substantial_change = 1` and
  `any_substantial_change = plateau + peak_decline + reacceleration` exactly at every metric × horizon; regimes derived from
  the Numbers paths; non-monotone across horizons permitted (here monotone by coincidence of a compounding walk).
- **Spillover** 80 rows; non-decreasing in k; `local ≤ imported` everywhere; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at every
  event × horizon on the rounded values (e.g. imported +4: max 0.329 ≤ 0.453 ≤ 0.537).
- **Underreporting** 6 rows; each quantity's quantiles ordered; `underreporting_rate` = 1 − flipped `reporting_rate` and
  `underreporting_factor` = 1 / flipped `reporting_rate` within rounding; `reporting_rate` ∈ (0, 1].
- **Late reporting** 18 rows; fractions ∈ [0, 1]; `still_unreported` non-increasing in k and ≤ `unreported_this_week` at
  every quantile; identities exact on every scenario, median gaps +0.005 / +0.004.
- Shared frame: `forecast_date` 2026-10-07, `anchor_date` 2026-10-04, `days_from_anchor` 7/14/21/28, horizon dates
  2026-10-11 / 10-18 / 10-25 / 11-01 identical across the four horizon-bearing CSVs; `current_week_ending` 2026-10-04;
  `country` = `DRC`, `source_countries` = `DRC`.

---

## 11. Limitations

1. **One unpublished day inside the anchor week.** The 3 Oct values are derived by subtraction and reconcile at every
   level, but the day's community/CTE split, laboratory and alert indicators are unrecoverable, and its size (102) is the
   week's largest; `LEVEL_WEIGHTS` is the acknowledgement.
2. **The regime call is the weakest link.** Reading the series as a plateau rather than a decline (or a resurgence) rests
   on a net two-week change of +2.5 % in a series whose one-step noise is 0.15; if Nord-Kivu's ×1.62 is the start of a
   Nord-Kivu-led growth phase (MSF's reading), the reacceleration tail (0.20 → 0.34) is where that lives, and the band and
   excursion thresholds (0.15 / 0.30) are judgment calls tied to measured noise, not to a scoring rule.
3. **The published model is a week stale** (cut 27 Sep, before the rebound) and its confirmed-case stream has a documented
   high bias; its Rt is used only as the long-run attractor, not as the current growth rate.
4. **Spillover rests on a base rate** from one prior outbreak and one realised event; the destination shares are judgment;
   Uganda's surveillance output is unpublished and the Kampala transit's contact listing is unknown.
5. **No serosurvey.** Every underreporting signal is surveillance-derived and shares blind spots; `UR_EXTRA_SD` is the
   acknowledgement, not a measurement.
6. **The onset triangle's level is not measurable** from INSP; the late-reporting shape beyond 7 days is this run's.
7. **Detection-suppressing events are concentrated and unresolved** (Damas, Beni relays, Bunia EDS, Sud-Ubangi doctors,
   Djugu-north, two PoCs); if several resolve at once, a catch-up week beyond the shock mixture is possible.
8. **Structural**: the late-reporting block and the underreporting block are linked only through the reconciliation in
   §9.3; the "recoverable" cohort is defined as eventually reported, so `still_unreported_+4` is a pure delay tail (2 %).

---

## 12. Summary

Anchor Sunday 4 Oct 2026: **8,603 confirmed cases / 4,148 confirmed deaths** (INSP N-0143, fully observed, cross-validated
to the digit by ECDC and US CDC; one unpublished day derived by subtraction). Week 40 printed 487 / 224, a ×1.27 rebound
led by Nord-Kivu (×1.62) and a Mandima resurgence that refuted the previous run's declining path (+1 median 354 vs 487,
outside its 90 % band), so this run reads the series as a volatile plateau around ~456 cases/week: +1 median 452 new cases
(90 % 327–620), 4-week cumulative median 10,401 (9,735–11,565); deaths 218 at +1 and 5,003 cumulative at +4. The
turning-point block, read off the same 40,000 paths with a ±15 % band tied to the series' measured noise, gives the
plateau a 0.57 chance of persisting through +1 and 0.18 through +4, with breaks downward (0.23 → 0.41) slightly more
likely than upward (0.20 → 0.34). Spillover rises on the outbreak's first export beyond Uganda (the Kenyan traveller who
transited Kampala): ANY_NEIGHBOUR imported case 0.14 → 0.45 across the four weeks, Uganda 0.09 → 0.33, every other
neighbour ≤ 0.06. Case reporting is nowcast at 0.51 and death reporting at 0.80 (implied true CFR 30 %), and 79 % of week
40's eventually-reported cases (48 % of deaths) were still unreported at the anchor, almost all arriving within two weeks.
The five deliverables share one anchor, one path set and one ascertainment pair, and every identity between them is
checked in code.
