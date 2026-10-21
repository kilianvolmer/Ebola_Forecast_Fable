# BDBV 2026 DRC outbreak — full forecast, run 2026-10-21

**`forecast_date` 2026-10-21 (Wednesday, ISO week 43) · `anchor_date` 2026-10-18 (Sunday, end of epi week 42) ·
`current_week_ending` 2026-10-18 · horizons +1…+4 = 2026-10-25, 11-01, 11-08, 11-15 (`days_from_anchor` 7, 14, 21, 28) ·
`country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central African
Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Thirteenth weekly run of this series (previous runs are indexed in `forecasts/all/METHODS.md`). All five CSVs are produced
by **`reasoning/code/forecast_2026-10-21.py`** (numpy only, fixed seed 20261021, 40,000 Monte-Carlo paths);
`python3 reasoning/code/forecast_2026-10-21.py --check` rebuilds them byte for byte and runs the structural self-checks.
Every number in the CSVs is traceable to a `DATA` row or a named parameter in the `P = dict(...)` block of that script; this
document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-10-21_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-10-21_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-10-21_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-10-21_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-10-21_full.csv` | 18 |

---

## 0. Headline

**The plateau is now five weeks old and its last three weeks are the flattest stretch of the outbreak.** Weekly-new confirmed
cases: 475 (wk38) → 383 (wk39) → 487 (wk40) → 463 (wk41) → **486** (wk42); confirmed deaths 222 → 192 → 224 → 233 → **221**.
Week 42 is fully published (INSP N-0151…N-0157) and the anchor Sunday is an observed SitRep for the first time since
27 September: **9,552 confirmed cases / 4,602 confirmed deaths at 18 Oct** (N-0157, uploaded 19 Oct 20:11 UTC). The week was
lumpy at the edges — 40 cases on Saturday 17 Oct (positivity 9.7 %), 97 on Sunday 18 Oct (positivity 19.4 %; Nord-Kivu 48
> Ituri 42 for the first time in a month, Vuhovi 15 in one day after zero all week, 30 of the 97 confirmed post mortem) — and
flat in the middle (65–79/day). Ituri carried 55 % of the week (Mandima 79, Bunia 63, Rwampara 35, Mambasa 31), Nord-Kivu 36 %
(Beni 66, Katwa 16, Vuhovi 16, Butembo 15), Haut-Uélé 7 % (Wamba 21, Isiro 6), Tshopo 3 % (Bafwasende 10), and an eighth
province — **Nord-Ubangi** (Wapinda, 2 cases, 16 Oct, on the CAR border) — brought the affected health zones to 66 of 178.
Contact follow-up fell to 76.9 % (Ituri 69.9 %, Bunia 26 %); Nord-Kivu's treatment beds are at 85–89 % with suspect beds at
93–99 %. The published real-time model has not advanced its data cut (10 Oct; Rt 1.05–1.20 at 30 %, 0.83–1.52 at 90 %;
Nord-Kivu R 1.12–1.34, Ituri 0.93–1.07). WHO AFRO's SitRep 22 reads "no sustained downward trajectory … repeated declines and
rebounds"; WHO's Regional Director (18 Oct): "pockets … going down, but geographically it's spreading out"; Bloomberg (20 Oct)
reads the same series as "increased for the third straight week".

**The previous run (2026-10-14) scored well again**: +1 median 470 new cases (50 % 413–533) against 486 realised (ratio 1.03),
deaths 219 (191–251) against 221 (1.01), cumulative 9,536 against 9,552 and 4,600 against 4,602, all inside the 50 % bands;
its turning-point call (continued plateau 0.57 / 0.53) was the regime realised for both metrics; no neighbour reported a
confirmed case (ANY_NEIGHBOUR imported 0.23 at +1). §3 scores it and §4.1 states what changes: little in the Numbers block
(the trend window becomes the whole five-week plateau so that the strike-depressed week 39 is an interior point rather
than the start of a "rising" four-week window; the reporting-shock probability rises 0.12 → 0.15 for the named one-off
events in the +1/+2 windows), and more in Spillover, where **two air exports confirmed outside the neighbour set — Kenya's
index (now a nine-case cluster) and Nigeria's first case (20 Oct), both having transited Uganda — raise the base export rate
and move destination weight from Uganda to "other"**.

**Central path**: +1 median **480** new cases (90 % 345–664), then 482, 484, 484; deaths 229, 229, 230, 231; four-week
cumulative median **11,500** cases (10,768–12,806) and **5,535** deaths (5,207–6,091). Turning points (plateau regime, ±15 %
band): continued plateau 0.56 at +1 falling to 0.17 at +4, `peak_decline` 0.22 → 0.37, `reacceleration` 0.22 → 0.38.
Spillover: `ANY_NEIGHBOUR` imported case 0.25 → 0.61 across +1…+4, Uganda 0.20 → 0.48, every other neighbour ≤ 0.08. Case
reporting is nowcast at **0.49** (90 % 0.33–0.65), death reporting at **0.80** (0.65–0.89); 77 % of week 42's eventually-reported
cases (48 % of deaths) were still unreported at the anchor, almost all arriving within two weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (retrieved 2026-10-21 00:05–01:50 UTC, i.e. at or before the information cutoff).

### 1.1 Primary: INSP daily situation reports (national MoH / Institut National de Santé Publique)

| SitRep | reporting date | uploaded (UTC, WordPress media API `date_gmt`) | URL |
|---|---|---|---|
| N-0149 | 2026-10-10 | 2026-10-11 22:55 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_149_10_10_2026.pdf |
| N-0150 | 2026-10-11 | 2026-10-14 08:13 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_150_11_10_2026.pdf |
| N-0151 | 2026-10-12 | 2026-10-14 08:16 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_151_12_10_2026.pdf |
| N-0152 | 2026-10-13 | 2026-10-15 16:38 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_152_13_10_2026.pdf |
| N-0153 | 2026-10-14 | 2026-10-16 06:50 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_153_14_10_2026.pdf |
| N-0154 | 2026-10-15 | 2026-10-17 10:53 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_154_15_10_2026.pdf |
| N-0155 | 2026-10-16 | 2026-10-18 08:21 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_155_16_10_2026.pdf |
| N-0156 | 2026-10-17 | 2026-10-19 08:58 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_156_17_10_2026.pdf |
| **N-0157** | **2026-10-18** | 2026-10-19 20:11 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_157_18_10_2026.pdf (post https://insp.cd/sitrep-n157-mve-bdbv-18-10-2026/) |
| N-0158, N-0159 | 19–20 Oct | **not uploaded** at the cutoff | — |
| INSP weekly table SE40 (4–10 Oct; CNC meeting 14 Oct) | 2026-10-10 | 2026-10-19 08:04 | https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE40_2026.pdf |

N-0158 and N-0159 do not exist on insp.cd: the media API
(`https://insp.cd/wp-json/wp/v2/media?per_page=40&orderby=date&order=desc&media_type=application`, queried 21 Oct ~00:10 UTC)
lists N-0157 as the newest SitRep, the posts API's newest post is "SitRep N°157" (19 Oct 20:12 UTC), and every filename
variant (`-1`, `-2`, `_VF`) for 158/159 returns 404; no variant exists for 150–157 either. Publication lag this week was 1–3 days
after the reporting date. Each PDF was downloaded and text-extracted (`pdftotext -layout`); the headline box, Tableau 1
(province), Tableau 2 (province × health zone), Tableau 3 (alerts) and the laboratory, contact, case-management and
EDS sections were read directly, and every daily delta reconciles with the SitRep's own stated 24-hour count (§2.1) with
one exception noted there.

Earlier days in the `DATA` block (30 Aug – 10 Oct, N-0108…N-0149) are carried from the previous runs' primary-sourced tables
and are reproduced identically by the epiforecasts observations file (`observations.toml`, `as_of_date = "2026-10-10"`) and,
for 26 Sep – 18 Oct, by the INRB-UMIE `BDBV2026-Data` national series (github.com/INRB-UMIE/BDBV2026-Data, build 19–20 Oct;
7–8 Oct and 15 Oct absent there).

### 1.2 Cross-validation, modelling inputs and context

| source | published | data cut | URL |
|---|---|---|---|
| ECDC live outbreak page (18 Oct provincial table digit-identical to N-0157 Tableau 1; 9,552 / 4,602; 66/178 HZ, 8 provinces; 937 hospitalised; 76.9 % contacts; Kenya 8; "data … under continuous review and harmonisation") | 2026-10-20 15:00 | 2026-10-18 | https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda |
| ECDC Communicable Disease Threats Report week 42 (9,277 / 4,478 at 14 Oct; province table at 15 Oct; Kenya contacts 5 outside Kenya; Uganda "temporary travel bans to and from the DRC") | 2026-10-16 | 2026-10-14 | https://www.ecdc.europa.eu/sites/default/files/documents/communicable-disease-threats-report-week-42-2026.pdf |
| US CDC situation summary (DRC 9,552 / 4,602; Uganda 20 conf + 1 prob, last case 21 Jun; Kenya 9 / 1; France 1 / 0; "suspected cases and suspected deaths in DRC have been temporarily excluded") | 2026-10-20 | 2026-10-18 | https://www.cdc.gov/ebola/situation-summary/index.html |
| US CDC entry-suspension order (DRC, Uganda, South Sudan; 30 days) | 2026-10-11 | — | https://www.cdc.gov/port-health/legal-authorities/evdorder.html |
| WHO AFRO Weekly External Situation Report 22 (data to 11 Oct; 463 / 233 in week 41; 9,066 / 4,381; 65 HZ, 50 active; 21-day comparison −18.4 %; weekly deaths 192 → 224 → 233, community share 67.4 %; contact follow-up avg 81.4 %; Mandima +765 %; readiness tiers: Uganda, CAR, South Sudan, RoC, Burundi, Rwanda = Priority 1B) — SitRep 23 not yet published | IRIS 2026-10-11 (page dated 11 Oct) | 2026-10-11 | https://afro.who.int/countries/kenya/publication/ebola-bundibugyo-virus-disease-outbreak-democratic-republic-congo-weekly-external-situation-report · PDF https://iris.who.int/bitstreams/0d84cbfc-f4f5-4ed9-915d-fa09d4c6dc70/download |
| WHO AFRO Weekly Bulletin on Outbreaks, week 40 (8,603 / 4,148 at 4 Oct; Ituri 75 % of cumulative but 39 % of new) | 2026-10-05 (IRIS) | 2026-10-04 | https://iris.who.int/bitstreams/81e35bc7-beb2-4c63-b6e9-fa3d7375ebc3/download |
| WHO Disease Outbreak News 619 (latest; no DON on BDBV after it — DON 620 is a Russian pneumonia cluster, 621/622 404) | 2026-10-08 | 2026-10-06 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619 |
| WHO AFRO: Nigeria confirms imported BDBV case (Abuja; "recent travel history to Uganda"; onset 7 Oct, confirmed 20 Oct; 44 contacts; "investigations are ongoing to establish the likely source"; Kenya "nine cases linked to an imported case") | 2026-10-20 | — | https://www.afro.who.int/countries/nigeria/news/nigeria-confirms-imported-case-ebola-bundibugyo-virus-disease |
| WHO AFRO: Nord-Ubangi diagnostic capacity (Gbadolite PCR) · Beach Ngobila screening, Brazzaville system "next week" | 2026-10-20 · 2026-10-18 | — | https://afro.who.int/fr/countries/democratic-republic-of-congo/news/maladie-virus-bundibugyo-le-nord-ubangi-renforce-sa-capacite-de-diagnostic-en-premiere-ligne · https://www.afro.who.int/fr/countries/democratic-republic-of-congo/news/au-beach-ngobila-de-kinshasa-la-technologie-renforce-le-bouclier-sanitaire-entre-kinshasa-et |
| WHO Regional Director Janabi via Euronews / AP ("pockets … going down, but geographically it's spreading out") | 2026-10-18 / 19 | — | https://www.euronews.com/2026/10/19/ebola-kenya-confirms-eighth-case-as-drc-outbreak-reaches-new-province · https://www.nbcnews.com/world/africa/dr-congos-fast-moving-ebola-outbreak-spreads-eighth-province-rcna604234 |
| UN News (FR) on WHO SitRep 22 ("sans qu'une tendance à la baisse durable ne se dessine"; "propagation asynchrone") | 2026-10-15 | 2026-10-11 | https://news.un.org/fr/story/2026/10/1159669 |
| UKHSA Outbreaks under monitoring, week 41 (9,066 / 4,381; Ituri 6,695 / 3,099; NK 1,911 / 1,092; HU 383 / 162) — week 42 not out | 2026-10-15 | 2026-10-11 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-41-week-ending-11-october-2026 |
| Africa CDC communiqué on response funding (US$962 m to NGOs/IOs; > US$700 m unaccounted) · Kenya four additional cases (128/130 contacts traced) · situational report 2 Oct (latest on khub) | 2026-10-15 · 10-17 · 10-05 | — | https://africacdc.org/news-item/communique-dafrica-cdc-sur-le-financement-de-la-riposte-a-lepidemie-debola-en-rdc/ · https://africacdc.org/news-item/africa-cdc-reaffirms-support-to-kenya-following-confirmation-of-four-additional-ebola-cases/ · https://khub.africacdc.org/records/resource/bundibugyo-virus-disease-outbreak-situational-report-october-2-2026 |
| epiforecasts *BVDOutbreakSize* real-time joint model, dev build (release results-3086; **data cut unchanged at 10 Oct**; Rt, growth, ascertainment, delays, forecasts, evaluation) · open PR #1141 advancing the data to SitRep 154 (unmerged) | 2026-10-16 | 2026-10-10 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/national.html (also `estimates/summary.html`, `estimates/province.html`, `forecasts/national.html`, `evaluation/forecast/national.html`); release files `observations.toml`, `forecast.csv`, `posterior_summary.csv` from https://github.com/epiforecasts/BVDOutbreakSize/releases/latest |
| INRB-UMIE BDBV2026-Data (national cumulative series, health-zone file) | build 2026-10-19/20 | 2026-10-18 | https://github.com/INRB-UMIE/BDBV2026-Data |
| Bloomberg "Congo Ebola cases stop declining as North Kivu outbreak worsens" ("third straight week"; "97 new cases … the most since Oct. 3") | 2026-10-20 | 2026-10-18 | https://www.bloomberg.com/news/articles/2026-10-20/congo-ebola-cases-stop-declining-as-north-kivu-outbreak-worsens |
| Reuters (via Daily Maverick) / NPR-AP / Vanguard / News Central on Nigeria's case and Uganda's statement ("Uganda has NO confirmed active Ebola cases"; "Travel through Uganda does not establish that infection occurred here"; "There's no Ebola in Uganda") · Premium Times (Nigeria's minister: "We presume it is likely that it was picked up in Uganda"; 44 contacts) | 2026-10-20 / 21 | — | https://www.dailymaverick.co.za/article/2026-10-20-nigeria-confirms-ebola-case-in-patient-who-arrived-from-uganda/ · https://www.npr.org/2026/10/20/g-s1-148975/nigeria-confirms-ebola-case · https://www.vanguardngr.com/2026/10/uganda-seeks-details-of-nigerias-confirmed-ebola-case/ · https://newscentraltv.com/uganda-reports-no-active-ebola-cases-despite-nigeria-outbreak/ · https://www.premiumtimesng.com/health/health-news/918701-ebola-44-identified-contacts-to-stay-isolated-for-three-weeks-minister.html |
| Kenya cluster: AP (ninth case; 135 contacts, 134 quarantined; first cohort released 25 Oct; "no evidence of transmission beyond known contacts") · Al Jazeera · Kenyans.co.ke (DG Amoth) · WHO AFRO (third case) · UN News (six passengers with foreign numbers hard to reach) | 2026-10-20 · 10-20 · 10-20 · 10-16 · 10-15 | — | https://www.yahoo.com/news/world/articles/kenya-confirms-ebola-case-bringing-161520467.html · https://www.aljazeera.com/news/2026/10/20/kenya-confirms-ninth-ebola-case · https://www.kenyans.co.ke/news/128729-ministry-health-confirms-9th-ebola-case-kenya · https://www.afro.who.int/countries/kenya/news/who-supports-kenyas-ebola-response-third-case-found-early-quarantine · https://news.un.org/en/story/2026/10/1168602 |
| Uganda: Parliament (Aceng: "declared Ebola-free and remains so"; "porous borders") · Daily Monitor, Kasese (Mpondwe cargo-only; two drivers back from DRC isolated at Bwera, asymptomatic; "no suspected Ebola cases") · Nord-Kivu governor back from Uganda on Kasindi (no reopening) | 2026-10-15 · 10-15 · 10-12 | — | https://nilepost.co.ug/news/378601/ssenyonyi-seeks-answers-over-travel-restrictions-on-ugandans-after-ebola-outbreak · https://www.monitor.co.ug/uganda/news/national/ebola-restrictions-hurt-businesses-at-kasese-mpondwe-border-5632728 · https://www.congoquotidien.com/2026/10/12/gouverneur-nord-kivu-ouganda-ebola/ |
| Mutwanga / Kasindi (MCZ: 24 confirmed, 5 in Kasindi, "un cas qui a fui en Ouganda", died and buried there · 20 Oct: 31 confirmed since 20 Aug, 9 in Kasindi; Bulongo CTE works started 19 Oct; mayor: Uganda "a déjà pris des mesures aux frontières") | 2026-10-13 · 10-20 | 10-12 · 10-20 | https://www.radiomoto.net/2026/10/13/nord-kivu-24-cas-confirmes-debola-en-zone-de-sante-de-mutwanga-dont-5-a-kasindi-un-malade-en-fuite-retrace-en-ouganda-mcz/ · https://www.radiomoto.net/2026/10/20/stop-ebola-au-nord-kivu-la-commune-de-kasindi-annonce-le-renforcement-des-mesures-de-prevention/ |
| Nord-Ubangi eighth province (Wapinda, 2 cases incl. 1 death; INRB confirmation 18 Oct; 7-expert team) | 2026-10-19 | 2026-10-17 | https://www.radiookapi.net/2026/10/19/actualite/sante/ebola-le-nord-ubangi-8e-province-touchee-par-lepidemie-en-rdc · https://actualite.cd/2026/10/19/rdc-le-nord-ubangi-devient-la-8e-province-touchee-par-ebola · https://www.aa.com.tr/en/africa/ebola-spreads-to-8th-province-in-dr-congo/4092950 |
| Nord-Kivu "Journée Stop Ebola" 19 Oct and provincial restrictions (gatherings suspended, passenger caps, burials ≤ 20; governor: 1,252 deaths at 17 Oct, CFR 60 %) · one-week Nord-Kivu entry ban from Ituri from 19 Oct (AP) · "fermer les frontières avec l'Ituri pendant une semaine" (Reporter.cd) | 2026-10-19 · 10-18 · 10-19 | — | https://www.radiookapi.net/2026/10/19/actualite/sante/une-journee-stop-ebola-paralyse-plusieurs-agglomerations-du-nord-kivu · https://actualite.cd/2026/10/19/ebola-au-nord-kivu-les-autorites-renforcent-les-restrictions-et-suspendent-plusieurs · https://www.reporter.cd/rdc-plus-de-1-100-morts-debola-au-nord-kivu-une-journee-sans-activites-decretee-ce-lundi/ |
| Nord-Kivu provincial coordination (10 Oct: 1,908 / 1,149; 25 new in 9 HZ) · 15 Oct cumulative 2,055 / 1,231 / 534 active (at the Beni Ervebo launch) | 2026-10-12 · 10-17 | 10-10 · 10-15 | https://www.congoquotidien.com/2026/10/12/ebola-nord-kivu-25-nouveaux-cas/ · https://actualite.cd/2026/10/17/nord-kivu-beni-lance-la-vaccination-contre-ebola-avec-le-vaccin-ervebo |
| 72 of 97 implementing organisations barred from the field pending accreditation (Minister Kamba) · Bunia provider strike (INSP N-0153) · Rwampara response staff 48-h ultimatum ("77 jours sans … primes") · Nord-Kivu health unions' 14-day strike notice from 15 Oct | 2026-10-16 · 10-16 · 10-20 · 10-18 | — | https://www.radiookapi.net/2026/10/16/actualite/sante/rdc-72-structures-nayant-pas-justifie-lutilisation-de-fonds-ebola · (N-0153) · https://www.radiookapi.net/2026/10/20/actualite/sante/les-prestataires-de-la-riposte-contre-ebola-rwampara-menacent-darreter-le · https://www.radiookapi.net/2026/10/18/actualite/sante/les-syndicats-de-sante-de-beni-butembo-lubero-donnent-un-preavis-de-greve |
| Biakato (Mandima) laboratory operational (samples no longer travel > 100 km to Komanda) · MSF closes the 100-bed Elikya CTE in Bunia on 31 Oct · MSF "children are being left behind" (1 in 4 NK cases a child) · MSF Hoffmann: "I can't see an end to this epidemic" | 2026-10-15 · 10-20 · 10-15 · 10-19 | — | https://www.congoquotidien.com/2026/10/15/biakato-laboratoire-ebola-operationnel/ · https://www.radiookapi.net/2026/10/20/actualite/sante/msf-annonce-la-fermeture-de-son-centre-de-traitement-debola-elikya-bunia · https://www.msf.org/children-are-being-left-behind-ebola-disease-response · https://www.vrt.be/vrtnws/en/2026/10/19/ebola-outbreak-in-drc-without-extra-aid-i-cant-see-an-end-to-t/ |
| Lubero territory 31 new cases in a week · Kanyabayonga health centres confined (AFC/M23 area) · Mangina pupils (≥ 7 confirmed) · Tchomia 21 days silent · Mambasa ADF attacks 14–15 Oct · Beni decontamination teams assaulted (N-0157) | 2026-10-16 · 10-15 · 10-20 · 10-15 · 10-16 | — | https://www.radiookapi.net/2026/10/16/actualite/sante/31-nouveaux-cas-debola-signales-lubero · https://www.radiookapi.net/2026/10/15/actualite/sante/deux-centres-de-sante-confines-kanyabayonga-apres-la-detection-de-cas · https://actualite.cd/2026/10/20/ebola-beni-sept-eleves-contamines-en-deux-semaines-mangina · https://www.radiookapi.net/2026/10/15/actualite/sante/aucun-nouveau-cas-debola-depuis-21-jours-tchomia-4-personnes-gueries · https://www.radiomoto.net/2026/10/16/mambasa-dix-civils-tues-par-les-adf-a-makimbilio-et-biasiko-des-habitants-se-deplacent-vers-des-zones-securisees/ |
| Tumaini ring-vaccine trial (NCT07842107) not started by 18 Oct: CEPI "expected to begin in the coming weeks"; SAGE chair "before the end of this month"; INSP N-0155/N-0157 "préparatifs du projet TUMAINI" · Beni Ervebo frontline campaign launched 16 Oct (322 of 7,105 by 18 Oct) | 2026-10-13 · 10-14 · 10-17 | — | https://cepi.net/final-preparations-underway-pivotal-phase-23-bundibugyo-vaccine-trial · https://medicalxpress.com/news/2026-10-dr-congo-ebola-vaccine-trial.html · https://www.africanews.com/2026/10/17/frontline-workers-in-drc-receive-ervebo-vaccine-amid-growing-ebola-outbreak/ |
| Neighbours: South Sudan simulation exercise 19–23 Oct ("not a declaration of an outbreak") · Rwanda RBC entry rule (live) and unofficial Goma–Gisenyi restrictions since 10 Oct · Tanzania Travel Advisory 18 (screening of all arrivals) · Zambia Q3 (four alerts, all negative) · CAR "aux portes de la Centrafrique" · Angola "fronteiras equipadas" · Ethiopia measures | 2026-10-19 · 05-22 / 10-12 · 10-17 · Oct · 10-16 · 10-07 · 10-20 | — | https://eyeradio.org/south-sudan-launches-ebola-preparedness-simulation-exercise-amid-kenyas-eighth-confirmed-case/ · https://rbc.gov.rw/info-note-for-travelers/ · https://www.radiookapi.net/2026/10/12/actualite/societe/goma-gisenyi-de-nouvelles-restrictions-aux-frontieres-ravivent-les · https://www.thecitizen.co.tz/tanzania/news/national/tanzania-tightens-ebola-screening-after-kenya-confirms-three-cases-5635806 · https://afro.who.int/countries/zambia/publication/who-zambia-newsletter-3rd-quarter-2026-jul-sept · https://oubanguimedias.com/2026/10/16/rdc-lepidemie-debola-aux-portes-de-la-centrafrique/ · https://www.jornaldeangola.ao/ao/noticias/fronteiras-equipadas-para-travar-o-ebola/ · http://thepeninsulaqatar.com/article/20/10/2026/ethiopia-health-ministry-intensifying-ebola-outbreak-preventive-measures |
| WHO RRA v4 / second IHR EC meeting (latest; no v5 or third meeting) · RRA v3 readiness language | 2026-08-20 / 08-28 · 06-06 | — | https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026 |
| CDC MMWR 75(35), operational indicators 31 Jul–21 Aug (alert testing 72 %) | 2026-09-10 | 2026-08-21 | cited via `forecasts/all/methods/2026-09-22.md` §6 |
| Previous run's sources (Ministry 13 Oct figure via AP / Reuters / Al Jazeera; Minister Kamba 2–3 Oct "le pic est derrière nous"; Africa CDC 6–8 Oct "> 70 % of new cases … not previously listed as contacts", "only 23 % of expected contacts traced") | 2026-10-13 · 10-03 · 10-06 / 10-08 | — | listed in `reasoning/2026-10-14_all-forecast-full.md` §1 |

Searched and **not found** at the cutoff: INSP SitReps N-0158, N-0159 and the SE41 weekly table; WHO AFRO SitRep 23 (data to
18 Oct) and weekly bulletins 41–42; any WHO DON on BDBV after 619; any DG media-briefing remarks after 7 Oct; WHO RRA v5 or a
third IHR EC meeting; ECDC CDTR week 43; UKHSA week 42; any Africa CDC situational report after 2 Oct or weekly-briefing
transcript 8–21 Oct; any OCHA situation overview for weeks 42–43 (ReliefWeb blocked) or UNICEF October SitRep; an
epiforecasts build with a data cut after 10 Oct; any Ministry press point with epidemiological figures 12–21 Oct (the
Minister's statements were about funding and accreditation); the Tumaini first participant; any Ugandan, South Sudanese,
Rwandan, Burundian, Tanzanian, Zambian, Angolan, CAR or RoC official report of a confirmed, probable or published suspected
BDBV case 12–21 Oct; any Ugandan confirmation or denial of the Mutwanga patient's death in Uganda; any Ugandan alert-test or
contact counts; IOM October flow monitoring; an Africa CDC October readiness-tier list; Nord-Kivu per-zone bulletins after
15 Oct; the outcome of the Rwampara ultimatum (due 22 Oct).

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| date | SitRep | cum cases | cum deaths | 24 h cases (by province) | 24 h deaths (community + CTE) | samples / positives | Δ check |
|---|---|---|---|---|---|---|---|
| Sat 10 Oct | N-0149 | 8,978 | 4,336 | 64 (It 30, NK 25, HU 7, Tshopo 2) | 21 = 13 + 8 | 445 / 64 (14.3 %) | ✓ |
| Sun 11 Oct | N-0150 | 9,066 | 4,381 | 88 (It 56, NK 28, HU 4) | 45 = 37 + 8 | 423 / 88 (20.8 %) | ✓ in text / Tableau 2; the headline box and Tableau 1 print **9,065** (HU 382 vs 383) — previous anchor confirmed |
| Mon 12 Oct | N-0151 | 9,144 | 4,410 | 79 (It 40, NK 27, HU 8, Tshopo 4) | 29 = 18 + 11 | 419 / 79 (18.9 %) | **−1**: 9,065 + 79 = 9,144, i.e. the 9,065 base was carried forward; the series silently loses one case (Ituri 6,695 + 40 = 6,735 expected vs 6,734 printed) |
| Tue 13 Oct | N-0152 | 9,212 | 4,441 | 68 (It 41, NK 25, HU 2) | 31 = 20 + 11 | 394 / 68 (17.3 %) | ✓ (Mambasa 15 in one day) |
| Wed 14 Oct | N-0153 | 9,277 | 4,478 | 65 (It 31, NK 28, HU 5, Tshopo 1) | 37 = 22 + 15 | 506 / 65 (12.8 %) | ✓ (Bunia provider strike noted) |
| Thu 15 Oct | N-0154 | 9,348 | 4,510 | 71 (It 41, NK 22, Tshopo 7, HU 1) | 32 = 18 + 14 | 462 / 71 (15.4 %) | ✓ (Mandima 21, Bafwasende 7) |
| Fri 16 Oct | N-0155 | 9,415 | 4,536 | 67 (It 44, NK 14, HU 7, **Nord-Ubangi 2**) | 26 = 18 + 8 | ~455 / 67 (~14.7 %; headline total omitted) | ✓ (eighth province; HZ 66/178; NK bed data not transmitted) |
| Sat 17 Oct | N-0156 | 9,455 | 4,561 | 40 (It 27, NK 9, HU 2, Tshopo 2) | 25 = 9 + 16 | 411 / 40 (**9.7 %**) | ✓ (lowest day since 21 Sep) |
| **Sun 18 Oct** | **N-0157** | **9,552** | **4,602** | **97 (NK 48, It 42, HU 7)** | 41 = 30 + 11 | 500 / 97 (19.4 %) | ✓ (Beni 18 of which 13 community deaths; Vuhovi 15; NK data completeness 71 %) — **anchor** |

"Δ check" = the change in the cumulative equals the SitRep's stated 24-hour count, nationally and per province. The one
exception is the −1 between N-0150 and N-0151, where the stated counts sum to 487 for week 42 but the cumulative rises by
**486**; the run works on the **cumulative basis (486 / 221)** because the forecasts are scored against the cumulative series
(`DATA_NOTE_MINUS_ONE` in the script). No "réconciliation", "validation", "mise à jour" or retrospective addition appears in
SitReps 150–157 (searched for reclass/reconcil/retroact/correction/nettoyage). Week 42 (12–18 Oct) = **486 cases / 221 deaths**;
on the seven days 135 of the 487 stated cases (27.7 %) were post-mortem confirmations and 135 of 221 deaths (61 %) were
community deaths. The day-of-week profile over weeks 37–42 (printed by the script) is flat (Sunday share 0.144 of cases) — the
97 is not a Sunday effect but a batch (Vuhovi 0, 0, 0, 1, 0, 0, 0 then 15).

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
| **2026-10-18 (wk42)** | **486** | **221** | **1.050** | **9,552** | **4,602** |

Weeks 30–37 are the corrected series from the previous runs' corrections registers. Weeks 38–42 are computed from the daily
table. The sd of the weekly log step over weeks 31–42 is **0.13** (0.129 population / 0.135 sample); the last four steps are
−0.21, +0.24, −0.05, +0.05. The INSP weekly table SE40 (4–10 Oct, a Sunday–Saturday window) prints 434 cases / 222 deaths against
477 / 213 the week before — the same series on a different week boundary.

### 2.3 Provincial structure

| province | cum 18 Oct (cases / deaths) | wk39 | wk40 | wk41 | **wk42** | CFR |
|---|---|---|---|---|---|---|
| Ituri | 6,960 / 3,217 (28/36 HZ) | 235 | 268 | 245 | **266** (40, 41, 31, 41, 44, 27, 42) | 46.2 % |
| Nord-Kivu | 2,084 / 1,176 (17/34) | 116 | 188 | 182 | **173** (27, 25, 28, 22, 14, 9, 48) | 56.4 % |
| Haut-Uélé | 415 / 177 (7/13) | 24 | 24 | 24 | **32** | 42.7 % |
| Tshopo | 73 / 25 (7/23) | 4 | 7 | 9 | 14 (Bafwasende 10) | 34.2 % |
| Bas-Uélé | 13 / 4 (4/11) | 3 | 0 | 3 | 0 | 30.8 % |
| Sud-Kivu | 3 / 1 | 0 | 0 | 0 | 0 | no case since 29 May |
| Sud-Ubangi | 2 / 1 | 1 | 0 | 0 | 0 | no case since 22 Sep; alert data "ND" all week |
| **Nord-Ubangi** | 2 / 1 (Wapinda) | 0 | 0 | 0 | 2 | first cases 16 Oct |

66 of 178 health zones affected (denominator grew by Nord-Ubangi's 11 zones). Week-42 zone deltas (wk41 in brackets):
Mandima 79 (82), Beni 66 (65), Bunia 63 (53), Rwampara 35 (18), Mambasa 31 (6; 15 on 13 Oct), Wamba 21 (12), Katwa 16 (28),
Vuhovi 16 (5; 15 on 18 Oct), Butembo 15 (17), Nizi 14 (27), Mangala 12 (5), Mabalako 12 (17), Oicha 10 (11), Bafwasende 10 (0),
Nia-Nia 4 (16), Pawa 4 (10), Mongbwalu 3 (5), Mutwanga 1 (7; the local MCZ counts 31 against INSP's 24), Kayna / Alimbongo 0 (0 / 1).
The last two weeks' provincial mix (the descriptive hotspot read used in §6) is Ituri 54 %, Nord-Kivu 37 %, Haut-Uélé 6 %,
Tshopo 2 %, others < 1 %. WHO AFRO's 21-day comparison (21 Sep–11 Oct vs 31 Aug–20 Sep): national −18.4 %, Ituri −19.7 %,
Nord-Kivu −17.5 %, Haut-Uélé −19.1 %, but Mandima +765 % (23 → 199), rises in Mambasa, Beni, Mabalako, Oicha. The Nord-Kivu
provincial coordination's own ledger (2,055 / 1,231 at 15 Oct; governor: 1,252 deaths at 17 Oct) runs ~2 % above the INSP
case table and ~6 % above its death table — the national series is the one forecast.

### 2.4 Operational indicators, week 42 (INSP N-0151…N-0157)

- **Laboratory**: 3,147 samples over the seven days (~450/day; week 41 ≈ 2,900), positivity 9.7–20.8 % (Nord-Kivu 4.9–19.4 %,
  Ituri 12.7–28.4 %). Biakato laboratory operational from 15 Oct (Mandima samples previously travelled > 100 km to Komanda);
  Gbadolite PCR installed for Nord-Ubangi.
- **Alerts**: 2,503–4,048 per day, 458–612 validated suspects/day, 95–100 % investigated (6–26 a day not investigated in
  Ituri); Sud-Ubangi "ND" on four of seven days; Sud-Kivu did not transmit on 13 Oct.
- **Contacts**: under follow-up 27,043 → 35,306 → 32,744; followed 79.5 → 77.6 → 81.8 → 78.0 → 79.2 → 79.1 → 80.0 → **76.9 %**
  (18 Oct); Ituri 69.9 % (16 and 18 Oct) with **Bunia 25–28 %** (906–1,004 of ~3,600); Nord-Kivu 72–84 % with ~1,700 contacts
  "jamais vus" (1,400–1,500 in Beni), Manguredjipa 0 of 215 (17 Oct); "no province reaches the 95 % threshold".
- **Community deaths**: 22–42 % of daily new confirmed cases are post-mortem confirmations (27.7 % over the week); 61 % of
  the week's confirmed deaths were community deaths (82 % on 11 Oct, 73 % on 18 Oct). Ituri EDS completion 58–83 %, 21–31 failed
  EDS/day, 16–24 % of bodies at alerted deaths not swabbed; Nord-Kivu 40–47 EDS carried over daily for lack of family consent,
  55–63 % of alerted deaths in non-dedicated facilities; resistance named in Katwa, Beni, Butembo, Kalunguta; IPC rings
  opened 32–77 % (Ituri), 6/16 (NK, 18 Oct).
- **Beds**: Ituri 33–41 % occupancy (429 hospitalised, 59 critical on 18 Oct; blood stock down to 6 bags on 17 Oct, 100 received
  18 Oct); **Nord-Kivu 84–89 %** of treatment beds (359/410 on 18 Oct), suspect beds 92–99 % (164/165 on 13–14 Oct), 91–140
  patients (20–30 %) managed outside CTE/CT, ambulances at 50 %, no bed data at all on 16 Oct, completeness 71 % on 18 Oct;
  CTE Musienene opened 16 Oct; Bas-Uélé still without a CTE (15–33 verified suspects un-isolated). National 937 in isolation
  (895 on 11 Oct). Recoveries 2,389 → 2,550.
- **Security / access**: body seized from the Red Cross EDS team at Bafwasende (14 Oct) and threats blocking the investigation
  of Tshopo's cases 65–70; seven confirmed patients lost to follow-up in Tshopo; decontamination teams assaulted in Butsili
  and Butanuka (Beni, 18 Oct); PoC Butuhe closed since 26 Sep, PoC Avakubi non-functional (ADF), PoC Mudzi Bala disrupted;
  ADF attacks in Mambasa 14–15 Oct (≥ 10 killed); Wamba sub-coordination moved; access refused to a church in Isiro; two
  Kanyabayonga health centres confined in AFC/M23 territory since 2 Oct.
- **Workforce**: Bunia providers on strike (14 Oct); Rwampara response staff 48-hour ultimatum (20 Oct); Nord-Kivu health
  unions' 14-day strike notice (expires ~29 Oct); Bas-Uélé PoC PK12 staff on strike; 72 of 97 implementing organisations barred
  pending accreditation (15 Oct) after Africa CDC's "> US$700 m unaccounted for"; MSF closes the 100-bed Elikya CTE in Bunia on
  31 Oct; 101 health workers infected in the last 21 days (SE40; cumulative 435, 32 deaths).
- **Vaccination** (research / frontline-worker use only): Ituri Ervebo stock-out resolved (5,900 doses, 12 Oct), 1,260
  vaccinated; Beni campaign launched 16 Oct (322 of 7,105 by 18 Oct); Haut-Uélé 589; Bas-Uélé 500 doses received 18 Oct. The
  Tumaini ring trial had **not** started by 18 Oct ("préparatifs"; CEPI "in the coming weeks"). **Nothing here bends the
  forecast.**

### 2.5 Response context, 11–21 Oct (what could move *reported* counts in the window)

- **Detection-suppressing** (argue for an artefact share in any dip and for lumpy catch-up later): the Nord-Kivu "Journée
  Stop Ebola" of Monday 19 Oct (all non-essential activity halted in Beni, Butembo, Oicha, Lubero, Kasindi; response teams
  exempt) and the one-week Nord-Kivu entry ban from Ituri; 72 partners barred pending accreditation; the Bunia strike, the
  Rwampara ultimatum and the Nord-Kivu unions' notice; Bafwasende's blocked investigations; Sud-Ubangi's "ND" days; Nord-Kivu's
  71 % data completeness; the Elikya closure (patients redistributed, not lost). These raise `P_SHOCK` to 0.15.
- **Detection-raising**: the Biakato laboratory (Mandima/Mambasa confirmations faster and more complete); Nizi +5 EDS teams;
  the Nord-Ubangi expert team and Gbadolite PCR; Kenya's and Nigeria's exports prompting regional and PoE testing. None is
  large enough to impose an ascertainment trend (§9.2).
- **Transmission-raising**: Nord-Kivu at 85–89 % bed occupancy with a fifth to a third of confirmed patients outside
  standardised structures; Beni (CFR 68 %, 1,400–1,500 contacts never seen), Vuhovi and Mabalako/Mangina (school clusters);
  Mutwanga at 31 confirmed with no CTE in Kasindi until ~29 Oct; Bunia at 26 % contact follow-up; Mandima still the top zone
  nationally; Bafwasende's seven lost patients; > 70 % of cases off contact lists.
- **Transmission-lowering / neutral**: Katwa, Nizi, Nia-Nia, Pawa, Mongbwalu falling; Kayna / Alimbongo silent all week; Tchomia
  21 days silent; Bas-Uélé no case this week; 15 affected zones with no case in 21 days (WHO AFRO SitRep 22); the Nord-Kivu
  movement restrictions (passenger caps, gatherings, burials ≤ 20) from 19 Oct, which act on transmission with a lag beyond +1.

---

## 3. Corrections register and evaluation of the previous run (2026-10-14)

**One correction, of one case.** The 2026-10-14 anchor (9,066 / 4,381, taken from the Ministry's 13 Oct figure) is confirmed by
INSP N-0150 as the 11 Oct SitRep (88 / 45), as that run's arithmetic argued; its alternative reading (a 12 Oct figure) is
ruled out. N-0150's headline box prints 9,065, and N-0151 carries 9,065 forward, so the cumulative series is one case lower
than the sum of the stated daily counts from 12 Oct on. No other revision: every daily delta 151 → 157 reconciles, and ECDC
(20 Oct) and US CDC (20 Oct) reproduce N-0157 digit for digit.

**Scoring the 2026-10-14 forecast against week 42 (realised 486 / 221; anchor 9,552 / 4,602):**

| | forecast median | realised | ratio | 50 % band | 90 % band |
|---|---|---|---|---|---|
| +1 new cases | 470 | 486 | **1.034** | 413–533 (inside) | 339–644 (inside) |
| +1 new deaths | 219 | 221 | **1.009** | 191–251 (inside) | 155–305 (inside) |
| +1 cumulative cases | 9,536 | 9,552 | — | 9,479–9,599 (inside) | 9,405–9,710 (inside) |
| +1 cumulative deaths | 4,600 | 4,602 | — | 4,572–4,632 (inside) | 4,536–4,686 (inside) |
| turning point, cases +1 | continued 0.57 / peak 0.22 / reacc 0.21 | r = log(486/470.2) = +0.033 → `continued_trend` (plateau persists) | | | |
| turning point, deaths +1 | continued 0.53 / peak 0.31 / reacc 0.16 | r = log(221/230.3) = −0.041 → `continued_trend` | | | |
| spillover +1 | ANY imported 0.233, Uganda 0.185 | no neighbour reported a confirmed case by the cutoff (Kenya and Nigeria are not neighbours) | | | |

That run's central read — a volatile plateau around ~470 cases/week with the growth prior near zero and the long-run
attractor at zero — was realised almost exactly, for the second week running; the widened noise it kept (`NB_SIZE_CASES` 80,
`P_SHOCK` 0.12) covered the 40 / 97 weekend pair without strain. The published model's one-week forecast for 11–17 Oct (made
10 Oct: median 612, 90 % 421–864) overshot the realised 477 for that Sunday–Saturday window (ratio 0.78), its fourth
consecutive overshoot of the confirmed-case stream; its death forecast (259, 90 % 193–338) against the realised 225 was inside
the 30 % interval.

**What changes as a result** (§4.1): (i) the plateau regime and the level blend are kept; (ii) the growth-prior window is
widened to the whole plateau (`TREND_WEEKS` 4 → 5), because a four-week window now starts on the strike-depressed week 39
and reads its rebound as growth (+0.066/week), whereas the five-week slope is +0.024 and the three-week slope −0.001;
(iii) `P_SHOCK` rises 0.12 → 0.15 for the named one-off events in the +1/+2 windows (§2.5); (iv) `G_LONGRUN` stays 0 (the
published model's data cut has not moved); (v) the spillover base rate now carries three realised export events and the
destination shares move toward "other" (§6).

### Track record at +1, weekly-new cases, now twelve runs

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
| **wk42** | **486** | **470** | **1.03** |

Geometric-mean realised/forecast **0.966**, log-sd **0.205** (was 0.960 / 0.204). The 90 % bands have contained 11/12 at +1 and
the 50 % bands 8/12. The empirical log-sd implies a 90 % half-width of 1.645 × 0.205 = 0.34 in log space; this run's
model-based +1 band is ×0.72–1.38 of the median (log half-width ≈ 0.33), i.e. matched to the empirical error, not tighter.
Directionally, the no-change null has beaten six of twelve calls; the two "no change" forecasts of the series (runs 10-07 and
10-14) are its two most accurate.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = 0.7 × 486 + 0.3 × 463 = **479.1** (`LEVEL_WEIGHTS = (0.7, 0.3)`); `level_deaths` = 0.7 × 221 +
   0.3 × 233 = 224.6. Judgment call: "now" is a blend rather than the latest week because week 42 closes with a 40 / 97
   Saturday–Sunday pair (a batch, §2.1); the last three weeks' mean (479) coincides with the blend, the Monday–Friday run-rate
   of week 42 (70/day = 490/week) sits just above it.
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × OLS slope of log(weekly cases) over the last TREND_WEEKS = 5
   weeks` = 0.5 × (+0.0235) = **+0.012**. The OLS slope over (475, 383, 487, 463, 486) is the named replacement for the four-week
   slope (+0.066/week), which starts on the strike-depressed week 39 and reads its rebound as a trend, and for the two-week
   end-point slope (−0.001). The rule written into the script: the trend window is the current regime, never shorter than the
   regime's lowest point plus its rebound (the script prints all three slopes).
   - `SHRINK_TREND = 0.5`: the no-change null has beaten six of twelve directional calls.
   - `G0_SD = 0.13`: the sd of the weekly log step over weeks 31–42 is 0.13–0.14; the OLS slope averages five weeks.
   - `PHI = 0.70`, `G_LONGRUN = 0.0` (unchanged): the published model (data cut 10 Oct) has Rt 1.05–1.20 (30 %) and 0.83–1.52
     (90 %), growth −0.013 to +0.035 per day (90 %), P(R > 1) 48 % in Ituri (54 % of cases), 80 % in Nord-Kivu (37 %), 41 % in
     Haut-Uélé; WHO AFRO reads "no sustained downward trajectory"; the 21-day comparison is −18 %; WHO's Regional Director
     reads pockets going down and geography spreading out. Neither direction earns the long run, so the attractor is zero.
   - `G_INNOV_SD = 0.10`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic median path is g = +0.008, +0.006, +0.004, +0.003 → cumulative factors 1.008, 1.014, 1.018, 1.021 →
   **483, 486, 488, 489** expected cases; the simulated medians (480, 482, 484, 484) sit 0.5–1 % below it because the
   negative-binomial and shock mixtures are right-skewed around the mean.
3. **Observation noise.** Reported weekly counts are negative-binomial around the path mean with `NB_SIZE_CASES = 80`
   (CV ≈ 0.11 at 480/week; daily counts ranged 40–97 this week and 58–88 last week) and a **reporting-shock mixture**:
   with probability `P_SHOCK = 0.15` (was 0.12) a week's reported count is multiplied by `exp(N(0, SHOCK_SD = 0.22))` — the
   22 Jul WHO batch, the 22 Aug incomplete day, the 26 Sep Mandima dump, the unpublished 3 Oct day (102), the 40 / 97 pair of
   17–18 Oct and the −1 silent loss are the precedents, and the +1/+2 windows carry the named one-off events of §2.5
   (Stop Ebola day, the Ituri–Nord-Kivu closure, barred partners, strikes; the Biakato laboratory and the Elikya closure on
   the other side). The shock is symmetric: the suppressing and raising events are of similar size and neither is certain.
4. **Deaths.** Reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`, negative-binomial
   with `NB_SIZE_DEATHS = 60`, where `dcr` is logit-normal around `DCR_MEAN = 0.479` (the last four weeks' deaths divided by
   the same lagged mix: 0.462, 0.497, 0.494, 0.462) with `DCR_SD_LOGIT = 0.12` and no drift (`DCR_DRIFT_PER_WEEK = 0`).
   `DCR_LAG_WEIGHT = 0.35` because roughly a third of a week's confirmed deaths are deaths in care of cases confirmed
   earlier (community deaths, 61 % of the total, are confirmed and counted as cases on the same day). No drift: Nord-Kivu
   (CFR 56 %) holding ~37 % of new cases pushes the ratio up, the community-death share easing (67 % → 61 %) pushes it
   down; the published model's delay-corrected confirmed CFR is 46.5 %.
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution, i.e. the bounds of
the central q % interval; `median` is the 0.5 quantile. Counts are rounded to integers after quantile extraction and the
ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 | 345 | 421 | **480** | 547 | 664 |
| cases | new | +2 | 297 | 397 | **482** | 584 | 777 |
| cases | new | +3 | 255 | 373 | **484** | 623 | 910 |
| cases | new | +4 | 220 | 352 | **484** | 666 | 1,053 |
| cases | cumulative | +1 | 9,897 | 9,973 | **10,032** | 10,099 | 10,216 |
| cases | cumulative | +2 | 10,232 | 10,389 | **10,519** | 10,670 | 10,941 |
| cases | cumulative | +3 | 10,517 | 10,779 | **11,008** | 11,282 | 11,797 |
| cases | cumulative | +4 | 10,768 | 11,151 | **11,500** | 11,937 | 12,806 |
| deaths | new | +1 | 163 | 200 | **229** | 264 | 320 |
| deaths | new | +2 | 143 | 190 | **229** | 278 | 366 |
| deaths | new | +3 | 125 | 179 | **230** | 295 | 422 |
| deaths | new | +4 | 108 | 170 | **231** | 313 | 486 |
| deaths | cumulative | +1 | 4,765 | 4,802 | **4,831** | 4,866 | 4,922 |
| deaths | cumulative | +2 | 4,933 | 5,005 | **5,064** | 5,132 | 5,251 |
| deaths | cumulative | +3 | 5,080 | 5,198 | **5,298** | 5,418 | 5,636 |
| deaths | cumulative | +4 | 5,207 | 5,380 | **5,535** | 5,723 | 6,091 |

(The CSV carries all nineteen quantile columns; the five shown are the ones a reader checks first.)

**Why this path.** Five weeks of oscillation between 383 and 487 around a mean of ~459, the last three within 487 ± 12; a
Monday–Friday run-rate (490/week) at the level and a weekend pair (40 / 97) that nets to it; positivity swinging 10–21 % on
flat volume; Rt straddling 1 in the published model with Ituri (54 %, R 0.93–1.07) flat and Nord-Kivu (37 %, R 1.12–1.34)
pulling up but capacity-bound; and the field reads — "no sustained downward trajectory" (WHO AFRO), "spreading out" (WHO RD),
"third straight week" of increase (Bloomberg, which counts 383 → 487 → 463 → 487 as three rises) — which this run treats as
describing a plateau with widening geography. Against the published model's one-week median of 612 (90 % 421–864, made
10 Oct): that stream has overshot the realised Sunday–Saturday count four weeks running (ratios 0.60, 0.77, 1.07, 0.78) and its
pooled bias is +0.38, so its central value is not adopted; its Rt interval is what sets `G_LONGRUN`. The four-week increment
median is **1,948** cases (90 % 1,216–3,254) against the flat-at-479 null of 1,916 and the previous run's 1,905.

**Interval width across horizons.** The 90 % band on new cases is ×0.72–1.38 of the median at +1 and ×0.45–2.18 at +4:
the growth-rate random walk compounds (the sd of the cumulative log-growth grows roughly as √k × 0.10 on top of the g₀
uncertainty of 0.13), while the observation-noise share of the width is roughly constant. For cumulative counts the
*relative* width narrows with the anchor in the denominator (9,897–10,216 at +1 is ±1.6 %; 10,768–12,806 at +4 is ±9 %)
even as the absolute width grows, because the anchor is observed this week (no imputation ambiguity). The bands are
near-symmetric in log space; no skew is imposed beyond the mixtures' own.

**Reported death-to-case relationship.** The implied cumulative CFR drifts 48.2 % → 48.1 % (5,535 / 11,500 at +4): the
weekly death/case ratio path (0.48) is held flat, inside the observed range 0.46–0.50 of the last four weeks.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases**: 475 → 383 → 487 → 463 → 486; log steps −0.22, +0.24, −0.05, +0.05; five-week OLS slope **+0.024/week**
  (four-week +0.066, three-week −0.001, two-week end-point −0.001); the published model's growth rate at 10 Oct is +0.003 to
  +0.014 per day (30 % CrI; 90 % −0.013 to +0.035), Rt 1.05–1.20 (30 %), doubling time 50–200 days at the 30 % level.
  Positivity 9.7–20.8 % on ~450 samples/day, alerts 2,500–4,000/day, validated suspects 458–612/day. **Current regime:
  plateau** (volatile, 383–640 for twelve weeks; the last three weeks the flattest of the outbreak).
- **New deaths**: 222 → 192 → 224 → 233 → 221; log steps −0.15, +0.15, +0.04, −0.05; five-week OLS slope +0.018/week; the death
  series lags cases by roughly a week (35 % of a week's deaths are in-care deaths of earlier-confirmed cases) and is noisier
  (daily 25–45 this week). **Current regime: plateau.**

`TP_CURRENT_REGIME = "plateau"` for both metrics.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 simulated paths of the *new* reported series (never the cumulative) and
assigns the path at each horizon to exactly one regime by the **net log change at the end of +k relative to now**,
`r_k = log(new_+k / level_now)` with `level_now` = 479.1 (cases) / 224.6 (deaths):

| regime | rule (plateau regime) | reading |
|---|---|---|
| `reacceleration` | `r_k > +TP_PLATEAU_BAND` (= +0.15, i.e. > 557 cases / > 261 deaths) | net upward: the week ends materially above today's level |
| `peak_decline` | `r_k < −0.15` (< 412 cases / < 193 deaths) | net downward: the plateau breaks into a decline |
| `plateau` | `|r_k| ≤ 0.15` **and** an intermediate week left ±`TP_EXCURSION_BAND` (= ±0.30, i.e. < 355 or > 647 cases) | up-then-down / down-then-up: a substantial excursion that nets to zero |
| `continued_trend` | `|r_k| ≤ 0.15` with no such excursion | the plateau simply persists |

`any_substantial_change = reacceleration + plateau + peak_decline`; `continued_trend = 1 − any_substantial_change`.
Components are rounded to two decimals first and the aggregates are formed from the rounded components, so the identities
hold exactly in the CSV. `TP_PLATEAU_BAND = 0.15` is tied, as in every previous run, to the reported series' own one-step
noise (sd of the weekly log step 0.13–0.14); `TP_EXCURSION_BAND = 0.30` is two noise sds (week 40's own step was +0.24 and did
not count as an excursion under this rule). At +1 there is no intermediate week, so `plateau` is 0 by construction and every
inside-band path is `continued_trend`. Probabilities are point-in-time (the classification is re-done at each horizon), so
they need not be monotone in k.

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.56 | 0.44 | 0.00 | 0.22 | 0.22 |
| cases | +2 | 0.36 | 0.64 | 0.03 | 0.30 | 0.31 |
| cases | +3 | 0.24 | 0.76 | 0.06 | 0.34 | 0.36 |
| cases | +4 | 0.17 | 0.83 | 0.08 | 0.37 | 0.38 |
| deaths | +1 | 0.53 | 0.47 | 0.00 | 0.20 | 0.27 |
| deaths | +2 | 0.36 | 0.64 | 0.04 | 0.27 | 0.33 |
| deaths | +3 | 0.23 | 0.77 | 0.08 | 0.32 | 0.37 |
| deaths | +4 | 0.15 | 0.85 | 0.11 | 0.35 | 0.39 |

**Reading.** At +1 the median path (480) sits on the level, so the ±15 % band (412–557) holds 0.56 of the paths and the two
tails split the rest exactly evenly (0.22 / 0.22): one more week of this series is as likely to break the plateau
downward (a Stop-Ebola-day dip, the Ituri–Nord-Kivu closure, Katwa/Nizi/Nia-Nia fading, a Bunia or Rwampara stoppage) as
upward (Beni/Vuhovi/Mangina, a Mandima batch now confirmed locally at Biakato, a Sunday like the last one). By +4 the
compounding random walk has carried 0.75 of the paths out of the band in one direction or the other (0.37 / 0.38), `plateau`
(excursion-and-return) reaches 0.08, and `continued_trend` falls to 0.17 — the arithmetic statement that a five-week-old
plateau in a series with 13 % weekly noise is not expected to still look like one four weeks on. Deaths show more
`reacceleration` at +1 (0.27 vs 0.20 `peak_decline`) because the death level (224.6) sits below the +1 death median (229): the
lagged ratio uses the four-week mean 0.479, above week 42's own 0.462, so the +1 death week is centred 2 % over the level;
the smaller NB size (60) adds spread. Last run the same asymmetry ran the other way (deaths `peak_decline` 0.31) because
week 41's ratio was above its four-week mean.

**Against last run**: `any_substantial_change` for cases moves 0.43/0.63/0.74/0.82 → **0.44/0.64/0.76/0.83**; the only
material change is the higher `P_SHOCK` (0.15), which adds ~0.01 to each tail at every horizon. The tails stay symmetric.

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every Numbers path, a weekly importation hazard per neighbour and integrates it:

- **Base rate** `base = (SPILL_PRIOR_EVENTS + SPILL_OBS_EVENTS) / (SPILL_PRIOR_CASES + SPILL_OBS_CASES)` = (2 + 2.6) /
  (3,470 + 7,250) = **4.29 × 10⁻⁴ export events per DRC confirmed case** (was 3.60 × 10⁻⁴) — a Gamma-Poisson posterior mean.
  Prior: the Kivu 2018–20 outbreak produced two export events to Uganda in 3,470 cases. Likelihood: this outbreak has produced
  **2.6 weighted events** over the ~7,250 confirmed cases since Uganda's last import (16 Jul; cumulative ~2,300 then → 9,552
  now): the Kenyan resident of DRC (Beni → Kampala 2 Oct → Nairobi 3 Oct, confirmed 6 Oct, now the index of a nine-case
  Kenyan cluster; weight 1.0); the **Nigerian traveller confirmed in Abuja on 20 Oct** (onset 7 Oct, four days after arriving
  from Uganda; Uganda's MoH: she "travelled to eastern DRC for business" and transited Uganda asymptomatic; Nigeria's
  minister: "likely … picked up in Uganda"; WHO AFRO: source "under investigation"; weight 0.9 — a DRC acquisition is the
  reading of every agency that places her in DRC, but it is not established); and the confirmed Mutwanga patient who crossed
  into Uganda and died there (Mutwanga chief medical officer, 12 Oct; weight 0.7 because at the cutoff no Ugandan source has
  confirmed or denied it and US CDC still lists Uganda at 20 + 1). Uganda's own May–July episode (15 imported + 5 locally
  acquired confirmed cases, outbreak declared over 27 Aug) is *not* counted in the likelihood because it was concurrent with
  the DRC declaration (day-0 seeding, not month-5 export); it is what defines Uganda's destination share and onward-transmission
  probability.
- **Current weekly hazard** `H_i,now = base × level_cases × SPILL_DEST_SHARE_i`, so Uganda's is 4.29e-4 × 479.1 × 0.50 =
  **0.103/week** (a 33.7 % four-week cumulative probability on a flat DRC path before the realised exposures; last run
  0.098/week). On each path the hazard scales with the simulated national weekly cases (`new_c / level_cases`); the provincial
  mix is held at its current value (both big provinces are inside the plateau; the descriptive border shares are Uganda 0.63,
  Rwanda 0.13, South Sudan 0.10, Tanzania 0.03, Zambia 0.02, Burundi 0.02, Angola 0.02, CAR 0.01, RoC 0.003 — see
  `BORDER_PROVINCES`, to which Nord-Ubangi was added fronting CAR and RoC).
- **Destination shares** (`SPILL_DEST_SHARE`, sum to 1 over the nine neighbours plus "other"):

| destination | share (was) | rests on |
|---|---|---|
| Uganda | 0.50 (0.58) | the only neighbour with realised precedent (2019 ×2; 2026 ×15 imports) and the transit country of both October exports; Mutwanga HZ at 31 confirmed (9 in Kasindi town, 20 Oct), no CTE in Kasindi until the Bulongo CTE opens (~29 Oct); two Ugandan drivers back from DRC isolated at Bwera (15 Oct); shaded by Kasindi/Mpondwe cargo-only since late May with no reopening, PoE screening and entry bans — which did not stop two transits. **Down** because both realised October exports were confirmed outside the neighbour set: of 3.6 weighted events ever observed, 2.7 were confirmed in Uganda and 1.9 elsewhere, and the 2026 pattern (air onward travel after a Uganda transit) weighs more for the current window |
| other | 0.15 (0.06) | Kenya-type and Nigeria-type air exports and medevacs: two realised events in three weeks |
| South Sudan | 0.09 (0.10) | Dungu (Haut-Uélé) 1 case, silent since; Wamba and Isiro rising (+21, +6 this week); South Sudan on "highest state of alert", readiness 65 %, simulation exercise 19–23 Oct, no alert reported |
| Central African Republic | 0.07 (0.055) | **Nord-Ubangi (Wapinda, 2 cases, 16 Oct) is the eighth province and fronts CAR directly**; Dakwa (Bas-Uélé) silent this week; "l'épidémie d'Ebola aux portes de la Centrafrique" (16 Oct); Priority 1B |
| Rwanda | 0.065 (0.07) | Goma–Gisenyi very high volume but restricted (30-day entry ban live; new unofficial overnight restrictions since 10 Oct); Goma no case in October; Kayna / Alimbongo silent all week; AFC/M23 confinement around Kanyabayonga |
| Republic of the Congo | 0.04 (0.04) | Ubangi river corridor from Sud-Ubangi (silent) and now Nord-Ubangi; Beach Ngobila screening showcased 18 Oct; Priority 1B |
| Burundi | 0.035 (0.04) | Sud-Kivu silent since 29 May; Priority 1B; no October item |
| Tanzania | 0.025 (0.025) | Priority 2; Travel Advisory 18 widened screening to all arrivals (17 Oct) |
| Zambia | 0.0125 (0.015) | Priority 2; four alerts Jul–Sep all negative; no affected province within 1,000 km |
| Angola | 0.0125 (0.015) | Priority 2; distant |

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
  - Kampala transit of the Kenya index (2–3 Oct): residual chain probability **0.015** (was 0.02), timing (0.80, 1, 1, 1): Uganda
    announced no contact or case by 20 Oct; 5 of the index's 128 contacts are outside Kenya; the 21-day window closes 23–24 Oct.
  - **Nigeria transit (new)**: the Abuja case transited Uganda asymptomatic in early October; an asymptomatic transit transmits
    nothing, so the exposure is the alternative reading that she was infected *in* Uganda (an undetected Ugandan chain):
    P(infected in Uganda) ~0.10 × P(that chain yields a Uganda-confirmed case by +4) ~0.35 = **0.035**, timing (0.35, 0.70, 0.90,
    1.00) because Uganda is "awaiting her itinerary" before tracing.
  - Kasindi escapee: import component (Uganda publishing the case) **0.05** (was 0.10), timing (0.55, 0.85, 1, 1); local
    component (secondary cases from an unsafe burial ~10 Oct; incubation mean 6.3 d, sd 3.5 d, plus 3–5 d to confirmation)
    **0.06** (was 0.10), timing (0.50, 0.85, 1, 1): one more week has passed with no Ugandan confirmation.

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.196 / 0.329 / 0.419 / 0.482 | 0.065 / 0.130 / 0.172 / 0.201 |
| South Sudan | 0.019 / 0.038 / 0.057 / 0.076 | 0.003 / 0.011 / 0.020 / 0.029 |
| Central African Republic | 0.015 / 0.029 / 0.044 / 0.060 | 0.002 / 0.009 / 0.016 / 0.022 |
| Rwanda | 0.014 / 0.027 / 0.041 / 0.056 | 0.001 / 0.005 / 0.008 / 0.012 |
| Republic of the Congo | 0.008 / 0.017 / 0.026 / 0.035 | 0.001 / 0.005 / 0.008 / 0.011 |
| Burundi | 0.007 / 0.015 / 0.022 / 0.030 | 0.001 / 0.004 / 0.007 / 0.010 |
| Tanzania | 0.005 / 0.011 / 0.016 / 0.022 | 0.001 / 0.002 / 0.004 / 0.006 |
| Zambia | 0.003 / 0.005 / 0.008 / 0.011 | 0.000 / 0.001 / 0.002 / 0.003 |
| Angola | 0.003 / 0.005 / 0.008 / 0.011 | 0.000 / 0.001 / 0.002 / 0.003 |
| **ANY_NEIGHBOUR** | **0.252 / 0.421 / 0.534 / 0.613** | **0.074 / 0.163 / 0.226 / 0.274** |

**How the DRC trajectory enters each neighbour's number.** Every hazard is proportional to the simulated national weekly
cases on that path, so the flat central path leaves the four-week cumulative hazard at its current-level value and the
`reacceleration` tail (0.22–0.38 of paths) is where most of the importation mass sits; the `peak_decline` tail lowers it.
Uganda and Rwanda are driven by Nord-Kivu + Ituri (Beni, Vuhovi, Mutwanga/Kasindi on the Uganda side; Kayna silent on the
Rwanda side); South Sudan by Haut-Uélé (Wamba, Isiro) and northern Ituri; CAR and RoC by Nord-Ubangi, Bas-Uélé and
Sud-Ubangi. Uganda's numbers decompose as: base hazard 0.103/week (0.098 at +1 → 0.337 at +4 on a flat path) ⊕ Kasindi
import 0.03 → 0.05 ⊕ Kasindi local 0.03 → 0.06 ⊕ Nigeria-transit residual 0.01 → 0.035 ⊕ Kampala residual 0.012 → 0.015.

**What moved versus last run.** Uganda's `imported_case` is almost unchanged (0.185/0.317/0.409/0.474 → **0.196/0.329/0.419/
0.482**): the higher base rate (+19 %) is offset by the lower destination share (−14 %), the Kasindi exposures fade with
another silent week, and the Nigeria-transit residual is new. `ANY_NEIGHBOUR` imported_case at +4 is 0.61 (last run 0.59); CAR
rises 0.039 → 0.060 on Nord-Ubangi; every other neighbour is within ±0.01 of last run. **Drivers not assessed**: any Ugandan
statement on the Kasindi death (none exists); Uganda-side contact numbers for any of the three exposures; the Nigerian
patient's itinerary (where in Uganda, how long); IOM flow monitoring after week 37; any neighbour alert-tested counts for
October (Zambia's Q3 four is the only published figure); per-country readiness scores (only the Priority 1A/1B/2 tiers are
published).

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
| epiforecasts `p_drc` (confirmed-pipeline ascertainment) | 0.56 | 0.50 | 30 % CrI 0.51–0.62, 90 % 0.37–0.82; cumulative infections 18,406–21,567 (30 %) vs 8,978 confirmed at the 10 Oct cut (dev build 16 Oct, data cut unchanged) |
| epiforecasts onset-triangle ascertainment | 0.37 | 0.55 | "modelled onset ascertainment (median)" 30 % 0.340–0.402, 90 % 0.251–0.527 |
| MoH "confirmed = one third of all cases" | 0.35 | 0.60 | AP, 13 Oct: officials say "the confirmed cases account for only a third of all cases"; no newer statement |
| chain visibility | 0.38 (was 0.40) | 0.60 | Africa CDC (6 / 11 Oct): "> 70 % of new cases … not previously listed as contacts"; national contact follow-up fell to 76.9 % (18 Oct), Ituri 69.9 %, **Bunia 26 %**; 1,727 Nord-Kivu contacts never seen (1,495 in Beni), Manguredjipa 0 of 215; 28 % of week 42's cases confirmed post mortem |
| alert cascade | 0.55 | 0.50 | MMWR 75(35): laboratory testing for 72 % of validated alerts × ~0.75 share of true cases that raise an alert; 6–26 validated suspects a day not investigated in Ituri; Biakato laboratory (15 Oct) offsets Bafwasende's blocked investigations |
| CFR coherence | 0.62 | 0.50 | observed confirmed CFR 48.2 %, delay-corrected 46.5 % (epiforecasts), the model's structural CFR 0.46–0.51 (30 %) vs the HCW cohort 28 % and historical BDBV 30–50 %; given death reporting ~0.8, a true CFR of 35–45 % implies rr_c ≈ 0.6–0.75 |

**Deaths** (`UR_SIGNALS_DEATHS`):

| signal | implied rr | logit sd | rests on |
|---|---|---|---|
| epiforecasts `death_ascertainment` | 0.895 | 0.45 | 30 % 0.880–0.914, 90 % 0.799–0.950 |
| community-death capture | 0.70 | 0.50 | 61–71 % of confirmed deaths are community deaths (DON 619: 264 of 372; INSP week 42: 135 of 221); Ituri 16–24 % of bodies at alerted deaths not swabbed, 21–31 EDS failures/day, EDS completion 58–83 %; Nord-Kivu 40–47 EDS carried over daily, 55–63 % of alerted deaths in non-dedicated facilities; the Nord-Kivu governor's ledger (1,252 deaths at 17 Oct) runs 6 % above the INSP table (1,176 at 18 Oct); an unswabbed or un-alerted community death is never counted (DRC reports zero probable deaths) |
| CFR coherence | 0.68 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ≈ 0.5 and true CFR 35–45 % |

Signals that could **not** be assessed: any serosurvey; health-service utilisation after June (Bas-Uélé's HGR Ganga
utilisation fell 29.5 % → 20.3 % June → September, a care-avoidance signal with no national counterpart); the share of
suspected cases never tested after August (INSP prints validated suspects and investigations but not tests per suspect);
deaths still pending among recent cases (handled by the lag mix in Numbers, not here); the Ituri "à ventiler" 493 CTE deaths
(allocated to the province, so not an undercount nationally).

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.325 | 0.418 | **0.488** | 0.556 | 0.652 |
| cases | underreporting_rate | 0.348 | 0.444 | **0.512** | 0.582 | 0.675 |
| cases | underreporting_factor | 1.53 | 1.80 | **2.05** | 2.39 | 3.08 |
| deaths | reporting_rate | 0.650 | 0.743 | **0.797** | 0.843 | 0.893 |
| deaths | underreporting_rate | 0.107 | 0.157 | **0.203** | 0.257 | 0.350 |
| deaths | underreporting_factor | 1.12 | 1.19 | **1.26** | 1.35 | 1.54 |

Posterior logit mean/sd: cases −0.053 / 0.41; deaths +1.37 / 0.46 (computed from the signal table above; the script's
`reporting_rate_draws` returns them).

**Reading and reconciliation.** The case rate is essentially unchanged from last run (0.490 → 0.488): the only signal that
moved is chain visibility (0.40 → 0.38) on the fall in contact follow-up and Bunia's 26 %, and the published model's
ascertainment is unchanged because its data cut is. Death reporting is unchanged (0.80). Implied true burden at the anchor:
9,552 / 0.488 ≈ **19,600 infections** (inside the model's 30 % CrI 18,406–21,567 at the 10 Oct cut, scaled) and 4,602 / 0.797 ≈
**5,770 deaths**, an **implied true CFR of 29 %** — at the low end of the historical BDBV range (30 % in 2007, 50 % in 2012) and
consistent with the health-worker cohort's 28 %. The tension with the model's structural CFR (0.46–0.51) persists: that
estimate would want either a higher case rate or a lower death rate than this pair; the pair adopted is the precision-weighted
compromise, and the CFR-coherence signals are what pull it toward the model.

---

## 8. Late reporting (recent-week backfill, cohort = week 42 by onset / by date of death)

### 8.1 Method

`simulate_late` draws, for each of 40,000 scenarios, a delay distribution and simulates a cohort of 400 *eventually
reported* events whose occurrence dates are uniform over the seven days of the week; it then computes the share reported
by the week's end and by 7, 14, 21, 28 days after it. `unreported_this_week` = 1 − share reported by day 0;
`late_report_fraction_+k` = share arriving during week +k; `still_unreported_+k` = share not yet reported at the end of week
+k. On every scenario `unreported_this_week = Σ late_+k + still_+4` and `still_+k = unreported_this_week − Σ_{j≤k} late_+j`
hold exactly; the CSV quantiles are taken across scenarios, so the identities hold only approximately for the medians (the
script prints the gap: +0.008 for cases, +0.004 for deaths). Never-reported cases are excluded by construction — they belong
to §7.

Delay for **cases** (onset → confirmed report), all named parameters, **unchanged from last run** because the published model's
delay estimates have not moved (same data cut):

- Fast component: Gamma with mean `LR_CASE_DELAY_MEAN = 7.3` days (scenario-varied by `exp(N(0, 0.15))`) and shape
  `LR_CASE_DELAY_SHAPE = 2.2`. Rests on the published model's decomposition: onset-to-report Gamma shape 0.92–1.09 × scale
  2.04–2.78 (mean ≈ 2.4 days) plus report-to-laboratory-receipt ≈ 5 days — total ≈ 7.5 — and, directly, its **"share of
  eventual reports within 7 days of onset" = 0.526–0.542 (30 % CrI; 90 % 0.501–0.565)**, which the mixture below reproduces
  (~0.53). The Biakato laboratory (15 Oct) shortens Mandima's path, but it is one zone and the model has not yet seen it.
- Backlog component: with scenario probability `LR_CASE_BACKLOG_P = 0.08` (varied ×`exp(N(0, 0.5))`) the delay is instead
  Gamma(2, mean `LR_CASE_BACKLOG_MEAN = 21` days): retrospective investigation of community clusters and data harmonisation
  (ECDC: data "under continuous review and harmonisation"; Bafwasende's six lost patients and blocked investigations;
  Nord-Ubangi's new chain; Nord-Kivu's 71 % data completeness; the 40 / 97 weekend pair). Late confirmations enter the INSP
  series as *new* cases on the entry date, so they never revise the truncated week — the right-truncation is invisible on the
  report-date basis and must be read on the onset basis, which is what this block does.

Delay for **deaths** (death → confirmed-death report): fast Gamma mean `LR_DEATH_DELAY_MEAN = 3.3` (×`exp(N(0, 0.20))`),
shape 1.6; backlog p = 0.07, mean 18 days. In-care deaths of confirmed cases (~39 % of deaths this week) are reported the
next day; community deaths are confirmed by post-mortem swab in 1–4 days, with the EDS tables' carried-over alerts (Ituri
21–31 failures/day, Nord-Kivu 40–47 carried over daily) as the visible queue. Deaths are therefore **faster** than cases: a death
is an event with a swab, an onset is a date recalled at investigation.

Signals not assessed: INSP's onset-basis curve carries no cumulative *n*, so the level of the onset triangle cannot be
measured from the primary source; the 14/21/28-day shares are not published by the model (only the 7-day share), so the
tail shape is this run's; the Stop-Ebola day (19 Oct) falls inside the +1 week and could shift a day's confirmations into
+1's later days without changing the cohort's eventual total.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.682 | 0.738 | **0.772** | 0.805 | 0.845 |
| cases | late_report_fraction | +1 | 0.425 | 0.465 | **0.490** | 0.513 | 0.545 |
| cases | late_report_fraction | +2 | 0.118 | 0.158 | **0.188** | 0.215 | 0.253 |
| cases | late_report_fraction | +3 | 0.022 | 0.037 | **0.052** | 0.070 | 0.097 |
| cases | late_report_fraction | +4 | 0.005 | 0.012 | **0.017** | 0.025 | 0.040 |
| cases | still_unreported_fraction | +1 | 0.170 | 0.230 | **0.277** | 0.328 | 0.402 |
| cases | still_unreported_fraction | +2 | 0.042 | 0.068 | **0.090** | 0.118 | 0.165 |
| cases | still_unreported_fraction | +3 | 0.012 | 0.025 | **0.035** | 0.050 | 0.078 |
| cases | still_unreported_fraction | +4 | 0.005 | 0.012 | **0.017** | 0.027 | 0.042 |
| deaths | unreported_this_week | 0 | 0.365 | 0.432 | **0.480** | 0.530 | 0.600 |
| deaths | late_report_fraction | +1 | 0.310 | 0.363 | **0.398** | 0.430 | 0.470 |
| deaths | late_report_fraction | +2 | 0.017 | 0.032 | **0.045** | 0.065 | 0.095 |
| deaths | late_report_fraction | +3 | 0.003 | 0.010 | **0.015** | 0.022 | 0.035 |
| deaths | late_report_fraction | +4 | 0.000 | 0.005 | **0.008** | 0.012 | 0.022 |
| deaths | still_unreported_fraction | +1 | 0.035 | 0.057 | **0.080** | 0.108 | 0.157 |
| deaths | still_unreported_fraction | +2 | 0.010 | 0.022 | **0.032** | 0.045 | 0.075 |
| deaths | still_unreported_fraction | +3 | 0.005 | 0.010 | **0.017** | 0.025 | 0.042 |
| deaths | still_unreported_fraction | +4 | 0.002 | 0.005 | **0.010** | 0.015 | 0.025 |

**Reading.** Three-quarters of the week-42 onset cohort's eventual confirmed reports had not been made by Sunday 18 Oct —
because with a mean onset-to-confirmation delay of ~7 days an onset on the Thursday of the week has a one-in-four chance
of being confirmed by Sunday and an onset on the Sunday almost none. Half the cohort arrives during the +1 week, another
19 % in +2; 1.7 % arrives after four weeks (the backlog component). Deaths are far less truncated (48 % unreported at week
end, 8 % after one more week). The right-truncation magnitude is large in fraction terms but modest in *count* terms for the
report-date series the Numbers block forecasts, because the report-date series is by construction complete (see §9.4). The
values are the same as last run's to within simulation noise (different seed), which is the intended consequence of unchanged
delay parameters.

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points
Same 40,000 paths. The regime probabilities in §5 are the shares of paths whose *new* reported cases (deaths) at the end of
+k fall in each regime zone; the median is never classified alone. Check: at +1 the median case path (480) has
r = log(480/479.1) = +0.002, inside the ±0.15 band, and `continued_trend` (0.56) is indeed the largest component; at +4
the median (484) has r = +0.010, still inside the band, but `continued_trend` is only 0.17 because the band holds the
median and little else once the random walk has compounded — the two tails (0.37 / 0.38) are the distribution's spread,
not a directional call.

### 9.2 Numbers ↔ Underreporting
The Numbers block forecasts *reported* counts under **stable ascertainment** over the four weeks: no trend is imposed on the
reporting rate and none is in the data (positivity swings but sample volume is flat at ~450/day, contact follow-up has
oscillated 77–84 % for a month, the alert volume is flat; the detection-raising and detection-suppressing events of §2.5 are
of the size of the shock mixture, not of a trend, and the one that could become a trend — the barring of 72 partners — has
not yet shown in any indicator). The death-to-case ratio in Numbers (0.48) is the *reported* ratio, and it is consistent with
the ascertainment pair: true CFR × rr_d / rr_c = 0.294 × 0.797 / 0.488 = 0.480 — the reported ratio is reproduced from the
underreporting pair (the two blocks were built to agree on this identity).

### 9.3 Late reporting ↔ Underreporting
The two partition the cohort's missing reports: §7 covers reports that never arrive (51 % of true cases, 20 % of true
deaths at the median), §8 the delay among the 49 % / 80 % that do. Implied share of the week-42 cohort's **true** cases
reported by +k, `reporting_rate × (1 − still_unreported_+k)` at the medians (printed by the script): **0.35 / 0.44 / 0.47 /
0.48** (cases); **0.73 / 0.77 / 0.78 / 0.79** (deaths). Plausible: by a month after the week the reported count of that week's
onsets is essentially its permanent value, about half of the true onsets; the deaths of that week are ~75 % counted within a
week.

### 9.4 Late reporting ↔ Numbers
The Numbers block is on the report-date basis, on which INSP's cumulative is complete every day (the zero-revision run now
extends to 56 days, the one-case slip of 12 Oct being the only blemish). Backfill of week-42 onsets shows up in Numbers as
*new* reports in the +1 and +2 weeks: at the medians, 0.49 × (eventual week-42 onset reports) arrives in +1, i.e. roughly half
of the 480 forecast for +1 is late confirmation of week-42 onsets — which is why the +1 week's reported count is largely
determined by onsets that have already happened, and why one week cannot settle whether the plateau holds. The 40 / 97
weekend is read in this light: Saturday's low positivity and Sunday's post-mortem batch (30 community deaths, Vuhovi 15)
are confirmations shifting across a day boundary, not a change in onsets — the two days sum to 137, i.e. 68/day, the week's
run-rate. The backlog assumption (8 % of cases confirmed > 2 weeks after onset) is the same one that motivates the
reporting-shock mixture in Numbers (`P_SHOCK = 0.15`).

### 9.5 Spillover ↔ the rest
Same anchor (18 Oct), same paths, same hotspot read: Ituri 54 % / Nord-Kivu 37 % of the last two weeks' incidence, both
inside the plateau; Haut-Uélé (Wamba, Isiro) the outward-pointing salient toward South Sudan; Nord-Ubangi and Bas-Uélé the
CAR front; Mutwanga/Kasindi and Beni the Uganda front; Kayna silent on the Rwanda front. The flat central path leaves every
neighbour's four-week hazard at its current-level value; the `reacceleration` tail of §5 is where the importation mass
concentrates. Uganda's local_transmission (0.20 at +4) sits below its imported_case (0.48) by the factor ONWARD_P × lag
structure plus the realised exposures, and ANY local (0.27) < ANY imported (0.61).

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** 16 rows; header exact; all 19 quantile columns non-decreasing within every row; non-negative integers;
  cumulative ≥ anchor at every quantile and non-decreasing across horizons; `+1` cumulative = anchor + `+1` new at every
  quantile (9,552 + 345 = 9,897 … 9,552 + 664 = 10,216; 4,602 + 163 = 4,765 … 4,602 + 320 = 4,922).
- **Turning points** 40 rows; `continued_trend + any_substantial_change = 1` and
  `any_substantial_change = plateau + peak_decline + reacceleration` exactly at every metric × horizon; regimes derived from
  the Numbers paths; non-monotone across horizons where the paths say so.
- **Spillover** 80 rows; non-decreasing in k; `local ≤ imported` everywhere; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at every
  event × horizon on the rounded values (e.g. imported +4: max 0.482 ≤ 0.613 ≤ 0.783).
- **Underreporting** 6 rows; each quantity's quantiles ordered; `underreporting_rate` = 1 − flipped `reporting_rate` and
  `underreporting_factor` = 1 / flipped `reporting_rate` within rounding; `reporting_rate` ∈ (0, 1].
- **Late reporting** 18 rows; fractions ∈ [0, 1]; `still_unreported` non-increasing in k and ≤ `unreported_this_week` at
  every quantile; identities exact on every scenario, median gaps +0.008 / +0.004.
- Shared frame: `forecast_date` 2026-10-21, `anchor_date` 2026-10-18, `days_from_anchor` 7/14/21/28, horizon dates
  identical across the four horizon-bearing CSVs; `current_week_ending` 2026-10-18; `country` = `DRC`,
  `source_countries` = `DRC`. `python3 scripts/validate_forecasts.py` (the repository's validator for the runs to
  2026-09-22) still passes for those nine runs.

---

## 11. Limitations

1. **The anchor is observed but the series has a one-case seam.** N-0150's two totals (9,065 / 9,066) and N-0151's carry-forward
   of the lower one mean the cumulative basis (486 for week 42) and the stated-count basis (487) differ by one; the run uses
   the cumulative basis because that is what the scores read. A later INSP "mise à jour" could add the case back (and others
   with it); that is inside the shock mixture.
2. **Five weeks of plateau are five noisy weeks.** The series has reverted from every apparent trend this quarter; hence
   `SHRINK_TREND = 0.5`, `G_LONGRUN = 0`, a five-week trend window, and a ±15 % plateau band that holds only 0.56 at +1.
3. **The +1 and +2 windows carry named one-off events** (Stop-Ebola day, the Ituri–Nord-Kivu closure, barred partners,
   three strike situations, the Elikya closure, the Biakato laboratory) whose net sign on *reported* counts is not known;
   `P_SHOCK = 0.15` is symmetric by design.
4. **Nord-Kivu is at 85–89 % bed occupancy** with a fifth to a third of confirmed patients outside standardised structures,
   Beni's contacts largely unseen and school clusters in Mangina: the one province where a step change upward would not be an
   artefact — and the one whose provincial ledger already runs above the national table.
5. **No serosurvey.** Every underreporting signal is surveillance-derived and shares blind spots; `UR_EXTRA_SD` is the
   acknowledgement, not a measurement. The published model's ascertainment has not been re-estimated since 10 Oct.
6. **The onset triangle's level is not measurable** from INSP; the late-reporting shape beyond 7 days is this run's and its
   parameters are unchanged for lack of new delay evidence.
7. **Spillover rests on a base rate** from one prior outbreak and three reported export events, one attested only by a
   DRC-side official and one whose place of infection (DRC or Uganda) is formally unresolved; Uganda has published no alert or
   contact counts, so its clean sheet is attested by WHO / ECDC / US CDC and its own MoH statements rather than evidenced.
   Nigeria and Kenya are outside the neighbour set, so their clusters enter only through the base rate and the Uganda
   residuals.
8. **The published model's confirmed-case stream is biased high** (pooled bias +0.38; four consecutive one-week overshoots)
   and its data cut is eleven days old at this run's cutoff; its Rt and ascertainment are used as signals, never as anchors.
9. **Structural**: the late-reporting block and the underreporting block are linked only through the reconciliation in
   §9.3; the "recoverable" cohort is defined as eventually-reported, so `still_unreported_+4` is a pure delay tail (1.7 %).

---

## 12. Summary

Anchor Sunday 18 Oct 2026: **9,552 confirmed cases / 4,602 confirmed deaths** (INSP N-0157, uploaded 19 Oct, verified from the
PDF and reproduced by ECDC and US CDC on 20 Oct). Week 42 printed 486 / 221, the fifth week of a volatile plateau (383–487)
whose last three weeks are the flattest of the outbreak: Ituri holds 54 % (Mandima, Bunia, Rwampara, Mambasa), Nord-Kivu 37 %
(Beni, Vuhovi, Katwa) at 85–89 % bed occupancy, an eighth province (Nord-Ubangi) opened on the CAR border, contact follow-up
fell to 77 %, and the published model's Rt still straddles 1 (1.05–1.20 at 30 %). The central path is flat: +1 median 480 new
cases (90 % 345–664), 4-week cumulative median 11,500 (10,768–12,806); deaths 229 at +1 and 5,535 cumulative at +4. The
turning-point block, read off the same 40,000 paths, gives the plateau 0.56 at +1 with symmetric 0.22 / 0.22 tails, and by +4
a three-way split (0.17 persists, 0.37 breaks down, 0.38 breaks up). Spillover carries three realised exports — Kenya's index
(now a nine-case cluster) and Nigeria's first case, both via Uganda, and the unconfirmed Mutwanga death in Uganda — to
ANY_NEIGHBOUR imported case 0.25 → 0.61 across the four weeks, Uganda 0.20 → 0.48, CAR 0.06, every other neighbour ≤ 0.08.
Case reporting is nowcast at 0.49 and death reporting at 0.80 (implied true CFR 29 %), and 77 % of week 42's eventually-reported
cases (48 % of deaths) were still unreported at the anchor, almost all arriving within two weeks. The five deliverables share
one anchor, one path set and one ascertainment pair, and every identity between them is checked in code.
