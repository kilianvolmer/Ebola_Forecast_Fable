# BDBV 2026 DRC outbreak — full forecast, run 2026-11-04

**`forecast_date` 2026-11-04 (Wednesday, ISO week 45) · `anchor_date` 2026-11-01 (Sunday, end of epi week 44) ·
`current_week_ending` 2026-11-01 · horizons +1…+4 = 2026-11-08, 11-15, 11-22, 11-29 (`days_from_anchor` 7, 14, 21, 28) ·
`country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central African
Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Fifteenth weekly run of this series (previous runs are indexed in `forecasts/all/METHODS.md`). All five CSVs are produced
by **`reasoning/code/forecast_2026-11-04.py`** (numpy only, fixed seed 20261104, 40,000 Monte-Carlo paths);
`python3 reasoning/code/forecast_2026-11-04.py --check` rebuilds them byte for byte and runs the structural self-checks.
Every number in the CSVs is traceable to a `DATA` row or a named parameter in the `P = dict(...)` block of that script; this
document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-11-04_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-11-04_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-11-04_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-11-04_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-11-04_full.csv` | 18 |

---

## 0. Headline

**The plateau is seven weeks old; week 44 gave back the three-week rise, and the death series now carries a live +314
revision.** Weekly-new confirmed cases: 475 (wk38) → 383 → 487 → 463 → 486 → 508 (wk43) → **472** (wk44); confirmed deaths
222 → 192 → 224 → 233 → 221 → 285 → **239**. Week 44 (26 Oct – 1 Nov) is fully published (INSP N-0165…N-0171) and the anchor
Sunday is an observed SitRep: **10,532 confirmed cases / 5,126 confirmed deaths at 1 Nov** (N-0171, uploaded 3 Nov 09:41 UTC;
reproduced digit for digit by ECDC's 3 Nov update and the US CDC situation summary of 3 Nov). The days were flat (81, 52, 78,
77, 63, 53, 65; no weekend batch), positivity 11–21 % on ~440 samples/day. Nord-Kivu (209) drew level with Ituri (220) for
the first time: Beni 99, Mutwanga **22** (11 on the Sunday), Oicha 19, Katwa 17, Mabalako 16; Ituri eased (Mandima 96 → 58,
Aru 13 → 0, Tchomia 9 → 1; Bunia 63, Mambasa 9 → 22); Haut-Uélé 31; Tshopo 9 then nothing after 29 Oct (Bafwasende's response
"suspendue depuis le 24 octobre", its CTE burned on 31 Oct); Nord-Ubangi gained a second zone, **Yakoma, 3 cases entered
silently on 28 Oct** (the only case-side seam of the week: stated 469, cumulative 472). Deaths 239 (ratio 0.49, back from
0.57), 65 % community deaths, 33 % of the week's cases confirmed post mortem.

**The death series has a seam of its own.** N-0169 (30 Oct) printed **5,372 deaths** after an Ituri "harmonisation des
données" (Ituri 3,436 → 3,769, a net **+314** beyond the day's 19 stated deaths, allocating the 493 "à ventiler" CTE deaths
and adding deaths from "97 % des ZS"; national CFR 48.6 % → 51.6 %, cases unchanged); N-0170 (31 Oct) **silently reverted**
to the old series (5,103 = 5,026 + 32 + 45) and N-0170/N-0171 keep the harmonisation footnote without its numbers. ECDC
(3 Nov) records the +314 as "not reflected in the subsequent reports"; Africa CDC (via AFP, 3 Nov: 5,376 = 5,372 + 2 + 2),
Bloomberg (1 Nov) and Al Jazeera (3 Nov) carry the harmonised toll, and the epiforecasts build of 3 Nov fitted it. The
anchor (5,126) is on the **un-harmonised** series, which is the one the forecasts are scored on; the probability that the
+314 re-enters the INSP series within the window is a named parameter (`DEATH_REVISION_P_CUM` = 0.20 / 0.32 / 0.40 / 0.45)
and is what makes this run's death distribution right-heavy and its death turning points asymmetric (§4, §5).

**The previous run (2026-10-28) scored inside its 50 % band on every Numbers row**: +1 median 504 new cases (50 % 441–573)
against 472 realised (ratio 0.94), deaths 253 (50 % 219–293) against 239 (ratio 0.94); cumulative 10,564 against 10,532 and
5,140 against 5,126; both turning-point calls realised (`continued_trend`, given 0.57 for cases and 0.51 for deaths); no
neighbour reported a confirmed case (ANY_NEIGHBOUR imported 0.21 at +1). §3 scores it and §4.1 states what changes: the
trend window grows with the plateau (`TREND_WEEKS` 6 → 7, slope +0.029 → +0.019/week), the death-revision mixture is
**new**, the published model's Rt (now 1.13, 0.84–1.51, on data to 30 Oct) is weighed against a reported series that fell
7 % and a case stream that has run high at every release (its 25 Oct one-week forecast was 564 for the week that printed
472), Spillover fades the October Uganda exposures further and adds the two Kasindi escapees of 30 Oct, CAR rises on the
Yakoma zone, South Sudan's proximity multiplier is retired with Aru's silence.

**Central path**: +1 median **483** new cases (90 % 347–668), then 487, 488, 490; deaths **257** at +1 (organic median 240,
the mixture adding the 20 % revision mass; 90 % 171–600), four-week cumulative median **12,499** cases (11,760–13,816) and
**6,270** deaths (5,819–6,912). Turning points (plateau regime, ±15 % band): continued plateau 0.56 at +1 falling to 0.17 at
+4, `peak_decline` 0.22 → 0.37, `reacceleration` 0.22 → 0.39; for deaths `reacceleration` 0.34 at +1 (0.20 of it the
revision step). Spillover: `ANY_NEIGHBOUR` imported case 0.20 → 0.58 across +1…+4, Uganda 0.15 → 0.45, CAR 0.02 → 0.08,
every other neighbour ≤ 0.06. Case reporting is nowcast at **0.48** (90 % 0.31–0.64), death reporting at **0.78**
(0.63–0.89); 77 % of week 44's eventually-reported cases (50 % of deaths) were still unreported at the anchor, almost all
arriving within two weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (retrieved 2026-11-04 00:05–00:45 UTC, i.e. at or before the information cutoff).

### 1.1 Primary: INSP daily situation reports (national MoH / Institut National de Santé Publique)

| SitRep | reporting date | uploaded (UTC, WordPress media API `date_gmt`) | URL |
|---|---|---|---|
| N-0164 (previous anchor) | 2026-10-25 | 2026-10-27 08:09 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_164_25_10_2026.pdf |
| N-0165 | 2026-10-26 | 2026-10-28 07:09 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_165_26_10_2026.pdf |
| N-0166 | 2026-10-27 | 2026-10-28 21:06 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_166_27_10_2026_VF.pdf |
| N-0167 | 2026-10-28 | 2026-10-30 07:01 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_167_28_10_2026_VF.pdf |
| N-0168 | 2026-10-29 | 2026-10-30 19:19 | https://insp.cd/wp-content/uploads/2026/10/final_draft_SitRep_MVEBDB_168_29_10_2026.pdf |
| N-0169 | 2026-10-30 | 2026-10-31 23:27 | https://insp.cd/wp-content/uploads/2026/10/final_draft_SitRep_MVE_RDC_N_169_30-10-2026.pdf (**harmonised death total 5,372**) |
| N-0170 | 2026-10-31 | 2026-11-02 05:19 | https://insp.cd/wp-content/uploads/2026/11/final_draft_SitRep_MVE_RDC_N_170_31-10-2026.pdf |
| **N-0171** | **2026-11-01** | **2026-11-03 09:41** | https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N_171_01-11-2026_1.pdf (only the `_1` file exists; the un-suffixed name returns 404) |
| N-0172, N-0173 | 2–3 Nov | **not uploaded** at the cutoff | — |
| INSP weekly table SE42 (18–24 Oct) | 2026-10-24 | 2026-10-30 07:23 | https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE42_2026.pdf |

N-0172 and N-0173 do not exist on insp.cd: the media API
(`https://insp.cd/wp-json/wp/v2/media?per_page=40&orderby=date&order=desc&media_type=application`, queried 4 Nov 00:06 UTC)
and the posts API both list N-0171 as the newest item; no SE43/SE44 weekly table and no `-1`/`VF` re-upload of 165–171
exists. Three of the seven files are named `final_draft_` (N-0169 still carries an "(n = X)" placeholder in a figure
caption). Publication lag this week was 1.5–3 days after the reporting date. Each PDF was downloaded and text-extracted
(`pdftotext -layout`); the headline box, Tableau 1 (province), Tableau 2 (province × health zone), the alerts, laboratory,
contact, case-management and EDS sections were read directly, and every daily delta reconciles with the SitRep's own stated
24-hour count nationally, per province and per zone with **two exceptions** (28 Oct cases, 30–31 Oct deaths; §2.1).

Earlier days in the `DATA` block (30 Aug – 25 Oct, N-0108…N-0164) are carried from the previous runs' primary-sourced tables.
26–31 Oct are reproduced identically by the INRB-UMIE `BDBV2026-Data` national series (build 3 Nov 10:41 UTC, "add sitRep
170", with 30 Oct deaths **5,058**, i.e. the un-harmonised value) and by the epiforecasts `observations.toml` (commit 3 Nov
11:16, as-of SitRep 170; its 30 Oct death row carries the printed 5,372); 26 and 28 Oct by ECDC's 28 and 30 Oct updates; 29 Oct
by AP (31 Oct); 1 Nov by ECDC and US CDC (3 Nov).

### 1.2 Cross-validation, modelling inputs and context

| source | published | data cut | URL |
|---|---|---|---|
| **ECDC epidemiological update** ("as of 2 November … 10 532 confirmed cases, including 5 126 related deaths (data up until 1 November)"; provincial table identical to N-0171; "Following data harmonisation, the 31 October situation report added 314 deaths to the cumulative totals. These deaths were reported to be from Ituri and were not reflected in the subsequent reports of 1 November and 2 November 2026"; Nigeria 62 contacts at 31 Oct; Kenya 9 / 2, last case 20 Oct; "it is likely that the outbreak in DRC is larger than is currently being reported") | 2026-11-03 | 2026-11-01 | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-03 |
| ECDC updates of 27, 28 and 30 Oct (10,141 / 4,928 at 26 Oct; 10,274 / 4,992 at 28 Oct) and the live outbreak page (updated 30 Oct 16:00) | 2026-10-27 · 10-28 · 10-30 | 10-26 · 10-28 | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-10-28 · https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda |
| **US CDC situation summary** (DRC 10,532 / 5,126 at 1 Nov; Uganda 20 conf + 1 prob, "no reported active cases"; Kenya 9 / 2; Nigeria 1 / 0; France 1 / 0; "no probable cases or deaths in official reporting"; attestation rule for all US-bound international passengers from 3 Nov) | 2026-11-03 | 2026-11-01 | https://www.cdc.gov/ebola/situation-summary/index.html |
| US CDC Center for Forecasting and Outbreak Analytics qualitative scenario assessment (Scenario C "most likely"; "Importation and spread in neighboring countries are more likely in this scenario"; exportation indicator currently at Scenario B — no secondary community transmission in neighbours; 4 new health zones in October) | 2026-11-02 | ~2026-10-31 | https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html |
| UKHSA Outbreaks under monitoring, week 43 (10,060 / 4,887 at 25 Oct; +508 / +285; PHEIC continues) — week 44 not published (404) | 2026-10-29 | 2026-10-25 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-43-week-ending-25-october-2026 |
| WHO DON 622 (still the latest Ebola DON; DON 623 of 2 Nov is Shamonda virus in France; data to 20 Oct: 9,704 / 4,687; 307 of 482 deaths in the community; contacts 79.7 % seen; risk DRC very high, land-border countries high) | 2026-10-23 | 2026-10-20 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622 |
| WHO AFRO Weekly External Situation Report 23 (latest on IRIS; data to 19 Oct) — No. 24/25 and weekly bulletins 42–44 not published | 2026-10-21 (IRIS) | 2026-10-19 | https://iris.who.int/bitstreams/b1d5141b-f884-4fef-ac8a-151afe71259d/download |
| WHO DG remarks (27 Oct: "another outbreak that is not yet under control"; 2 Nov: vaccine work with CEPI) — no RRA v5, no third IHR EC meeting | 2026-10-27 · 11-02 | — | https://www.who.int/director-general/speeches |
| **epiforecasts *BVDOutbreakSize* real-time joint model, results build of 3 Nov** (site "Data as of 30 October 2026", data cut SitRep 169 — fitted on the printed 5,372 deaths; Rt 30 % 1.05–1.19, 60 % 0.97–1.29, 90 % 0.84–1.51, "about 1.13 (0.81–1.59) on 6 Nov"; growth 0.004–0.013/day (30 %); Ituri P(R > 1) 55 %, Nord-Kivu 77 %; Beni 79 %, Mutwanga 78 %, Oicha 76 %, Mandima 25 %; p_drc_national 30 % 0.522–0.634, 90 % 0.39–0.826; onset-triangle ascertainment 30 % 0.36–0.425; death_ascertainment 30 % 0.877–0.915; 7-day share 30 % 0.543–0.559; delay-corrected CFR 49.3 % (45.1–54.2), structural 51.1 %; one-week forecast 668 cases (497–922) for 31 Oct–6 Nov; validation flags deaths "no" (observed 5,372 against 4,999–5,117); evaluation bias cases +0.39 across releases) · the 25 Oct build's forecast for the week to 1 Nov: 564 (388–788) cases, 256 (198–326) deaths · `observations.toml` as-of SitRep 170 | 2026-11-03 22:38 · 2026-10-31 · 2026-11-03 | 2026-10-30 · 10-25 · 10-31 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/national.html (also `estimates/summary.html`, `estimates/province.html`, `forecasts/national.html`, `evaluation/forecast/national.html`); https://github.com/epiforecasts/BVDOutbreakSize/releases (software tag v3.1.0 dated 2 Nov, "advance to SitRep 169") |
| INRB-UMIE BDBV2026-Data (national series to 31 Oct with 30 Oct deaths 5,058; health-zone file: Beni 703 (+82 over 26–31 Oct), Bunia 2,007 (+58), Mandima 488 (+55), Rwampara +18, Mambasa +18, Katwa +16, Mabalako +16, Oicha +15, Nizi +14, Wamba +13, Butembo +11, Mutwanga +11, Aru +0, Yakoma 3 new) | build 2026-11-03 10:41 | 2026-10-31 | https://github.com/INRB-UMIE/BDBV2026-Data |
| Africa CDC: extraordinary ministers' meeting 28 Oct (> 40 ministers; "prepare every country, coordinate across our borders and keep those borders open"; Kaseya: "we are not winning so far … 10,172 confirmed cases. 4,932 people are gone"; "up to 12 countries could be at risk") · AFP 3 Nov "revised" toll 5,376 (5,372 DRC) · Africa CDC on Kenya (3 Nov; 46 contacts out of quarantine; "no evidence of sustained community transmission") · Kaseya on X: "Closing borders does not stop an outbreak" | 2026-10-29 · 11-03 · 11-03 | — | https://www.premiumtimesng.com/health/health-news/921422-ebola-africa-cdc-warns-continent-not-winning-as-cases-surpass-10000.html · https://aa.com.tr/en/africa/african-officials-agree-to-keep-borders-open-despite-ebola-outbreak/4105239 · https://www.dailysabah.com (AFP, Africa CDC revises toll to over 5,300) · https://africacdc.org/news-item/africa-cdc-stands-with-kenya-calls-for-lifting-of-unjustified-ebola-travel-restrictions/ |
| AP (via ABC / Inquirer) "deaths top 5,000" (10,351 / 5,026 at 29 Oct; Tchomia CTE workers "began striking on Friday [30 Oct], demanding four months of unpaid wages", 5 confirmed and 10 suspected patients there; Beni "services in some treatment centres have ground to a halt"; "about 80 % of new cases are coming from outside the chain of monitored contacts") · Al Jazeera "more than 5,300" · Bloomberg "tops 5,300, fatality rate above 50 %" (headline) | 2026-10-31 · 11-03 · 11-01 | 10-29 · 10-30 · 10-30 | https://abcnews.com/Health/wireStory/congos-ebola-deaths-top-5000-fear-continent-wide-137730518 · https://www.aljazeera.com/news/2026/11/3/ebola-outbreak-kills-more-than-5300-people-in-dr-congo · https://www.bloomberg.com/news/articles/2026-11-01/dr-congo-ebola-outbreak-death-toll-tops-5-300-pushing-fatality-rate-above-50 |
| Incident manager Dr Steve Ahuka at the intra-action review (Kisangani 28–30 Oct): "le progrès, c'est la baisse, sur un plan général, du nombre de cas et de décès" but "sur l'axe Beni-Mabalako et Mandima, les cas ont évolué ces trois dernières semaines"; "à Bafwasende, des chaînes de transmission liées à une résistance communautaire se mettent en place" | 2026-11-02 | — | https://actualite.cd/2026/11/02/ebola-en-rdc-la-riposte-evaluee-de-nouvelles-decisions-prises-revue-intra-action |
| Radio Okapi: Beni's two CTEs "saturés" ("environ 60 lits dans les deux centres", ~80 patients, ~10 children, pupils among the sick; patients from Beni, Mutwanga, Oïcha, Kalunguta, Mabalako) · Bankoko (Bunia) 26 community deaths in three weeks after a Djugu funeral (unconfirmed by the MCZ) · Task Force "2,300 new cases 6–26 Oct" (Okapi notes it "semble correspondre à un bilan cumulé") | 2026-11-03 · 10-29 · 10-30 | — | https://www.radiookapi.net/2026/11/03/actualite/sante/les-centres-de-traitement-debola-satures-des-eleves-parmi-les-malades · https://www.radiookapi.net/2026/10/29/actualite/sante/crainte-dune-resurgence-debola-apres-26-deces-signales-en-trois-semaines · https://www.radiookapi.net/2026/10/30/actualite/sante/ebola-en-rdc-plus-de-2-300-nouveaux-cas-confirmes-en-trois-semaines-dans |
| actualite.cd: Bafwasende CTE burned 31 Oct before opening ("Tout est presque à l'arrêt"; suspects now sent to Nia-Nia, whose responders are on strike) · unpaid staff / "20 % des effectifs … fictifs" / 25 of 83 NGOs answering the minister (31 Oct) · Mandima's own ledger 328 deaths at 27 Oct and ~400 cases 1–27 Oct · two young doctors dead in 48 h; Lwemba: 15 sick health workers untreated · Ituri "malgré la baisse des contaminations, des décès communautaires signalés" after the Elikiya closure | 2026-10-31 · 10-31 · 10-29 · 10-31 · 11-03 | — | https://actualite.cd/2026/10/31/tshopo-le-cte-de-bafwasende-incendie-avant-son-inauguration · https://actualite.cd/2026/10/31/rdc-ebola-impayes-personnel-fictif-et-fonds-peu-tracables-les-donnees-dune-riposte · https://actualite.cd/index.php/2026/10/29/ebola-en-rdc-la-seule-zone-de-sante-de-mandima-en-ituri-cumule-328-deces-pres-de-400-cas · https://actualite.cd/2026/11/03/ebola-en-ituri-malgre-la-baisse-des-contaminations-des-deces-communautaires-signales |
| Nia-Nia "grève sèche" unresolved (oeildafrique 29 Oct: "Toutes les activités sont suspendues jusqu'au paiement intégral de nos primes"; actualite.cd 31 Oct: six control sites stopped) · Oicha "flambée" and an attack on a response mission (radiomoto 3 Nov) · provincial delegation at Kasindi 29 Oct, "la frontière ougandaise reste fermée aux Congolais", Lubiriha + La Frontière 29 confirmed / 16 deaths, "deux patients positifs se sont échappés" and are lost to follow-up (radiomoto 30 Oct) · Kasindi 20 / 12, Mutwanga HZ 49, Bulongo CTE planned (radiomoto 26 Oct) | 2026-10-29 · 10-31 · 11-03 · 10-30 · 10-26 | — | https://oeildafrique.com/2026/10/29/riposte-ebola-ituri-greve-primes/ · https://www.radiomoto.net/2026/11/03/nord-kivu-flambee-des-cas-debola-a-oicha/ · https://www.radiomoto.net/2026/10/30/nord-kivu-une-delegation-de-la-coordination-provinciale-de-la-riposte-contre-ebola-recue-a-kasindi/ · https://www.radiomoto.net/2026/10/26/beni-20-cas-confirmes-debola-dont-12-deces-deja-enregistres-a-kasindi/ |
| Nord-Kivu provincial coordination (mediacongo 27 Oct: 2,423 / 1,424 at 25 Oct; 63 new / 27 deaths on 25 Oct; Beni CTE "déborde") — no later provincial bulletin found | 2026-10-27 | 2026-10-25 | https://www.mediacongo.net/article-actualite-168750_nord_kivu_1_424_deces_lies_a_ebola_le_centre_de_traitement_de_beni_deborde.html |
| MSF Elikiya CTE (Bunia) closed 31 Oct (572 patients treated; four other CTEs) · Wapinda (Nord-Ubangi) escapee "en cavale", province without CTE (26 Oct; no recapture found) · Ania / Aru reference centre closed (26 Oct) | 2026-10-20 · 10-26 · 10-26 | — | https://www.radiookapi.net/2026/10/20/actualite/sante/msf-annonce-la-fermeture-de-son-centre-de-traitement-debola-elikya-bunia · https://actualite.cd/2026/10/26/nord-ubangi-un-patient-confirme-debola-sevade-wapinda · https://www.radiookapi.net/2026/10/26/actualite/sante/le-centre-de-sante-de-reference-dania-en-ituri-ferme-apres-de-nouvelles |
| **Uganda**: Health Minister Baryomunsi, 25 Oct: "As of today, 25th October, 2026, Uganda remains Ebola-free"; "Kasese has no confirmed Ebola cases and has recorded no deaths from the disease"; 60 contacts of the Kenyan index discharged; measures (passenger locator form; no transit for anyone with DRC travel; 21-day self-paid quarantine; Mpondwe-Lhubiriha cargo-only) · Daily Monitor (Nigerian case's West Nile relatives "have been to Congo"; Dr Olaro "just received her telephone contact") · Uganda-run treatment units in DRC (Aru 80 beds, Kasenyi-Tchomia, Butembo 120 beds; a fourth at Bulongo "operational by Wednesday", 28 Oct) | 2026-10-25/26 · 10-26 · 10-26/28 | — | https://mediacentre.go.ug/press-room/health-minister-updates-public-on-progress-in-national-ebola-preparedness-and-response-efforts · https://www.monitor.co.ug/uganda/news/national/new-details-emerge-on-swiss-diplomat-s-wife-in-nigeria-ebola-case-kampala-trip-5646226 · https://pmldaily.com/features/health/2026/10/uganda-remains-ebola-free-as-60-contacts-complete-monitoring.html · https://ubc.go.ug/2026/10/26/uganda-remains-ebola-free-as-health-ministry-strengthens-preparedness-and-regional-cooperation |
| **Kenya**: 9 / 2, "no new case has been recorded since 19th October 2026" (Amoth, 3 Nov); 5 patients discharged 3 Nov, 2 remain; 66 of 135 contacts released, the last 52 "expected to be released by 11 November"; Saudi/Kuwait travel bars criticised | 2026-11-03 · 11-03 · 11-03 | — | https://www.kbc.co.ke/government-discharges-five-ebola-patients-as-46-contacts-exit-quarantine/ · https://citizen.digital/article/ebola-all-quarantined-persons-to-be-released-by-next-week-n393243 · https://newarab.com/news/kenya-presses-saudi-arabia-kuwait-lift-ebola-travel-bans |
| **Nigeria**: 1 case (Geneva since 26 Oct, "improved significantly"); 62 contacts (ECDC 31 Oct); two Yola/Adamawa suspects negative twice (1–2 Nov); NCDC "no active Ebola case" (3 Nov) | 2026-10-27 · 11-01 · 11-03 | — | https://www.channelstv.com/2026/10/27/ebola-patient-arrives-switzerland-nigeria-continues-contact-tracing-containment-pate/ · https://allafrica.com/stories/202611020727.html · https://allafrica.com/stories/202611030377.html |
| **South Sudan**: "As of 27 October, no confirmed EVD cases"; 81 cumulative alerts (32 negative, 47 discarded, **2 Morobo samples awaiting results**); 196,713 screenings 22–28 Oct; readiness 72.5 %, SIMEX gaps (burial transport missing in 13 of 15 priority counties; Nimule deferred) · > 5,000 people crossed from DRC via Nabanga (Ibba County) Jul–mid-Oct (OCHA/IOM) | ~2026-11-03 · 10-28 | 10-27 | https://eyeradio.org/ebola-preparedness-exercise-exposes-gaps-in-south-sudans-emergency-response-capacity/ · https://www.radiotamazuj.org/en/news/article/more-than-5000-enter-south-sudan-from-dr-congo-amid-ebola-outbreak |
| **CAR**: "Aucun cas n'a été signalé en Centrafrique"; M'Poko river-port screening; border "> 1 500 km et poreuse"; MoH: "Nous ne sommes jamais totalement prêts" | 2026-10-30 | — | https://fr.madar.mr/actualites/international/africa-central-african-republic-ebola-screening-dr-congo-river-border-bangui-20261030 |
| Tanzania (CMO 21 Oct "no Ebola disease in Tanzania"; Travel Advisory 18) · Rwanda (RBC page updated 16 Jun; ECDC-cited entry restrictions for DRC travellers) · Republic of the Congo (Likouala floods piece: "aucun cas n'est encore signalé") · Burundi, Zambia, Angola: no October/November official item found | 2026-10-22 · — · late Oct | — | https://thechanzo.com/2026/10/22/tanzanias-ebola-alert-stays-in-place-as-kenyas-case-total-rises-to-nine/ · https://www.rbc.gov.rw/PHSEPR/about-ebola/ |
| Previous run's sources (MoH "confirmed = a third of all cases", AP 13 Oct; MMWR 75(35) alert testing 72 %; INSP SE41 61.2 % of validated alerts tested; Kivu 2018–20 export precedent; Uganda outbreak-end statement 27 Aug) | 2026-10-13 · 09-10 · 10-24 · — · 08-27 | — | listed in `reasoning/2026-10-28_all-forecast-full.md` §1 |

Searched and **not found** at the cutoff: INSP SitReps N-0172, N-0173 and the SE43/SE44 weekly tables; any 2 or 3 Nov
cumulative figure from INSP, INRB-UMIE or epiforecasts (the 1 Nov figure comes only via ECDC and US CDC); any WHO DON after
622 on this outbreak; WHO AFRO SitRep 24/25 and bulletins 42–44; WHO RRA v5 or a third IHR EC meeting; ECDC CDTR weeks 43–44;
UKHSA week 44; an Africa CDC communiqué of the 28 Oct meeting or a situation report with the share of cases outside known
contacts; any peer-reviewed or preprint estimate of Rt, CFR, ascertainment or delays for this outbreak 20 Oct – 4 Nov (medRxiv
API scan of 1,009 records; Eurosurveillance, Lancet, MMWR); any INSP comment on the 30–31 Oct death harmonisation and reversal
beyond the retained footnote; any Nord-Kivu provincial bulletin after 25 Oct; any report that the Nord-Kivu unions' strike
(notice expiring ~29 Oct) actually began, or a governor's reply; any resolution at Nia-Nia, Rwampara or Tchomia/Kasenyi;
recapture of the Wapinda escapee or of the Bafwasende and Kasindi escapees; laboratory results for Yakoma/Bosobolo/Gbadolite;
the Morobo (South Sudan) sample results; any Ugandan alert-test or contact count for the Nigerian case; any statement naming
the Mutwanga patient who died in Uganda; any confirmed, probable or published suspected BDBV case in any of the nine
neighbours 26 Oct – 4 Nov; a tenth Kenyan or a Nigerian secondary case; any new country with a case; an Ervebo restock in Beni;
TUMAINI enrolment numbers; an OCHA, IOM or IFRC product for weeks 43–44.

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| date | SitRep | cum cases | cum deaths | 24 h cases (by province) | 24 h deaths (community + CTE) | post-mortem confirmations | samples / positives | Δ check |
|---|---|---|---|---|---|---|---|---|
| Sun 25 Oct | N-0164 | 10,060 | 4,887 | 96 (NK 58, It 32, Tshopo 6) | 46 = 40 + 6 | 40 | 479 / 96 (20.1 %) | previous anchor; restated unchanged by N-0165 (10,060 + 81 = 10,141) |
| Mon 26 Oct | N-0165 | 10,141 | 4,928 | 81 (It 36, NK 36, HU 6, Tshopo 3) | 41 = 28 + 13 | 28 | 383 / 81 (21.4 %) | ✓ national, all provinces and zones |
| Tue 27 Oct | N-0166 | 10,193 | 4,960 | 52 (It 31, NK 16, HU 2, Tshopo 3) | 32 = 20 + 12 | 20 | 474 / 52 (11.0 %) | ✓ |
| Wed 28 Oct | N-0167 | 10,274 | 4,992 | 78 (It 40, NK 30, HU 6, Tshopo 2) stated | 32 = 18 + 14 | 18 | 488 / 78 (16.0 %) | **+81 ≠ 78**: Yakoma (Nord-Ubangi) appears in Tableau 2 with 3 cases / 0 deaths while the text says "Aucune nouvelle zone de santé n'a été touchée" (zones 66 → 67). Silent |
| Thu 29 Oct | N-0168 | 10,351 | 5,026 | 77 (**NK 45**, It 28, HU 3, Tshopo 1) | 34 = 20 + 14 | 20 | 430 / 77 (17.9 %) | ✓ |
| Fri 30 Oct | N-0169 | 10,414 | **5,058** (printed **5,372**) | 63 (It 34, NK 25, HU 4) | 32 = 23 + 9 | 23 | 439 / 63 (14.4 %; NK 208 / 25 "retenus par la surveillance") | cases ✓. **Deaths: Ituri 3,436 → 3,769 (+333 against 19 stated); national +346 against 32** — "harmonisation des données"; the whole Ituri zone table rewritten (Bunia 1,990 → 1,873, Rwampara 1,197 → 1,267, Mangala 396 → 443, Lita 326 → 292, Nizi deaths 308 → 494 …), the "À ventiler 493" row removed; headline text says "3436 à 3750", Tableau 1 says 3,769. The series value 5,058 = 5,026 + 32 |
| Sat 31 Oct | N-0170 | 10,467 | 5,103 | 53 (It 32, NK 18, HU 3) | 45 = 26 + 19 | 26 | 421 / 53 (12.6 %) | cases ✓. **Deaths: harmonisation silently reverted** — Ituri 3,483 = 3,436 + 19 + 28; national 5,103 = 5,026 + 32 + 45; Ituri zone table back on the old series with "À ventiler NA 493" restored; the harmonisation footnote kept |
| **Sun 1 Nov** | **N-0171** | **10,532** | **5,126** | **65 (NK 39: Mutwanga 11, Beni 17; It 19; HU 7)** | 23 = 20 + 3 | 20 | 464 / 65 (14.0 %; NK 241 / 39 = 16.2 %, It 168 / 19 = 11.3 %) | ✓ — **anchor** (all provinces and zones match; on the **un-harmonised** death series) |
| Mon 2 – Tue 3 Nov | N-0172/173 | not published | | | | | | |

"Δ check" = the change in the cumulative equals the SitRep's stated 24-hour count, nationally and per province and zone.
On the case side the only seam is Yakoma's silent +3 (stated counts sum to **469**, the cumulative rises **472**); the run
works on the **cumulative basis** because the forecasts are scored against it (`DATA_NOTE_YAKOMA`). On the death side the
week's total is **239 on both bases**; the harmonisation (+314 net, `DATA_NOTE_ITURI_HARMONISATION`) lived for one report and
was reversed without a word, N-0170 and N-0171 keeping only the footnote: « *Un exercice d'harmonisation des données non
invantilées [sic] a été réalisé le 29 octobre 2026 entre le pilier Gestion des données et le SGI et la provinciale de l'Ituri.
Cet exercice a entraîné des ajustements des données rapportées dans la province.* » Grep of the seven extracts for
"réconciliation", "validation", "mise à jour", "correction", "nettoyage", "rétro": nothing else. On the seven days, 155 of the
469 stated cases (**33 %**) were post-mortem confirmations (35.5 % in week 43) and 155 of the 239 deaths (**65 %**) were
community deaths (87 % on 1 Nov). Samples 3,099 (383–488/day; week 43 3,542), positivity 11.0–21.4 %. The day-of-week profile
over weeks 39–44 (printed by the script) is flat; week 44 has no weekend batch (53 / 65 on Saturday–Sunday against 52–81 on
weekdays).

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
| **2026-11-01 (wk44)** | **472** | **239** | **0.929** | **10,532** | **5,126** |

Weeks 30–37 are the corrected series from the previous runs' corrections registers; weeks 38–43 from the daily tables of the
earlier runs; week 44 is computed from the daily table above. The sd of the weekly log step over weeks 31–44 is **0.126**;
the last four steps are −0.05, +0.05, +0.04, −0.07. The INSP weekly table SE42 (18–24 Oct, Sunday–Saturday) prints 509 cases /
280 deaths against 478 / 225 the week before (the same series on a different week boundary) and zone-level Rt estimates
(EpiEstim, 28 Sep – 18 Oct): Mandima 0.95 [0.79; 1.13], Beni 1.02 [0.87; 1.17], Bunia 0.94, Rwampara 0.82, Katwa 0.93, Aru 2.16,
Mutwanga 1.49, Mambasa 1.37, Oicha 1.34; its 7-day projections against the realised week 44: Bunia 98 [78; 123] vs 63,
Rwampara 82 vs 19, Beni 47 [43; 52] vs 99, Mandima 32 vs 58, Aru 33 vs 0 — zone-level projections miss by factors of two in
both directions, which is the argument for forecasting the national aggregate.

### 2.3 Provincial structure

| province | cum 1 Nov (cases / deaths) | wk41 | wk42 | wk43 | **wk44** (daily) | CFR |
|---|---|---|---|---|---|---|
| Ituri | 7,431 / 3,492 (28/36 HZ) | 245 | 266 | 251 | **220** (36, 31, 40, 28, 34, 32, 19) | 47.0 % (51.1 % harmonised) |
| Nord-Kivu | 2,518 / 1,395 (17/34) | 182 | 173 | 225 | **209** (36, 16, 30, 45, 25, 18, 39) | 55.4 % |
| Haut-Uélé | 467 / 205 (7/13) | 24 | 32 | 21 | **31** (6, 2, 6, 3, 4, 3, 7) | 43.9 % |
| Tshopo | 92 / 27 (7/23) | 9 | 14 | 10 | 9 (3, 3, 2, 1, 0, 0, 0) | 29.3 % |
| Bas-Uélé | 13 / 4 (4/11) | 3 | 0 | 0 | 0 | 30.8 % |
| Sud-Kivu | 3 / 1 | 0 | 0 | 0 | 0 | no case since 29 May |
| Sud-Ubangi | 2 / 1 | 0 | 0 | 0 | 0 | no case since 22 Sep |
| Nord-Ubangi | 6 / 1 (2/11) | 0 | 2 | 1 | **3** (Yakoma, 28 Oct, silent) | Wapinda escapee at large; no CTE |

67 of 178 health zones affected; 37 zones reported ≥ 1 case in the week (38 the week before). Week-44 zone deltas on the
cumulative basis (wk43 in brackets): **Beni 99** (97; 22, 2, 16, 16, 13, 13, 17), **Bunia 63** (54), **Mandima 58** (96), Mambasa 22 (9),
**Mutwanga 22** (20; 11 on 1 Nov), Rwampara 19 (18), Oicha 19 (22), Katwa 17 (17), Nizi 16 (12), Mabalako 16 (25), Wamba 14 (14),
Butembo 12 (20), Mangala 11 (5), Lita 9 (13), Kalunguta 9 (11), Pawa 7 (5), Isiro 6 (1), Mongbwalu 5, Nia-Nia 5 (7), Musienene 5 (5),
Masereka 4, Kabondo 4 (7), Makiso-Kisangani 4, Nyankunde 3, Rimba 3, Rungu 3, **Yakoma 3 (new zone)**, Bambu 2, Kilo 2, Biena 2,
Lubero 2 (6), Lolwa 1, **Tchomia 1 (9)**, Kyondo 1, Alimbongo 1, Boma Mangbetu 1, Tshopo 1; **Aru 0 (13)**, Mahagi 0 (1), Ariwara 0,
Komanda 0 (5), Vuhovi 0 (1), Kayna 0, Goma 0, Dungu 0, Bafwasende 0 (1; not transmitting since 24 Oct), Wapinda 0 (1), Dakwa 0, and
every Bas-Uélé, Sud-Kivu and Sud-Ubangi zone 0. Beni + Mandima + Bunia = 47 % of the week; the Nord-Kivu–Ituri border belt
(Beni, Oicha, Mabalako, Mutwanga, Mandima, Mambasa, Komanda, Lita) = 53 %. The last two weeks' provincial mix (the descriptive
hotspot read used in §6) is Ituri 48 %, Nord-Kivu 44 %, Haut-Uélé 5 %, Tshopo 2 %, Nord-Ubangi < 1 %. The published model's
zone reads on data to 30 Oct: Beni 189 cases in two weeks, P(R > 1) 79 %; Mandima 159, 25 %; Bunia 113, 66 %; Mutwanga 31, 78 %;
Oicha 38, 76 %. The Nord-Kivu provincial coordination's own ledger (2,423 / 1,424 at 25 Oct) ran 5 % / 10 % above the INSP
table; no later provincial bulletin was found, so whether that surplus has entered the national series cannot be checked —
the national series is the one forecast.

### 2.4 Operational indicators, week 44 (INSP N-0165…N-0171)

- **Laboratory**: 3,099 samples over the seven days (~440/day, down from ~505), positivity 11.0–21.4 % nationally, Nord-Kivu
  10.8–23 %, Ituri 11.3–19 %. Kisangani laboratory "pré-rupture" of MVE buffer and two RadiOne modules down (29 Oct – 1 Nov);
  Isiro one of five RadiOne down; Beni short of extraction / Altona PCR kits; Bas-Uélé discharged 13 + 30 suspects on
  non-conform samples. Yakoma's three confirmations arrived without any laboratory line (Nord-Ubangi alert data "ND" every
  day).
- **Alerts**: 2,758 notified on 1 Nov (342 validated, 12.4 %; 337 investigated); **99 uninvestigated suspects on 30 Oct, 86 of
  them in Nord-Kivu**; 266 alerts unverified on 27 Oct (171 Nord-Kivu, 95 Ituri); Nord-Kivu alerts 2,129 (30 Oct) → 1,111
  (1 Nov); Nord-Ubangi ND every day, Sud-Ubangi ND on three days, Ituri ND on 25 Oct.
- **Contacts**: 84.0–87.2 % seen through the week (84.0 % on 1 Nov: 36,126 listed / 30,362 seen), Nord-Kivu 79.0 %, **Beni
  64.7 %**, Kayna 0 of 141, Ituri 90.8 % — **identical to 30 Oct, i.e. carried over** — Bunia 78.7 %, Tshopo 66.6 %, Haut-Uélé
  87.2 % with Wamba not reported, Bas-Uélé 4 of 4 after 695 of 695 the day before (strike). Africa CDC / AP (31 Oct): "about
  80 % of new cases are coming from outside the chain of monitored contacts".
- **Community deaths**: post-mortem confirmations 28, 20, 18, 20, 23, 26, 20 (33 % of the week's stated cases); 65 % of the
  week's confirmed deaths were community deaths. Ituri EDS 46–66 done/day on 68–93 alerts (54.8–72.5 %), 11–16 swab
  failures/day; Nord-Kivu 46–66 done, **37–48 postponed every day** (48 on 31 Oct, 38 of them in Beni); Tshopo 0–5 done, "la
  plupart des corps ne sont pas écouvillonnés"; Bas-Uélé 0 (strike); unsafe burial at Païda (WHO).
- **Beds**: **Nord-Kivu CTE/CT occupancy 85.4–90.2 % all week (362 / 424 on 1 Nov), 143–188 confirmed patients outside
  CTE/CT (179 on 1 Nov)**; Beni's two CTEs at ~80 patients for ~60 beds (Radio Okapi, 3 Nov), pupils and ~10 children among
  them; Ituri 34–40 % (355 patients on 1 Nov, 32–40 critical; blood out of stock all week); MSF's Elikiya CTE (Bunia) closed
  31 Oct; Lwemba: 15 sick health workers untreated; **PEC data completeness Nord-Kivu 71 % (31 Oct) and 79 % (1 Nov, Butembo,
  Beni and Musienene missing)**; Haut-Uélé PEC not transmitted 29 Oct and 1 Nov; **CTE Kasenyi (Tchomia) not reporting 30 Oct –
  1 Nov (strike)**. National in isolation 999 → 1,101 → 961. Recoveries 2,684 → 2,834 (150 in the week).
- **Security / access**: **Bafwasende (Tshopo)**: after the killing of a nurse on 24–25 Oct, two confirmed patients escaped
  and are still at large (1 Nov), 22 health workers stopped prophylaxis, the IMC-built CTE was burned on 30–31 Oct before
  opening, "activités de riposte … suspendues … depuis le 24 octobre" (N-0171), suspects now routed to Nia-Nia (on strike);
  the intra-action review: chains of transmission "se mettent en place" there. PoC Maboya (Kalunguta) hut burned 29–30 Oct;
  gunfire at PoC Iga Barrière (Nizi) 1 Nov; Bolebole (Pawa/Wamba) refusing PoCs; Butuhe PoC closed since 26 Sep; a response
  mission attacked at Oicha (3 Nov); the Wapinda escapee at large; a Rekapi (Kabondo) confirmed case refusing transfer; 2–5
  discharges against medical advice per day in Ituri and Nord-Kivu; **two confirmed patients escaped in Kasindi's border
  health areas and are lost to follow-up (30 Oct)**.
- **Workforce**: the Nord-Kivu unions' strike (notice expiring ~29 Oct) is **never mentioned** in N-0165…N-0171 and no press
  report of its start or of a governor's reply was found; but the end-of-week Nord-Kivu picture (PEC 71–79 %, Beni / Butembo /
  Musienene missing, 86 uninvestigated suspects, 48 EDS postponed, Beni contacts 64.7 %, alerts halved on the Sunday) is what
  a partial stoppage would look like. Named stoppages: **Tchomia / Kasenyi CTE from 30 Oct** (four months unpaid; 5 confirmed
  and 10 suspected patients in the centre), Nia-Nia "grève sèche" unresolved (six control sites stopped), **Bas-Uélé
  province-wide nurses' "grève sèche" (1 Nov)** paralysing Buta / Ganga / Viadana, Tshopo staff strike with aggressions all week,
  Haut-Uélé PoC Magambe stopped, Pawa PCI supervisors refusing work; the minister estimates "environ 20 % des effectifs … sont
  fictifs" and only 25 of 83 NGOs have answered him (payroll clean-up prolonging the arrears). Health-worker infections: 2 in
  Nord-Kivu (30 Oct); two young doctors died 28–29 Oct (Beni CTE; Lwemba).
- **Vaccination / trials**: Ituri frontline Ervebo 2,448 cumulative (0 on 1 Nov); Beni 800 → 1,191 of 7,105 after 2,000 doses
  received (30 Oct – 1 Nov); Bas-Uélé 1,972 (500 doses received 31 Oct); Butembo campaign due 9 Nov. TUMAINI ring trial
  running since 23 Oct (no enrolment number). An IAVI-led consortium received $36 M for BDBV vaccine development (28 Oct).
  **Nothing here bends the forecast**: ring sizes are tiny and efficacy against BDBV is unknown.

### 2.5 Response context, 26 Oct – 4 Nov (what could move *reported* counts in the window)

- **Detection-suppressing** (argue for an artefact share in any dip and for lumpy catch-up later): the Nord-Kivu
  end-of-week data gap (Beni, Butembo, Musienene PEC missing at the anchor; 86 uninvestigated suspects; alerts halved); the
  Tchomia / Kasenyi CTE strike; Nia-Nia's strike with Bafwasende's suspects now routed there; the Bas-Uélé and Tshopo strikes;
  Bafwasende dark since 24 Oct with chains forming; the Kisangani laboratory buffer shortage; Beni's PCR-kit shortage; Ituri
  contact data copied from 30 Oct; samples down 12 % week on week. These keep `P_SHOCK` at 0.15.
- **Detection-raising**: a catch-up of the Nord-Kivu data missing at the anchor; the Nord-Kivu provincial ledger (114 / 131
  above the national table at 25 Oct, no later figure); Mandima's own ledger (328 deaths at 27 Oct vs ~230 in INSP); the
  Bankoko (Bunia) funeral cluster (26 community deaths in three weeks, unconfirmed); the Ituri death harmonisation if
  re-applied (deaths only; carried separately, §4.1 step 4b). None imposes an ascertainment trend (§9.2).
- **Transmission-raising**: Nord-Kivu at 85–90 % bed occupancy with 143–188 confirmed patients outside standardised
  structures and Beni's CTEs at 80 for 60 beds; Oicha's "flambée" and an attacked mission; Mutwanga 22 with 11 on the Sunday,
  two escapees and no CTE in Kasindi; Bafwasende's chains and escapees; pupils among Beni's patients; "80 % of new cases
  outside monitored contacts"; Yakoma a new zone on the Ubangi without laboratory or CTE.
- **Transmission-lowering / neutral**: Ituri easing outside Beni's catchment (Mandima 96 → 58, Aru 13 → 0, Tchomia 9 → 1,
  Komanda 5 → 0; the incident manager's "baisse … sur un plan général"); Tshopo silent after 29 Oct (but dark); Kisangani
  past 42 days; Bas-Uélé, Sud-Kivu, Sud-Ubangi silent; the published model's Mandima P(R > 1) 25 %; Uganda's measures (no
  effect on DRC counts).

---

## 3. Corrections register and evaluation of the previous run (2026-10-28)

**Two seams, neither touching the previous anchor.** (i) N-0167 (28 Oct) adds Yakoma's 3 cases to Tableau 2 without stating
them (+3 against the stated 78). (ii) N-0169 (30 Oct) adds a net +314 Ituri deaths by harmonisation and N-0170 (31 Oct)
removes them again; the week-44 death total is 239 on both bases and the anchor is on the pre-harmonisation series. The
previous anchor (10,060 / 4,887) is confirmed unchanged by N-0165's arithmetic (10,060 + 81 = 10,141) and by ECDC / US CDC /
INRB-UMIE. Every other daily delta 165 → 171 reconciles nationally, per province and per zone.

**Scoring the 2026-10-28 forecast against week 44 (realised 472 / 239; anchor 10,532 / 5,126):**

| | forecast median | realised | ratio | 50 % band | 80 % band | 90 % band |
|---|---|---|---|---|---|---|
| +1 new cases | 504 | 472 | **0.937** | 441–573 (inside) | 391–645 | 362–695 (inside) |
| +1 new deaths | 253 | 239 | **0.945** | 219–293 (inside) | 186–333 | 177–360 (inside) |
| +1 cumulative cases | 10,564 | 10,532 | — | 10,501–10,633 (inside) | | 10,422–10,755 (inside) |
| +1 cumulative deaths | 5,140 | 5,126 | — | 5,106–5,180 (inside) | | 5,064–5,247 (inside) |
| turning point, cases +1 | continued 0.57 / peak 0.21 / reacc 0.22 | r = log(472 / 501.4) = −0.060 → `continued_trend` (plateau persists) | | | | |
| turning point, deaths +1 | continued 0.51 / peak 0.31 / reacc 0.18 | r = log(239 / 265.8) = −0.106 → `continued_trend` | | | | |
| spillover +1 | ANY imported 0.211, Uganda 0.157 | no neighbour reported a confirmed case by the cutoff (Kenya's last case 19/20 Oct, Nigeria no secondary case; both outside the neighbour set) | | | | |

The case call — a volatile plateau around ~500 with the growth prior near zero — was realised for the fourth week running,
this time on the low side (ratio 0.94; the no-change null's error of 36 against the forecast's 32). The death call was
realised and the previous run's reading of week 43's 0.57 ratio as a community-death catch-up that reverts was borne out
(0.49 this week). The published model's one-week-ahead from the 25 Oct build (564, 90 % 388–788; deaths 256, 198–326)
contained the realised values but was again centred high on cases (ratio 0.84), consistent with its pooled case bias
(+0.39); its 3 Nov build now forecasts 668 (497–922) for 31 Oct – 6 Nov, i.e. ~95/day against the 65/day printed on 31 Oct –
1 Nov.

**What changes as a result** (§4.1): (i) the plateau regime and the level blend are kept; (ii) the growth-prior window grows
with the plateau (`TREND_WEEKS` 6 → 7: 475, 383, 487, 463, 486, 508, 472 → +0.019/week), so the −7 % week is an interior
point rather than a new direction; (iii) the death noise (`NB_SIZE_DEATHS` 50, `DCR_SD_LOGIT` 0.15) is kept after the ratio
reverted as assumed, and the four-week ratio mean moves 0.507 → 0.506; (iv) **the death-revision mixture is new**
(`DEATH_REVISION_P_CUM`, `DEATH_REVISION_SIZE`); (v) `P_SHOCK` stays 0.15 and `G_LONGRUN` stays 0 (the model's Rt rose to
1.13 on fresh data, the reported series fell); (vi) Spillover fades the October Uganda exposures (Nigeria chain 0.04 → 0.02;
12 Oct Kasindi escapee 0.02 → 0.01), adds the two 30 Oct Kasindi escapees (0.03 import / 0.02 local), raises CAR (share 0.08
→ 0.09, proximity 1.3 → 1.4) on Yakoma and retires South Sudan's proximity multiplier (1.1 → 1.0) with Aru's silence; (vii)
Underreporting takes the model's refreshed ascertainment and nudges the alert-cascade and community-death signals down for
the strikes and the harmonisation's evidence of unallocated deaths; (viii) Late reporting raises the backlog shares (cases
0.09 → 0.10; deaths 0.08 → 0.10, mean 18 → 21 d).

### Track record at +1, weekly-new cases, now fourteen runs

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
| **wk44** | **472** | **504** | **0.94** |

Geometric-mean realised/forecast **0.970**, log-sd **0.183** (was 0.973 / 0.190; printed by the script from `TRACK_RECORD`).
The 90 % bands have contained 13/14 at +1 and the 50 % bands 10/14. The empirical log-sd implies a 90 % half-width of
1.645 × 0.183 = 0.30 in log space; this run's model-based +1 band is ×0.72–1.38 of the median (log half-width ≈ 0.33),
matched to the empirical error, slightly wider. Directionally, the no-change null has beaten eight of fourteen calls; the
four flat forecasts of the series (runs 10-07 to 10-28) are its four most accurate.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = 0.7 × 472 + 0.3 × 508 = **482.8** (`LEVEL_WEIGHTS = (0.7, 0.3)`); `level_deaths` = 0.7 × 239 +
   0.3 × 285 = 252.8. Judgment call: "now" is a blend rather than the latest week because week 44 closes with Nord-Kivu
   data visibly incomplete (PEC 71–79 % with Beni, Butembo and Musienene missing; 86 uninvestigated suspects; alerts halved
   on the Sunday; Kasenyi and Bafwasende not reporting), which argues that part of the −7 % is an artefact that returns; the
   last three weeks' mean (489) sits just above the blend, the last-four-day run-rate (64.5/day = 452/week) below it. The
   same weights apply to deaths.
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × OLS slope of log(weekly cases) over the last TREND_WEEKS = 7
   weeks` = 0.5 × (+0.0194) = **+0.010**. The script prints the slope for every window: 3-week −0.015, 4-week +0.010, 5-week
   +0.003, 6-week +0.035, **7-week +0.019**; the two-week end-point slope is −0.015. The rule written into the script: the
   trend window is the current regime, never shorter than the regime's lowest point plus its rebound — the regime began when
   the series left the 570–590 level in week 38, so the window is seven weeks. The windows now disagree in sign (the three
   rising weeks and the falling one pull against each other); the seven-week slope says the drift is +2 %/week (doubling time
   ~36 weeks), a seventh of the one-step noise.
   - `SHRINK_TREND = 0.5`: the no-change null has beaten eight of fourteen directional calls.
   - `G0_SD = 0.13`: the sd of the weekly log step over weeks 31–44 is 0.126; the OLS slope averages seven weeks.
   - `PHI = 0.70`, `G_LONGRUN = 0.0` (unchanged): the published model, now on data to 30 Oct, has Rt 30 % 1.05–1.19, 90 %
     0.84–1.51 ("about 1.13"), growth 0.004–0.013/day (30 %), "6 of 8 provinces more likely than not growing", Nord-Kivu
     P(R > 1) 77 % (Beni 79 %, Mutwanga 78 %, Oicha 76 %), Ituri 55 % (Mandima 25 %); against it, the reported series fell
     508 → 472, Ituri eased outside Beni's catchment, the incident manager reads "la baisse, sur un plan général", and the
     model's case stream has run high at every release (bias +0.39; its 25 Oct one-week-ahead 564 against 472). The
     direction of the long run is not earned by either reading, so the attractor stays zero; the drift enters through `g_0`
     only. (If Nord-Kivu's growth is real and Ituri's decline stalls, the national series rises ~5 %/week; if the data gap at
     the anchor is a stoppage, the +1 week prints low and +2 catches up — both are inside the band, §4.2.)
   - `G_INNOV_SD = 0.10`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic median path is g = +0.007, +0.005, +0.003, +0.002 → cumulative factors 1.007, 1.012, 1.015, 1.017 →
   **486, 489, 490, 491** expected cases; the simulated medians (483, 487, 488, 490) sit ~0.5 % below it because the
   negative-binomial and shock mixtures are right-skewed around the mean.
3. **Observation noise.** Reported weekly counts are negative-binomial around the path mean with `NB_SIZE_CASES = 80`
   (CV ≈ 0.11 at 480/week; daily counts ranged 52–81 this week and 51–96 last week) and a **reporting-shock mixture**:
   with probability `P_SHOCK = 0.15` a week's reported count is multiplied by `exp(N(0, SHOCK_SD = 0.22))` — the 22 Jul WHO
   batch, the 22 Aug incomplete day, the 26 Sep Mandima dump, the unpublished 3 Oct day, the 40 / 97 pair of 17–18 Oct, the
   −1 seam of 12 Oct, the −10 Beni revision of 21 Oct, the 88 / 96 pair of 24–25 Oct, the +3 silent Yakoma entry of 28 Oct are
   the precedents, and the +1/+2 windows carry the named one-off events of §2.5 (the Nord-Kivu data gap, the Tchomia /
   Kasenyi, Nia-Nia, Bas-Uélé and Tshopo strikes, Bafwasende, the Kisangani laboratory on the suppressing side; the Nord-Kivu
   catch-up and provincial backlog, Mandima's ledger, Bankoko on the other). The shock is symmetric: the suppressing and
   raising events are of similar size and neither is certain.
4. **Deaths.** (a) Organic: reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`,
   negative-binomial with `NB_SIZE_DEATHS = 50`, where `dcr` is logit-normal around `DCR_MEAN = 0.506` (the last four weeks'
   deaths divided by the same lagged mix: 0.494, 0.462, 0.570, **0.493**) with `DCR_SD_LOGIT = 0.15` and no drift
   (`DCR_DRIFT_PER_WEEK = 0`). `DCR_LAG_WEIGHT = 0.35` because roughly a third of a week's confirmed deaths are deaths in care
   of cases confirmed earlier (community deaths, 65 % of the total, are confirmed and counted as cases on the same day). No
   drift: week 44's ratio reverted from 0.57 to 0.49 as the previous run assumed; Nord-Kivu (CFR 55 %) at 44 % of cases and
   the community-death share at 65 % hold the ratio near 0.5; the model's delay-corrected confirmed CFR is 49.3 % on the
   harmonised series. The organic +1 death median is **240**.
   (b) **Revision mixture** (`DEATH_REVISION_P_CUM = (0.20, 0.32, 0.40, 0.45)`, `DEATH_REVISION_SIZE = 314`,
   `DEATH_REVISION_SIZE_SD_LOG = 0.10`): on each path the +314 Ituri harmonisation re-enters the INSP cumulative series in at
   most one horizon week, with cumulative probability 0.20 by the end of +1, 0.32 by +2, 0.40 by +3, 0.45 by +4 (a hazard
   declining 0.20, 0.12, 0.08, 0.05: the longer it stays reverted, the likelier it is being re-done or dropped), landing in
   that week's reported new deaths; its size is 314 × exp(N(0, 0.10)) (ECDC's figure; N-0169's text says 3,750 and its table
   3,769, i.e. 295–314 net; a re-done exercise could move by a few tens). Cases are untouched (N-0169 left the Ituri case total
   unchanged). What the 0.45 rests on: the exercise was done jointly by the national data pillar and the Ituri SGI across
   "97 % des ZS", its footnote survives in N-0170 and N-0171, the 493 "à ventiler" deaths have been pending for weeks and
   are plainly meant to be allocated, and the regional and international record (Africa CDC, AFP, Bloomberg, Al Jazeera, the
   epiforecasts fit) has already adopted 5,372; against it, the reversal came within one report and without comment, the
   N-0169 text and table disagree, the files are "final_draft", and two reports have since stayed on the old series. The
   script prints the realised share: the revision landed on 0.450 of paths (0.199 / 0.318 / 0.400 / 0.450 by +1…+4).
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution, i.e. the bounds of
the central q % interval; `median` is the 0.5 quantile. Counts are rounded to integers after quantile extraction and the
ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 | 347 | 424 | **483** | 551 | 668 |
| cases | new | +2 | 300 | 399 | **487** | 591 | 783 |
| cases | new | +3 | 260 | 375 | **488** | 632 | 928 |
| cases | new | +4 | 224 | 355 | **490** | 677 | 1,076 |
| cases | cumulative | +1 | 10,879 | 10,956 | **11,015** | 11,083 | 11,200 |
| cases | cumulative | +2 | 11,216 | 11,374 | **11,507** | 11,662 | 11,933 |
| cases | cumulative | +3 | 11,507 | 11,770 | **12,000** | 12,284 | 12,808 |
| cases | cumulative | +4 | 11,760 | 12,144 | **12,499** | 12,948 | 13,816 |
| deaths | new | +1 | 171 | 216 | **257** | 332 | 600 |
| deaths | new | +2 | 152 | 206 | **256** | 329 | 579 |
| deaths | new | +3 | 133 | 194 | **255** | 343 | 572 |
| deaths | new | +4 | 116 | 183 | **254** | 357 | 589 |
| deaths | cumulative | +1 | 5,297 | 5,342 | **5,383** | 5,458 | 5,726 |
| deaths | cumulative | +2 | 5,485 | 5,579 | **5,682** | 5,866 | 6,054 |
| deaths | cumulative | +3 | 5,660 | 5,826 | **5,996** | 6,173 | 6,438 |
| deaths | cumulative | +4 | 5,819 | 6,064 | **6,270** | 6,499 | 6,912 |

(The CSV carries all nineteen quantile columns; the five shown are the ones a reader checks first. The organic death
quantiles, printed by the script, are 167 / 240 / 341 at +1 and 114 / 246 / 532 at +4 for q05 / q50 / q95.)

**Why this path.** Seven weeks of oscillation between 383 and 508 around a mean of ~468, the last step −7 % after three
+4.5 % steps, all within one noise sd of each other; a flat daily profile with Nord-Kivu's data visibly incomplete at the
week's end; positivity 11–21 % on sample volume down 12 %; Rt 1.13 (0.84–1.51) in the published model with Nord-Kivu (44 %,
P(R > 1) 77 %) pulling up and capacity-bound (85–90 % beds, 179 confirmed patients outside CTEs) and Ituri (48 %, 55 %; Mandima
25 %) easing; and the field reads — "la baisse, sur un plan général" (incident manager, 2 Nov) against "flambée" at Oicha, Beni
"saturés" and "we are not winning so far" (Africa CDC) — which this run treats as a plateau with Nord-Kivu replacing Ituri as
the engine. Against the published model's one-week median of 668 (90 % 497–922, for 31 Oct – 6 Nov, made on data to 30 Oct):
that stream's case medians have run high at every release (bias +0.39), its 25 Oct forecast for the week to 1 Nov was 564
against 472, and its validation on the 30 Oct build fitted the harmonised death total, so its central value is not adopted;
its Rt interval is what keeps `G_LONGRUN` at zero rather than negative, and its 90 % interval overlaps this run's (347–668) at
the top. The four-week increment median is **1,967** cases (90 % 1,228–3,284) against the flat-at-483 null of 1,931 and the
previous run's 2,050.

**Interval width across horizons.** The 90 % band on new cases is ×0.72–1.38 of the median at +1 and ×0.46–2.20 at +4:
the growth-rate random walk compounds (the sd of the cumulative log-growth grows roughly as √k × 0.10 on top of the g₀
uncertainty of 0.13), while the observation-noise share of the width is roughly constant. For cumulative counts the
*relative* width narrows with the anchor in the denominator (10,879–11,200 at +1 is ±1.5 %; 11,760–13,816 at +4 is ±8 %)
even as the absolute width grows, because the anchor is observed this week. **Deaths are wider and right-heavy**: the
organic band is ×0.70–1.42 at +1 (smaller NB size, ratio uncertainty), and the revision mixture puts a second mode ~314 above
it carrying 20 % of the mass at +1 (the hi50 → hi60 step 332 → 434 in the CSV is where the mixture's upper mode begins) and
45 % by +4 (where, spread over four possible landing weeks, it widens the band rather than splitting it: 116–589 for +4 new
deaths, 5,819–6,912 cumulative). The case bands are near-symmetric in log space; no skew is imposed beyond the mixtures' own.

**Reported death-to-case relationship.** On the organic path the implied cumulative CFR drifts 48.7 % → 48.5 % (the weekly
ratio 0.506 against the cumulative 0.487); with the revision mass the +4 cumulative medians give 6,270 / 12,499 = **50.2 %**,
i.e. the median path already carries about half of the harmonisation's 1.5-point CFR step (the harmonised N-0169 printed
51.6 %). The ratio path is held flat inside the observed range 0.46–0.57 of the last four weeks.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases**: 475 → 383 → 487 → 463 → 486 → 508 → 472; log steps −0.22, +0.24, −0.05, +0.05, +0.04, −0.07; seven-week OLS
  slope **+0.019/week** (six-week +0.035, five-week +0.003, four-week +0.010, three-week −0.015); the published model's
  growth rate at 30 Oct is +0.004 to +0.013 per day (30 % CrI; 90 % −0.012 to +0.032), Rt ~1.13 (0.84–1.51), i.e. a doubling
  time of ~36 weeks on the seven-week slope and ~8–25 weeks on the model's central growth (which the reported series does
  not show). Positivity 11–21 % on ~440 samples/day, alerts 2,700–4,000/day, validated suspects 340–560/day. **Current
  regime: plateau** — volatile, 383–640 for fourteen weeks; the last four steps alternate in sign and each is within a noise
  sd. Nord-Kivu (Beni 99, Mutwanga 22, Oicha 19) rising inside a national flat line as Ituri (Mandima 58, Aru 0) eases.
- **New deaths**: 222 → 192 → 224 → 233 → 221 → 285 → 239; log steps −0.15, +0.15, +0.04, −0.05, +0.25, −0.18; seven-week OLS
  slope +0.036/week (the week-33-type spike of week 43 reverted, as it did then); the death series lags cases by roughly a
  week and is noisier (daily 23–45 this week); the week-44 ratio 0.49 is back on the four-week mean. **Current regime:
  plateau** — but with a known, pending +314 step in the *reported* series (§4.1 step 4b) that, if it lands, is read by
  the classifier as a reacceleration of reported deaths in that week and as an excursion thereafter.

`TP_CURRENT_REGIME = "plateau"` for both metrics.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 simulated paths of the *new* reported series (never the cumulative) and
assigns the path at each horizon to exactly one regime by the **net log change at the end of +k relative to now**,
`r_k = log(new_+k / level_now)` with `level_now` = 482.8 (cases) / 252.8 (deaths):

| regime | rule (plateau regime) | reading |
|---|---|---|
| `reacceleration` | `r_k > +TP_PLATEAU_BAND` (= +0.15, i.e. > 561 cases / > 294 deaths) | net upward: the week ends materially above today's level |
| `peak_decline` | `r_k < −0.15` (< 416 cases / < 218 deaths) | net downward: the plateau breaks into a decline |
| `plateau` | `|r_k| ≤ 0.15` **and** an intermediate week left ±`TP_EXCURSION_BAND` (= ±0.30, i.e. < 358 or > 652 cases; < 187 or > 341 deaths) | up-then-down / down-then-up: a substantial excursion that nets to zero |
| `continued_trend` | `|r_k| ≤ 0.15` with no such excursion | the plateau simply persists |

`any_substantial_change = reacceleration + plateau + peak_decline`; `continued_trend = 1 − any_substantial_change`.
Components are rounded to two decimals first and the aggregates are formed from the rounded components, so the identities
hold exactly in the CSV. `TP_PLATEAU_BAND = 0.15` is tied, as in every previous run, to the reported series' own one-step
noise (sd of the weekly log step 0.126); `TP_EXCURSION_BAND = 0.30` is two noise sds. At +1 there is no intermediate week, so
`plateau` is 0 by construction and every inside-band path is `continued_trend`. Probabilities are point-in-time (the
classification is re-done at each horizon), so they need not be monotone in k.

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.56 | 0.44 | 0.00 | 0.22 | 0.22 |
| cases | +2 | 0.37 | 0.63 | 0.03 | 0.29 | 0.31 |
| cases | +3 | 0.24 | 0.76 | 0.06 | 0.34 | 0.36 |
| cases | +4 | 0.17 | 0.83 | 0.07 | 0.37 | 0.39 |
| deaths | +1 | 0.40 | 0.60 | 0.00 | 0.26 | 0.34 |
| deaths | +2 | 0.22 | 0.78 | 0.12 | 0.31 | 0.35 |
| deaths | +3 | 0.12 | 0.88 | 0.16 | 0.35 | 0.37 |
| deaths | +4 | 0.08 | 0.92 | 0.16 | 0.38 | 0.38 |

**Reading.** At +1 the median case path (483) sits on the level (482.8), so the ±15 % band (416–561) holds 0.56 of the paths
and the two tails split the rest evenly (0.22 / 0.22; the +0.010 drift prior is too small to tilt them): one more week of
this series is as likely to break the plateau downward (a Nord-Kivu stoppage, Tchomia / Nia-Nia / Bas-Uélé dark, Ituri's
easing continuing, samples falling) as upward (Beni / Oicha / Mutwanga compounding at full beds, the Nord-Kivu data gap
refilling, the provincial backlog entering). By +4 the compounding random walk has carried 0.76 of the paths out of the band
in one direction or the other (0.37 / 0.39), `plateau` (excursion-and-return) reaches 0.07, and `continued_trend` falls to 0.17
— the arithmetic statement that a seven-week-old plateau in a series with 13 % weekly noise is not expected to still look
like one four weeks on. **Deaths are asymmetric upward and leave the band faster**: `reacceleration` 0.34 against
`peak_decline` 0.26 at +1. Decomposed from the paths (the script's organic death array, classified with the same rule): the organic death
distribution alone (median 240 against a level of 252.8, r = −0.05) gives 0.32 `peak_decline` and 0.18 `reacceleration` at
+1, the same asymmetry as last run; the revision mixture moves 0.20 of the paths at +1 into `reacceleration` (a +314 step
takes a 240 week to 554, r = +0.78), taking 0.06 from the downward tail and 0.10 from the inside-band paths, net 0.34 / 0.26 /
0.40. At +2…+4 the paths on which the revision has already landed and passed are classified
`plateau` (an excursion beyond ±0.30 that nets back inside the band) — which is why the death `plateau` component is 0.12–0.16
against 0.06–0.12 organic and 0.03–0.07 for cases — while the paths on which it lands in that week join `reacceleration`; `continued_trend` for
deaths is therefore only 0.08 at +4. The regimes are defined on the reported series, so this is the correct reading of a
reporting artefact the series is known to be carrying; the organic death dynamics are the same plateau as the cases.

**Against last run**: `any_substantial_change` for cases moves 0.43/0.63/0.75/0.82 → **0.44/0.63/0.76/0.83** (unchanged
within rounding; the drift prior shrank and the level moved 501 → 483); for deaths 0.49/0.66/0.79/0.87 → **0.60/0.78/0.88/0.92**,
the whole difference being the revision mixture.

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every Numbers path, a weekly importation hazard per neighbour and integrates it:

- **Base rate** `base = (SPILL_PRIOR_EVENTS + SPILL_OBS_EVENTS) / (SPILL_PRIOR_CASES + SPILL_OBS_CASES)` = (2 + 1.9) /
  (3,470 + 8,230) = **3.33 × 10⁻⁴ export events per DRC confirmed case** (was 3.47 × 10⁻⁴) — a Gamma-Poisson posterior mean.
  Prior: the Kivu 2018–20 outbreak produced two export events to Uganda in 3,470 cases. Likelihood: this outbreak has produced
  **1.9 weighted events** (unchanged: the Kenyan index 1.0, the Nigerian case 0.5, the Mutwanga patient who died in Uganda 0.4;
  the evidence on each is as set out in the previous run — nothing new on any of them this week) over the ~8,230 confirmed
  cases since Uganda's last import (16 Jul; cumulative ~2,300 then → 10,532 now). No new export event occurred 26 Oct – 4 Nov:
  ECDC (3 Nov) and US CDC (3 Nov) list the same five countries, Kenya's last case was 19/20 Oct, Nigeria's two Yola suspects
  tested negative twice. Uganda's own May–July episode (15 imported + 5 locally acquired confirmed cases, outbreak over
  27 Aug) is *not* counted in the likelihood because it was concurrent with the DRC declaration; it is what defines Uganda's
  destination share and onward-transmission probability.
- **Current weekly hazard** `H_i,now = base × level_cases × SPILL_DEST_SHARE_i × SPILL_PROXIMITY_i`, so Uganda's is
  3.33e-4 × 482.8 × 0.55 × 1.3 = **0.115/week** (a 37 % four-week cumulative probability on a flat DRC path before the
  realised exposures; last run 0.124/week). On each path the hazard scales with the simulated national weekly cases (`new_c /
  level_cases`); the provincial mix is held at its current value (the descriptive border shares from `BORDER_PROVINCES` are
  Uganda 0.65, Rwanda 0.16, South Sudan 0.09, Tanzania 0.03, Zambia 0.02, Burundi 0.02, Angola 0.02, CAR 0.01, RoC 0.002).
- **Border-belt proximity multiplier** (`SPILL_PROXIMITY`; 1.0 unless named). The hazard is proportional to *national*
  weekly cases, so a change in *where* the cases are relative to a border is invisible to it; this factor carries what changed
  inside the national count. The script computes the border belt's share of national incidence from `BORDER_BELT_WEEKLY`:
  Uganda's belt (Mutwanga, Aru, Mahagi, Ariwara, Tchomia) fell from **8.5 % of national incidence in week 43 to 4.9 % in week
  44** (Mutwanga 20 → 22, Aru 13 → 0, Tchomia 9 → 1, Mahagi 1 → 0); South Sudan's (Aru, Dungu, Watsa) 2.6 % → 0; CAR's (Wapinda,
  Dakwa, Yakoma, Bosobolo) 0.2 % → 0.6 % (Yakoma 0 → 3). The multipliers are **Uganda 1.3 (kept), CAR 1.4 (was 1.3), South Sudan
  1.0 (was 1.1)**. Uganda is kept at 1.3 although its belt share halved, because the Kasindi front is the outbreak's most direct
  exposure to any border: 29 confirmed / 16 deaths in the two border health areas (Lubiriha, La Frontière) on 30 Oct, **two
  positive patients escaped from care and lost to follow-up**, no CTE in the commune until Bulongo opens, 11 Mutwanga cases on
  the anchor day; against it, the border "reste fermée aux Congolais", a joint Kasindi–Bwera coordination centre with Ugandan
  specialists on site, and a fourth Uganda-run unit at Bulongo — flow is cut, detection of what crosses is raised. CAR rises
  because a second Ubangi-river zone (Yakoma) is now confirmed without laboratory or CTE and the Wapinda escapee is still at
  large; South Sudan's multiplier is retired because Aru went silent (0 cases, one in-care death).
- **Destination shares** (`SPILL_DEST_SHARE`, sum to 1 over the nine neighbours plus "other"):

| destination | share (was) | rests on |
|---|---|---|
| Uganda | 0.55 (0.55) | the only neighbour with realised precedent (2019 ×2; 2026 ×15 imports) and the staging country of both October exports; Mutwanga 22 (11 on 1 Nov), Kasindi's border health areas 29 / 16 with two escapees; shaded by the closed border, the 25 Oct measures, Ugandan teams at Kasindi and the fact that both October exports were *confirmed* outside the neighbour set; Aru and Tchomia quiet this week |
| other | 0.10 (0.11) | Kenya-type and Nigeria-type air exports and medevacs: one or two realised events in five weeks, none this week |
| South Sudan | 0.09 (0.09) | Aru silent but the Ania cluster's contacts are in their window; Wamba 14, Pawa 7, Rungu 3, Isiro 6 in Haut-Uélé; Morobo's two samples pending; > 5,000 crossings via Nabanga; readiness 72.5 % with burial transport missing in 13 of 15 priority counties |
| Central African Republic | 0.09 (0.08) | **Yakoma, a second Nord-Ubangi zone on the Ubangi, 3 confirmed (28 Oct)**; the Wapinda escapee at large since 24 Oct; no CTE or isolation space in the province, alert data "ND"; CAR's own read: "> 1 500 km et poreuse", "jamais totalement prêts"; Priority 1B |
| Rwanda | 0.06 (0.06) | Goma–Gisenyi very high volume but restricted (DRC travellers denied entry); Goma no case since 10 Oct; Kayna 0 of 141 contacts seen but no case; Alimbongo 1 this week, Lubero 2; Sud-Kivu silent |
| Republic of the Congo | 0.04 (0.04) | Ubangi river corridor from Nord-Ubangi (two zones now) and Sud-Ubangi (silent, approaching 42 days); Likouala floods with Ebola prevention alongside; Priority 1B |
| Burundi | 0.03 (0.03) | Sud-Kivu silent since 29 May; Kavimvira / Kalundu / Baraka PoEs without isolation facilities; no October item |
| Tanzania | 0.02 (0.02) | Priority 2; CMO 21 Oct "no Ebola in Tanzania"; nothing after 22 Oct |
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
  - **Nigeria case / possible Ugandan acquisition**: 0.04 → **0.02** (a further week with no Ugandan case; "Uganda remains
    Ebola-free"; the West Nile relatives' 21-day windows from early October closing; Uganda has published no contact count for
    her), timing (0.35, 0.65, 0.85, 1.00).
  - **Kasindi escapee of 12 Oct**: import 0.02 → **0.01**, local 0.02 → **0.01** (three more weeks of Ugandan silence after the
    Kasese denial).
  - **Kasindi escapees of 30 Oct (new)**: two confirmed patients from Kasindi's border health areas "se sont échappés" and are
    lost to follow-up (Mutwanga MCZ via Radio Moto, 30 Oct) — at the Mpondwe crossing, with the border closed to Congolese but
    porous (the Kenyan index "crossed illegally"): P(either is confirmed in Uganda by +4) **0.03**, front-loaded (0.40, 0.75,
    0.95, 1.00); P(a Uganda-confirmed secondary case from them) **0.02** (0.25, 0.60, 0.85, 1.00).

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.152 / 0.277 / 0.376 / 0.454 | 0.030 / 0.082 / 0.125 / 0.159 |
| Central African Republic | 0.020 / 0.041 / 0.062 / 0.083 | 0.003 / 0.012 / 0.022 / 0.031 |
| South Sudan | 0.015 / 0.030 / 0.045 / 0.060 | 0.002 / 0.009 / 0.016 / 0.023 |
| Rwanda | 0.010 / 0.020 / 0.030 / 0.041 | 0.001 / 0.003 / 0.006 / 0.008 |
| Republic of the Congo | 0.007 / 0.013 / 0.020 / 0.027 | 0.001 / 0.004 / 0.006 / 0.009 |
| Burundi | 0.005 / 0.010 / 0.015 / 0.021 | 0.001 / 0.003 / 0.005 / 0.007 |
| Tanzania | 0.003 / 0.007 / 0.010 / 0.014 | 0.000 / 0.002 / 0.003 / 0.004 |
| Zambia | 0.002 / 0.003 / 0.005 / 0.007 | 0.000 / 0.001 / 0.001 / 0.002 |
| Angola | 0.002 / 0.003 / 0.005 / 0.007 | 0.000 / 0.001 / 0.001 / 0.002 |
| **ANY_NEIGHBOUR** | **0.203 / 0.363 / 0.484 / 0.575** | **0.038 / 0.113 / 0.175 / 0.228** |

**How the DRC trajectory enters each neighbour's number.** Every hazard is proportional to the simulated national weekly
cases on that path, so the flat central path leaves the four-week cumulative hazard at its current-level value and the
`reacceleration` tail (0.22–0.39 of paths) is where most of the importation mass sits; the `peak_decline` tail lowers it.
Uganda is driven by Nord-Kivu + Ituri (Beni, Oicha, Mabalako; Mutwanga/Kasindi at the crossing, now the only active belt zone;
Aru and Tchomia quiet), Rwanda by southern Nord-Kivu (Kayna silent, Alimbongo 1, Lubero 2) and Sud-Kivu (silent); South Sudan
by Haut-Uélé (Wamba, Pawa, Isiro, Rungu) and northern Ituri (Aru, silent); CAR and RoC by Nord-Ubangi's two zones, Bas-Uélé
and Sud-Ubangi (silent). Uganda's numbers decompose as: base hazard 0.115/week (0.109 at +1 → 0.369 at +4 on a flat path) ⊕
30 Oct escapees import 0.012 → 0.03 ⊕ their local 0.005 → 0.02 ⊕ 12 Oct escapee 0.005 → 0.01 (+ local 0.005 → 0.01) ⊕ Nigeria-chain
residual 0.007 → 0.02.

**What moved versus last run.** Uganda's `imported_case` is nearly unchanged (0.157 → **0.152** at +1; 0.465 → **0.454** at
+4): the lower base rate (more cases, no new event) and lower level take ~7 % off the base hazard, the faded October
exposures take a little more, and the two new Kasindi escapees put most of it back. `ANY_NEIGHBOUR` imported_case at +4 is
0.575 (last run 0.589); CAR rises 0.075 → **0.083** on Yakoma; South Sudan falls 0.071 → **0.060** (Aru silent, multiplier
retired); every other neighbour is within ±0.004 of last run. **Drivers not assessed**: whether the two Kasindi escapees have
been found (no report by the cutoff); the Morobo (South Sudan) sample results; whether the Wapinda escapee has crossed the
Ubangi; Uganda-side contact numbers for the Nigerian case; any Ugandan alert-test count; IOM flow monitoring after July;
any CAR, Rwandan, Burundian, Congolese, Zambian or Angolan October–November surveillance statement (none found); whether the
Nabanga crossings into South Sudan carry anyone from an affected zone (the source area, Ibba County's hinterland, faces
Haut-Uélé's quiet north).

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
| epiforecasts `p_drc_national` (confirmed-pipeline ascertainment) | 0.58 (unchanged) | 0.50 | 30 % CrI 0.522–0.634, 60 % 0.466–0.699, 90 % 0.39–0.826; cumulative infections 15,648–31,895 (90 %), 30 % 20,566–24,264 (build 3 Nov, data cut 30 Oct) |
| epiforecasts onset-triangle ascertainment | 0.39 (was 0.40) | 0.55 | "median modelled onset ascertainment" 30 % 0.36–0.425, 90 % 0.266–0.546 |
| MoH "confirmed = one third of all cases" | 0.35 | 0.60 | AP, 13 Oct; no newer statement |
| chain visibility | 0.36 (unchanged) | 0.60 | Africa CDC / AP (31 Oct): "about 80 % of new cases are coming from outside the chain of monitored contacts" (benchmark ≥ 95 %); contact follow-up 84.0–87.2 % with Ituri's figures copied from 30 Oct; Nord-Kivu 79.0 %, Beni 64.7 %, Kayna 0 of 141, Bunia 78.7 %, Tshopo 66.6 %; 33 % of week 44's cases confirmed post mortem |
| alert cascade | 0.48 (was 0.50) | 0.50 | INSP SE41: 61.2 % of validated alerts tested × ~0.75 share of true cases that raise an alert; week 44: 99 suspects uninvestigated on 30 Oct (86 Nord-Kivu), 266 alerts unverified on 27 Oct, Nord-Kivu alerts halved to the Sunday; Nia-Nia surveillance suspended; Bafwasende suspended with chains forming; Bas-Uélé and Tshopo strikes; Kasenyi CTE dark; Kisangani laboratory shortage; samples down 12 % |
| CFR coherence | 0.60 (unchanged) | 0.50 | observed confirmed CFR 48.7 % (51.6 % if harmonised), delay-corrected 49.3 % (45.1–54.2) on the harmonised series, structural 51.1 % (39.8–63.2) vs the HCW cohort 28 % (Uganda-run units 15–18 %) and historical BDBV 30–50 %; given death reporting ~0.8, a true CFR of 35–45 % implies rr_c ≈ 0.6–0.75 |

**Deaths** (`UR_SIGNALS_DEATHS`):

| signal | implied rr | logit sd | rests on |
|---|---|---|---|
| epiforecasts `death_ascertainment` | 0.89 (unchanged) | 0.45 | 30 % 0.877–0.915, 90 % 0.797–0.952 (fitted on the harmonised 5,372; the +314 are pending reports, not never-reported, so they do not move this signal) |
| community-death capture | 0.66 (was 0.68) | 0.50 | 65 % of week 44's confirmed deaths were community deaths (87 % on 1 Nov); DON 622: 307 of 482 (64 %); Ituri EDS 55–73 % done, 11–16 swab failures/day; Nord-Kivu 37–48 EDS postponed daily; Tshopo "la plupart des corps ne sont pas écouvillonnés"; Bas-Uélé EDS 0; the Nord-Kivu provincial ledger 10 % above the INSP death table; Mandima's ledger 328 vs INSP ~230; Bankoko's 26 unconfirmed community deaths; community deaths "signalés" in Bunia after the Elikiya closure; an unswabbed or un-alerted community death is never counted (DRC reports zero probable deaths) |
| CFR coherence | 0.68 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ≈ 0.5 and true CFR 35–45 % |

Signals that could **not** be assessed: any serosurvey; health-service utilisation after June; the share of suspected cases
never tested after the SE41 window; deaths still pending among recent cases (handled by the lag mix in Numbers, not here);
the composition of the Nord-Kivu provincial surplus and of the +314 harmonised deaths (confirmed deaths of confirmed cases
awaiting allocation — pending, hence late reporting — or reclassified deaths); Nord-Ubangi's alert data ("ND" every day);
the Bankoko cluster's test status.

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.314 | 0.405 | **0.475** | 0.545 | 0.640 |
| cases | underreporting_rate | 0.360 | 0.455 | **0.525** | 0.595 | 0.686 |
| cases | underreporting_factor | 1.56 | 1.84 | **2.11** | 2.47 | 3.18 |
| deaths | reporting_rate | 0.632 | 0.727 | **0.783** | 0.832 | 0.885 |
| deaths | underreporting_rate | 0.115 | 0.168 | **0.217** | 0.273 | 0.368 |
| deaths | underreporting_factor | 1.13 | 1.20 | **1.28** | 1.38 | 1.58 |

Posterior logit mean/sd: cases −0.106 / 0.413; deaths +1.286 / 0.456 (computed from the signal tables above by
`reporting_rate_draws`).

**Reading and reconciliation.** The case rate moves 0.479 → **0.475**: the model's ascertainment is essentially unchanged on
fresh data; the alert cascade (strikes, dark zones, fewer samples) pulls down a little. Death reporting moves 0.789 →
**0.783** on the community-death channel (more postponed EDS, Tshopo and Bas-Uélé barely swabbing, two local ledgers above the
national one). Implied true burden at the anchor: 10,532 / 0.475 ≈ **22,200 infections** (inside the model's 30 % CrI
20,566–24,264 at the 30 Oct cut) and 5,126 / 0.783 ≈ **6,550 deaths**, an **implied true CFR of 29.5 %** — at the low end of the
historical BDBV range (30 % in 2007, 50 % in 2012) and consistent with the health-worker cohort's 28 %. If the harmonisation
is real, 314 further confirmed deaths exist and are pending; they belong to late reporting (§8, §9.3), and on their arrival
the *reported* death count rises without the true count changing — i.e. the death reporting rate as nowcast here (ever
reported ÷ true) already counts them as eventually reported.

---

## 8. Late reporting (recent-week backfill, cohort = week 44 by onset / by date of death)

### 8.1 Method

`simulate_late` draws, for each of 40,000 scenarios, a delay distribution and simulates a cohort of 400 *eventually
reported* events whose occurrence dates are uniform over the seven days of the week; it then computes the share reported
by the week's end and by 7, 14, 21, 28 days after it. `unreported_this_week` = 1 − share reported by day 0;
`late_report_fraction_+k` = share arriving during week +k; `still_unreported_+k` = share not yet reported at the end of week
+k. On every scenario `unreported_this_week = Σ late_+k + still_+4` and `still_+k = unreported_this_week − Σ_{j≤k} late_+j`
hold exactly; the CSV quantiles are taken across scenarios, so the identities hold only approximately for the medians (the
script prints the gap: +0.008 for cases, +0.010 for deaths). Never-reported cases are excluded by construction — they belong
to §7.

Delay for **cases** (onset → confirmed report), all named parameters:

- Fast component: Gamma with mean `LR_CASE_DELAY_MEAN = 7.0` days (unchanged; scenario-varied by `exp(N(0, 0.15))`) and shape
  `LR_CASE_DELAY_SHAPE = 2.2`. Rests on the published model's refreshed estimates (data cut 30 Oct): **"share of eventual
  reports within 7 days of onset" 30 % 0.543–0.559, 90 % 0.517–0.585** and report-to-laboratory-receipt 3.6–6.0 days (30 %
  4.6–5.1); the mixture below reproduces a 7-day share of ~0.55 (simulated by the script's parameters).
- Backlog component: with scenario probability `LR_CASE_BACKLOG_P = 0.10` (was 0.09; varied ×`exp(N(0, 0.5))`) the delay is
  instead Gamma(2, mean `LR_CASE_BACKLOG_MEAN = 21` days): retrospective investigation of community clusters and data
  harmonisation — the Nord-Kivu PEC completeness of 71–79 % at the anchor with Beni, Butembo and Musienene missing, the Kasenyi
  CTE not reporting, the Nia-Nia strike (confirmations deferred, not lost), Bafwasende's suspended response and its two
  confirmed escapees, the Kisangani laboratory buffer shortage and Beni's PCR-kit shortage, the +3 silent Yakoma entry, the
  Nord-Kivu provincial ledger above the national table. Late confirmations enter the INSP series as *new* cases on the entry
  date, so they never revise the truncated week — the right-truncation is invisible on the report-date basis and must be read
  on the onset basis, which is what this block does.

Delay for **deaths** (death → confirmed-death report): fast Gamma mean `LR_DEATH_DELAY_MEAN = 3.3` (×`exp(N(0, 0.20))`),
shape 1.6; backlog p = **0.10** (was 0.08), mean **21** days (was 18). In-care deaths of confirmed cases (35 % of deaths this
week) are reported the next day; community deaths are confirmed by post-mortem swab in 1–4 days, with the EDS tables'
postponed burials (Nord-Kivu 37–48 every day, Ituri 11–16 swab failures/day) as the visible queue. The backlog share and mean
rise because the Ituri harmonisation showed that confirmed deaths in CTEs can sit for weeks "en cours de ventilation" before
entering a zone's table — and, for the +314, the national one; those are deaths of earlier cohorts, but the channel that
produced them is open to the week-44 cohort too. Deaths remain **faster** than cases (7-day share 0.85): a death is an event
with a swab, an onset is a date recalled at investigation.

Signals not assessed: INSP's onset-basis curve carries no cumulative *n*, so the level of the onset triangle cannot be
measured from the primary source; the 14/21/28-day shares are not published by the model (only the 7-day share), so the tail
shape is this run's; a Nord-Kivu stoppage inside the +1 week would shift confirmations into +2 without changing the cohort's
eventual total; whether the Kasenyi and Bafwasende confirmations of this week are deferred or lost.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.675 | 0.730 | **0.765** | 0.797 | 0.840 |
| cases | late_report_fraction | +1 | 0.422 | 0.465 | **0.490** | 0.512 | 0.542 |
| cases | late_report_fraction | +2 | 0.110 | 0.150 | **0.177** | 0.205 | 0.245 |
| cases | late_report_fraction | +3 | 0.022 | 0.037 | **0.050** | 0.065 | 0.093 |
| cases | late_report_fraction | +4 | 0.005 | 0.012 | **0.018** | 0.027 | 0.042 |
| cases | still_unreported_fraction | +1 | 0.165 | 0.225 | **0.272** | 0.320 | 0.397 |
| cases | still_unreported_fraction | +2 | 0.042 | 0.068 | **0.093** | 0.120 | 0.170 |
| cases | still_unreported_fraction | +3 | 0.015 | 0.027 | **0.040** | 0.055 | 0.088 |
| cases | still_unreported_fraction | +4 | 0.007 | 0.015 | **0.022** | 0.032 | 0.052 |
| deaths | unreported_this_week | 0 | 0.382 | 0.450 | **0.500** | 0.550 | 0.620 |
| deaths | late_report_fraction | +1 | 0.302 | 0.353 | **0.388** | 0.420 | 0.462 |
| deaths | late_report_fraction | +2 | 0.020 | 0.035 | **0.050** | 0.070 | 0.103 |
| deaths | late_report_fraction | +3 | 0.005 | 0.013 | **0.020** | 0.030 | 0.047 |
| deaths | late_report_fraction | +4 | 0.002 | 0.007 | **0.012** | 0.020 | 0.032 |
| deaths | still_unreported_fraction | +1 | 0.050 | 0.078 | **0.105** | 0.140 | 0.208 |
| deaths | still_unreported_fraction | +2 | 0.020 | 0.037 | **0.052** | 0.075 | 0.123 |
| deaths | still_unreported_fraction | +3 | 0.010 | 0.022 | **0.032** | 0.047 | 0.078 |
| deaths | still_unreported_fraction | +4 | 0.005 | 0.012 | **0.020** | 0.030 | 0.050 |

**Reading.** Three-quarters of the week-44 onset cohort's eventual confirmed reports had not been made by Sunday 1 Nov —
because with a mean onset-to-confirmation delay of ~7 days an onset on the Thursday of the week has roughly a one-in-four
chance of being confirmed by Sunday and an onset on the Sunday almost none. Half the cohort arrives during the +1 week,
another 18 % in +2; 2.2 % arrives after four weeks (the backlog component, up from 2.0 %). Deaths are far less truncated (50 %
unreported at week end, 10 % after one more week; the larger death backlog raises `unreported_this_week` 0.485 → 0.500 and the
+4 tail 1.0 % → 2.0 %). The right-truncation magnitude is large in fraction terms but modest in *count* terms for the
report-date series the Numbers block forecasts, because the report-date series is by construction complete (see §9.4).

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points
Same 40,000 paths. The regime probabilities in §5 are the shares of paths whose *new* reported cases (deaths) at the end of
+k fall in each regime zone; the median is never classified alone. Check: at +1 the median case path (483) has
r = log(483 / 482.8) = 0.000, inside the ±0.15 band, and `continued_trend` (0.56) is indeed the largest component; at +4
the median (490) has r = +0.015, still inside the band, but `continued_trend` is only 0.17 because the band holds the median
and little else once the random walk has compounded — the two tails (0.37 / 0.39) are the distribution's spread, not a
directional call. For deaths the mixture median at +1 (257) has r = +0.017, inside the band, while the organic median (240)
has r = −0.051; the `reacceleration` component (0.34) is the organic upper tail (~0.14) plus the 0.20 revision mass, and the
`plateau` component at +2…+4 (0.12–0.16) is the revision's excursion netting back — both are what the Numbers distribution
says about the reported series, which is what the regimes are defined on.

### 9.2 Numbers ↔ Underreporting
The Numbers block forecasts *reported* counts under **stable ascertainment** over the four weeks for cases: no trend is
imposed on the reporting rate and none is in the data (positivity swings but sample volume moved 505 → 440/day without a
trend over the plateau, contact follow-up has sat at 84–87 % for a week, alert volume is flat; the detection-raising and
detection-suppressing events of §2.5 are of the size of the shock mixture, not of a trend, and the two that could become
trends — a Nord-Kivu stoppage and the Nord-Kivu backlog entering — point in opposite directions). For deaths, ascertainment
is stable on the organic path, and the one *change in reporting over the window* that is known — the pending +314 — is
carried explicitly by the revision mixture rather than by a trend. The organic death-to-case ratio in Numbers (0.506) is the
*reported* ratio, consistent with the ascertainment pair: true CFR × rr_d / rr_c = 0.295 × 0.783 / 0.475 = 0.486 — the reported
cumulative ratio (48.7 %) is reproduced from the underreporting pair (the two blocks were built to agree on this identity);
the weekly path ratio sits 2 points above it because the four-week window includes the 0.57 week. If the revision lands, the
reported cumulative CFR steps to ~50–51 % with no change in the true CFR: it is a change in death *capture* (late allocation
of confirmed in-care deaths), exactly the community-death / CTE channel in §7 and §8, not in lethality.

### 9.3 Late reporting ↔ Underreporting
The two partition the cohort's missing reports: §7 covers reports that never arrive (52 % of true cases, 22 % of true
deaths at the median), §8 the delay among the 48 % / 78 % that do. Implied share of the week-44 cohort's **true** cases
reported by +k, `reporting_rate × (1 − still_unreported_+k)` at the medians (printed by the script): **0.35 / 0.43 / 0.46 /
0.46** (cases); **0.70 / 0.74 / 0.76 / 0.77** (deaths). Plausible: by a month after the week the reported count of that week's
onsets is essentially its permanent value, about half of the true onsets; the deaths of that week are ~three-quarters counted
within a week. The +314 harmonised deaths are the same partition applied to earlier cohorts: confirmed deaths that exist in
the Ituri CTE registers, i.e. inside the "ever reported" 78 %, whose national entry is delayed — late reporting, not
underreporting.

### 9.4 Late reporting ↔ Numbers
The Numbers block is on the report-date basis, on which INSP's cumulative is complete every day (silent subtractions of
12 and 21 Oct, a silent +3 on 28 Oct and a +314 that lived for one report are all inside the shock and revision mixtures).
Backfill of week-44 onsets shows up in Numbers as *new* reports in the +1 and +2 weeks: at the medians, 0.49 × (eventual
week-44 onset reports) arrives in +1, i.e. roughly half of the 483 forecast for +1 is late confirmation of week-44 onsets —
which is why the +1 week's reported count is largely determined by onsets that have already happened, and why one week
cannot settle whether Nord-Kivu's rise outweighs Ituri's easing. The −7 % week is read in this light: Nord-Kivu's
end-of-week data gap (PEC 71–79 %, Beni / Butembo / Musienene missing, 86 uninvestigated suspects) means some confirmations
of late-week onsets are simply not yet in the table and arrive in +1 — the level blend (0.7 / 0.3) and the symmetric shock
carry that; the backlog assumption (10 % of cases and deaths confirmed > 2 weeks after the event) is the same one that
motivates the reporting-shock mixture in Numbers (`P_SHOCK = 0.15`), and the death-backlog channel is the same one that
produced the +314.

### 9.5 Spillover ↔ the rest
Same anchor (1 Nov), same paths, same hotspot read: Ituri 48 % / Nord-Kivu 44 % of the last two weeks' incidence, both inside
the plateau with Nord-Kivu now the engine (Beni, Oicha, Mabalako, Mutwanga at the crossing) and Ituri easing outside Beni's
catchment; the Nord-Kivu–Ituri border belt (53 % of the week) and its eastern edge — Mutwanga/Kasindi, with two escapees —
is what the proximity multiplier carries into Uganda's hazard; Aru's silence retires South Sudan's multiplier; Nord-Ubangi's
second zone (Yakoma) and the Wapinda escapee raise CAR; Alimbongo and Lubero (1 and 2 cases) the nearest foci to the Rwanda
corridor, Kayna silent. The flat central path leaves every neighbour's four-week hazard near its current-level value; the
`reacceleration` tail of §5 is where the importation mass concentrates. Uganda's local_transmission (0.16 at +4) sits below
its imported_case (0.45) by the factor ONWARD_P × lag structure plus the realised exposures, and ANY local (0.23) < ANY
imported (0.58). The death-revision mixture does not enter Spillover (hazards scale with cases).

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** 16 rows; header exact; all 19 quantile columns non-decreasing within every row; non-negative integers;
  cumulative ≥ anchor at every quantile and non-decreasing across horizons; `+1` cumulative = anchor + `+1` new at every
  quantile (10,532 + 347 = 10,879 … 10,532 + 668 = 11,200; 5,126 + 171 = 5,297 … 5,126 + 600 = 5,726).
- **Turning points** 40 rows; `continued_trend + any_substantial_change = 1` and
  `any_substantial_change = plateau + peak_decline + reacceleration` exactly at every metric × horizon; regimes derived from
  the Numbers paths; non-monotone across horizons where the paths say so.
- **Spillover** 80 rows; non-decreasing in k; `local ≤ imported` everywhere; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at every
  event × horizon on the rounded values (e.g. imported +4: max 0.454 ≤ 0.575 ≤ 0.714).
- **Underreporting** 6 rows; each quantity's quantiles ordered; `underreporting_rate` = 1 − flipped `reporting_rate` and
  `underreporting_factor` = 1 / flipped `reporting_rate` within rounding; `reporting_rate` ∈ (0, 1].
- **Late reporting** 18 rows; fractions ∈ [0, 1]; `still_unreported` non-increasing in k and ≤ `unreported_this_week` at
  every quantile; identities exact on every scenario, median gaps +0.008 / +0.010.
- Shared frame: `forecast_date` 2026-11-04, `anchor_date` 2026-11-01, `days_from_anchor` 7/14/21/28, horizon dates
  identical across the four horizon-bearing CSVs; `current_week_ending` 2026-11-01; `country` = `DRC`,
  `source_countries` = `DRC`. `python3 scripts/validate_forecasts.py` (the repository's validator for the runs to
  2026-09-22) still passes for those nine runs.

---

## 11. Limitations

1. **The death series has a pending +314 revision of uncertain status.** The run anchors on the un-harmonised 5,126 (the
   series the scores read) and carries the re-application as a 20 → 45 % cumulative probability with a fixed size; if INSP
   re-applies it in +1 the realised new deaths (~550) sit at this run's hi70–hi80, if it never re-applies the death medians
   are ~17 high at +1 and the 80–90 % upper bounds are far too wide. A re-done exercise could also land at a different size or
   touch cases (not modelled).
2. **Seven weeks of plateau with alternating steps.** The series has reverted from every apparent trend this quarter, so
   `SHRINK_TREND = 0.5`, `G_LONGRUN = 0`, a seven-week trend window and a ±15 % band that holds only 0.56 at +1; if Nord-Kivu's
   growth (model P(R > 1) 77 %, beds at 90 %) is real and Ituri's easing stalls, the central path is ~5 % low by +2 and ~10 %
   by +4, inside the 50 % band at +2 and at its edge by +4.
3. **The anchor week ends with a Nord-Kivu data gap** whose cause is unknown (the unions' strike notice expired that week and
   no report says whether it began). A stoppage would print the +1 week low and +2 high; the level blend and the symmetric
   shock are the hedge, not a directional call.
4. **The +1 and +2 windows carry named one-off events** (Tchomia / Kasenyi, Nia-Nia, Bas-Uélé and Tshopo strikes, Bafwasende,
   the Kisangani laboratory, the Elikiya closure, the Nord-Kivu backlog) whose net sign on *reported* counts is not known;
   `P_SHOCK = 0.15` is symmetric by design.
5. **Nord-Kivu is at 85–90 % bed occupancy** with Beni's CTEs at 80 for 60 beds, 179 confirmed patients outside standardised
   structures, pupils among the sick, Oicha and Mutwanga rising and two Kasindi escapees: the one province where a step
   change upward would not be an artefact.
6. **No serosurvey.** Every underreporting signal is surveillance-derived and shares blind spots; `UR_EXTRA_SD` is the
   acknowledgement, not a measurement. The published model's ascertainment is refreshed but is itself a model output, and its
   3 Nov build fitted the harmonised death total.
7. **The onset triangle's level is not measurable** from INSP; the late-reporting shape beyond 7 days is this run's.
8. **Spillover rests on a base rate** from one prior outbreak and 1.9 weighted export events whose weights have not moved
   this week for lack of new evidence; the proximity multipliers are judgmental (Uganda's is held at 1.3 against a belt share
   that halved, on the strength of the Kasindi escapees); Uganda has published no alert or contact counts, so its clean sheet
   is attested by its ministers, WHO, ECDC and US CDC rather than evidenced; South Sudan's Morobo samples were pending at the
   last report. Kenya and Nigeria are outside the neighbour set, so their clusters enter only through the base rate and the
   Uganda residual.
9. **The published model's confirmed-case stream is biased high** (pooled bias +0.39; its one-week-ahead for the week to
   1 Nov was 564 against 472) and its latest build is on data to 30 Oct; its Rt and ascertainment are used as signals, never
   as anchors.
10. **Structural**: the late-reporting block and the underreporting block are linked only through the reconciliation in
    §9.3; the "recoverable" cohort is defined as eventually-reported, so `still_unreported_+4` is a pure delay tail (2.2 %).

---

## 12. Summary

Anchor Sunday 1 Nov 2026: **10,532 confirmed cases / 5,126 confirmed deaths** (INSP N-0171, uploaded 3 Nov, verified from the
PDF and reproduced by ECDC and US CDC on 3 Nov). Week 44 printed 472 / 239 on the cumulative basis (stated 469 / 239; Yakoma's
3 cases entered silently), the seventh week of a volatile plateau (383–508) that gave back its three-week rise: Nord-Kivu
drew level with Ituri (209 vs 220; Beni 99, Mutwanga 22, Oicha 19 at 85–90 % bed occupancy, Beni's CTEs at 80 for 60 beds),
Ituri eased (Mandima 96 → 58, Aru 13 → 0), deaths reverted to a 0.49 ratio, and INSP printed and then silently withdrew a
+314 Ituri death harmonisation that Africa CDC and the published model have already adopted. The published model, on data to
30 Oct, puts Rt at ~1.13 (0.84–1.51) with Nord-Kivu P(R > 1) 77 %; its case stream runs high and the reported series fell 7 %,
so the central path is flat: +1 median 483 new cases (90 % 347–668), four-week cumulative median 12,499 (11,760–13,816);
deaths 257 at +1 (organic 240 plus a 20 % chance of the +314 step; 90 % 171–600) and 6,270 cumulative at +4 (5,819–6,912).
The turning-point block, read off the same 40,000 paths, gives the case plateau 0.56 at +1 with symmetric 0.22 / 0.22 tails
and by +4 a three-way split (0.17 persists, 0.37 breaks down, 0.39 breaks up); for deaths `reacceleration` leads at +1 (0.34
vs 0.26) because the revision step is a reacceleration of the *reported* series. Spillover fades the October Uganda exposures,
adds the two Kasindi escapees of 30 Oct, raises CAR on the Yakoma zone and retires South Sudan's multiplier with Aru's
silence: ANY_NEIGHBOUR imported case 0.20 → 0.58 across the four weeks, Uganda 0.15 → 0.45, CAR 0.08 and South Sudan 0.06 at
+4, every other neighbour ≤ 0.04; no neighbour reported a confirmed case this week. Case reporting is nowcast at 0.48 and
death reporting at 0.78 (implied true CFR 29.5 %), and 77 % of week 44's eventually-reported cases (50 % of deaths) were still
unreported at the anchor, almost all arriving within two weeks. The five deliverables share one anchor, one path set and one
ascertainment pair, and every identity between them is checked in code.
