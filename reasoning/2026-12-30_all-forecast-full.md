# BDBV 2026 DRC outbreak — full forecast, run 2026-12-30

**`forecast_date` 2026-12-30 (Wednesday, ISO week 53) · `anchor_date` 2026-12-27 (Sunday, end of epi week 52) ·
`current_week_ending` 2026-12-27 · horizons +1…+4 = 2027-01-03, 01-10, 01-17, 01-24 (`days_from_anchor` 7, 14, 21,
28) · `country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central African
Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Twenty-second run of this series (previous runs are indexed in `forecasts/all/METHODS.md`). All five CSVs are produced by
**`reasoning/code/forecast_2026-12-30.py`** (numpy only, fixed seed 20261230, 40,000 Monte-Carlo paths);
`python3 reasoning/code/forecast_2026-12-30.py --check` rebuilds them byte for byte and runs the structural self-checks (all
passed). Every number in the CSVs is traceable to a `DATA` row or a named parameter in the `P = dict(...)` block of that
script; this document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-30_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-30_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-30_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-30_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-30_full.csv` | 18 |

---

## 0. Headline

**Fifteenth week of the plateau, a Christmas week that printed flat on the scored series only because two zones' ledgers
were re-based.** Weekly-new confirmed cases on the cumulative (scored) basis: 475 (wk38) → 383 → 487 → 463 → 486 → 508 → 472
→ 458 → 442 → 454 → 480 → 474 → 438 → 431 → **432** (wk52, +0.2 %); confirmed deaths 222 → 192 → 224 → 233 → 221 → 285 →
239 → 228 → 239 → 239 → 250 → 302 → 251 → 244 → **260**. The seven stated 24-hour counts sum to **398 / 243**: the
difference is the **Kayna / Alimbongo harmonisation of 26 Dec** (+33 cases / +14 deaths entered with 0 stated new, −1 death the
next day), one silent Bunia case and four silent Ituri deaths. The anchor Sunday is an observed SitRep: **14,141 confirmed cases
/ 7,139 confirmed deaths at 27 Dec** (INSP N-0227, uploaded 29 Dec 00:14 UTC). Every SitRep N-0221…N-0227 was published, with
holiday lags of up to three days; **no day of the +1 week is observed** (N-0228 was not out at the cutoff). The 493 "à
ventiler" Ituri deaths are unchanged in every table; the +314 harmonisation was not re-applied in fifty-eight reports; but
**harmonisation is visibly active again**, zone by zone ("Les données des zones de santé de Kayna et d'Alimbongo ont été
harmonisées", N-0226 / N-0227; "écarts de compteurs entre tableaux", N-0222).

**The map is Nord-Kivu's, more so.** Nord-Kivu 272 → 284 → **317** (73 % of the scored week; 284 stated = 71 %; **Beni 128, its
highest week ever**, Oicha 32 → 44, Mutwanga 49 → 33, Kalunguta 24, Katwa 23, Kayna 17* and Alimbongo 16* [* re-based],
Butembo 9, Mabalako 6), Ituri 141 → **107** (the lowest Ituri week of the plateau; Bunia 32, Mandima 19, Nizi 15, Mambasa 14,
Lita 11, Rwampara 20 → 7, Mangala 15 → 2), Haut-Uélé 6 → **4** (Isiro 2, Watsa 2 — one "importé de Beni"), Tshopo 0 → **4**
(Kabondo 3, Makiso-Kisangani 1) with the provincial health minister announcing "Ebola confirmed on Kisanga island, Kisangani"
after more than thirty community deaths, not yet in the count. No new zone (69/178; Kibirizi of 22 Nov is still the newest).
Christmas hit the *reporting* system harder than it hit the count: Nord-Kivu's contact, CTE and logistics data were "ND" on 25
Dec and Haut-Uélé's contacts on 26 Dec; samples tested fell 578 → 498 → 470 → 416 (24–27 Dec) with 26–38 Nord-Kivu samples
pending per day on a GeneXpert cartridge and fuel shortage; national contact follow-up fell 80.9 → **71.2 %** (Nord-Kivu 65.4 %,
Beni 60.1 % with 1,107 contacts never seen, **Mutwanga 30.4 %**); the Beni-area points of control (Mavivi, Oicha, Katsana /
Eringeti) have been abandoned since 25 Dec over six to seven months' arrears; FARDC soldiers assaulted the FONER (Mambasa)
PoC team; the Oicha decontamination team, Tshopo's staff and Bas-Uélé's PCI supervisors struck; 15 of 62 Ituri PoC and four
Ituri zones did not report on 27 Dec. The published joint model has not been rebuilt since 22 Dec (data to 18 Dec: Rt
0.85–1.01 at 30 %, "0 of 8 provinces more likely than not growing"; its frozen fit over-predicted for a seventh consecutive
cut-off). No neighbour reported a confirmed, probable or published suspected case; Kenya was declared free on 23 Dec.

**The previous run (2026-12-23) called week 52 within 6 % on the scored series**: +1 median 408 new cases against **432**
realised (ratio 1.059; 50 % band 361–464, inside), +1 deaths 242 against **260** (1.074; 50 % band 213–276, inside); on the
organic series (399 / 247) the ratios were 0.978 / 1.021 — the −3 % Christmas factor was right in direction and too small in
size on the organic count, and the +33 / +14 batch (modelled last run only as symmetric shock noise) made up the difference.
Both turning-point calls realised (`continued_trend`, given 0.56 and 0.57); a death reconciliation step did land (+13 net),
far below the 130–480 size the mixture carried; no neighbour case (ANY_NEIGHBOUR imported 0.121). §3 scores it and §4.1
states what changes: the **level is estimated on an organic series** (the Kayna / Alimbongo batch stripped: 399 / 247) with the
week-52 weight lowered to one half for its holiday gaps (`LEVEL_WEIGHTS` (0.5, 0.5) → 415.0 / 245.5); **retrospective re-basing
batches become an explicit, named mixture for cases and deaths** (`CASE_BATCH_*`, `DEATH_BATCH_*`: 25–30 % per week, median
25 cases / 12 deaths); the trend window grows to fifteen weeks (slope −0.005/week); the attractor is **held at −0.01** on the
organic series' fourth decline; the holiday factor is **0.98 at +1 (New Year) / 0.99 at +2 (4 Jan)**; the large death-revision
mixture is held near last run's (0.05 → 0.19) with its size re-centred at 200; the death ratio moves to the organic four-week
mean **0.590**; Spillover lowers Uganda's belt multiplier 1.5 → 1.4 on a belt share back to 8 %, retires the CAR exposure and
multiplier, moves one point of destination share from CAR to Rwanda for the southern-Lubero re-basing; Underreporting adds a
genomic detection estimate (0.31) and lowers chain visibility, the alert cascade and community-death capture a notch each
(cases 0.43, deaths 0.72); Late reporting raises both backlog shares (0.19 / 0.18).

**Central path**: +1 median **411** new cases (90 % 288–577; organic 403 plus an expected +7 of batches), then 413, 414, 412;
deaths **245** at +1 (organic 238; 90 % 168–388), four-week cumulative medians **15,812** cases (15,184–16,900) and **8,176**
deaths (7,806–8,788). Turning points (plateau regime, ±15 % band): continued plateau 0.54 at +1 falling to 0.16 at +4,
`peak_decline` 0.25 → 0.38, `reacceleration` 0.21 → 0.37; for deaths 0.49 / 0.26 / 0.25 at +1. Spillover: `ANY_NEIGHBOUR`
imported case 0.11 → 0.39 across +1…+4, Uganda 0.08 → 0.29, South Sudan 0.04, Rwanda 0.04 and CAR 0.03 at +4, every other
neighbour ≤ 0.02. Case reporting is nowcast at **0.43** (90 % 0.28–0.59), death reporting at **0.72** (0.56–0.84); 79 % of
week 52's eventually-reported cases (54 % of deaths) were still unreported at the anchor, 46 % (37 %) arriving in the week to
3 Jan and ~4 % after four weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (retrieved 2026-12-30 00:05–00:30 UTC, i.e. at or before the information cutoff; the
newest INSP asset was N-0227, uploaded 2026-12-29 00:14 UTC).

### 1.1 Primary: INSP daily situation reports (national MoH / Institut National de Santé Publique)

| SitRep | reporting date | uploaded (UTC, WordPress media API `date_gmt`) | md5 (first 8) | URL |
|---|---|---|---|---|
| N-0220 (previous anchor) | 2026-12-20 | 2026-12-22 19:58 | 558351e1 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N220_20-12-2026_VF.pdf |
| N-0221 | 2026-12-21 | 2026-12-22 20:06 | 78c95e11 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N221_21-12-2026_VF.pdf |
| N-0222 | 2026-12-22 | 2026-12-24 08:47 | e0bb14a2 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N222_22-12-2026_VF.pdf |
| N-0223 | 2026-12-23 | 2026-12-24 19:55 | 02788e7a | https://insp.cd/wp-content/uploads/2026/12/SitRep_N223_23-12-2026_VF.pdf |
| N-0224 | 2026-12-24 | 2026-12-26 08:10 | be4c8084 | https://insp.cd/wp-content/uploads/2026/12/SitRep_N224_24-12-2026_VF.pdf |
| N-0225 | 2026-12-25 | 2026-12-27 07:57 | b574119f | https://insp.cd/wp-content/uploads/2026/12/SitRep_N225_25-12-2026_VF-2.pdf |
| N-0226 | 2026-12-26 | 2026-12-28 07:15 (re-uploaded byte-identical as `_VF-1` on 29 Dec 00:10) | 949ab4dc | https://insp.cd/wp-content/uploads/2026/12/SitRep_N226_26-12-2026_VF.pdf |
| **N-0227** (anchor) | **2026-12-27** | **2026-12-29 00:14** (newest asset on insp.cd at the cutoff) | 9e81c43c | https://insp.cd/wp-content/uploads/2026/12/SitRep_N227_27-12-2026_VF.pdf |
| N-0228 | 2026-12-28 | **not uploaded** at the cutoff (media API and posts API end at N-0227; `SitRep_N228_28-12-2026_VF.pdf`, `_VF-1`, no-suffix and N229 pattern URLs 404; the INRB-UMIE build of 28 Dec 06:39 UTC ends at 25 Dec) | — | — |
| INSP weekly tables SE48–SE52 | — | only the general IDSR weekly profile for the CNC meeting of 23 Dec (`Repartition_hebdomadaire_des_cas_deces_letalite_SE50_2026.pdf`, uploaded 29 Dec 00:29) exists; no Ebola weekly table after SE47 | — | — |

All eight PDFs (N-0220…N-0227, plus N-0213 as the previous-week baseline) were downloaded from insp.cd via the WordPress
media API, text-extracted with `pdftotext -layout` and parsed programmatically (headline box, Tableau 1 provincial table,
Tableau 2 health-zone table, contact and laboratory tables); the zone tables of every day were dumped to CSV and the
day-to-day seams checked at national, provincial and zone level (§2.1 and §3).

### 1.2 Cross-validation, modelling inputs and context

| source | published | data cut | URL |
|---|---|---|---|
| **INRB-UMIE BDBV2026-Data** (release build 2026-12-28 06:39 UTC; national daily files 18 → 25 Dec = 13,566, 13,637, 13,709, 13,759, 13,828, 13,875, 13,946, 14,001 / 6,800 … 7,066, identical to the SitReps on every day; zone files for 20–25 Dec equal N-0220…N-0225's Tableau 2 for all 66 comparable zones (Wanie-Rukula spelled "Wanierukula"; Dakwa absent; the 493 excluded from the zone file); 26–27 Dec not yet ingested) | 2026-12-28 | 2026-12-25 | https://github.com/INRB-UMIE/BDBV2026-Data |
| **US CDC situation summary** (updated 29 Dec, data as of 27 Dec: DRC **14,141 / 7,139** = INSP N-0227; total 14,172 / 7,143 with Uganda 20 + 1 probable, Kenya 9 / 2, Nigeria 1, France 1; "only DRC has active transmission"; the entry order on DRC / Uganda / South Sudan travellers continues, extended to 18 Mar 2027 per EIG) | 2026-12-29 | 12-27 | https://www.cdc.gov/ebola/situation-summary/index.html · https://eiglaw.com/cdc-extends-ebola-related-travel-restrictions-through-march-18-2027/ |
| **ECDC epidemiological update** (23 Dec: **13,759 / 6,917 "as of 22 Dec"** = N-0221; +367 / +207 since the 17 Dec update; isolated 890, recovered 3,885, contacts 78.6 %; Ituri 8,761 / 4,193 (28/36 zones), Nord-Kivu 4,233 / 2,423 (18/34), Haut-Uélé 615 / 255, Tshopo 121 / 38, Sud-Kivu 3 / 1, Bas-Uélé 13 / 4, Sud-Ubangi 2 / 1, Nord-Ubangi 11 / 2; "data … under continuous review and harmonisation"; "the outbreak in DRC is larger than currently reported"; Kenya declared free 23 Dec; no EU/EEA import or medevac since 17 Dec; next update 7 Jan 2027) | 2026-12-23 | 12-22 | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-12-23 |
| **Africa CDC** situation updates (21 Dec file: DRC 13,637 / 6,843 = N-0219 · 24 Dec file: DRC **13,828 / 6,955** = N-0222, continental 13,859 / 6,959, CFR 50.2 %, Kenya 9 / 2 / 7, Uganda 20 / 2 / 18; no files for 22, 23, 25–29 Dec) · press relays: The Star 25 Dec (same 13,828 / 6,955) · Anadolu 26 Dec ("data as of 24 Dec": 7,021 deaths, CFR 50.3 %, "> 60 % of deaths occur outside Ebola treatment centers"; WHO 24 Dec: four provinces ≥ 42 days without a case, PHEIC maintained) · allAfrica 29 Dec (Africa CDC 28 Dec: 14,032 / 7,070 / 3,972 recovered / 50.4 % = DRC N-0225 + 31 / 4 non-DRC) | 12-21 · 12-24 · 12-25 · 12-26 · 12-29 | 12-19 · 12-22 · 12-22 · 12-24 · 12-25 | https://africacdc.org/download/bundibugyo-virus-disease-outbreak-situation-report-december-24-2026/ (and -21-) · https://www.the-star.co.ke/news/2026-12-25-ebola-death-toll-reaches-6959-as-africa-cdc-calls-for-sustained-response · https://aa.com.tr/en/africa/ebola-death-toll-in-dr-congo-exceeds-7-000/4172038 · https://allafrica.com/stories/202612290141.html |
| **WHO AFRO External Situation Report 31** (data to 13 Dec; week 50 = 437 / 250 vs week 49 474 / 302 (−7.8 % / −17.2 %); weeks 48–50 vs 45–47 cases +2.7 %, deaths +13.3 % "driven entirely by Nord-Kivu"; 7-day average 62/day on 13 Dec vs 68 on 6 Dec "with no sustained downward trend observed over the preceding ten weeks"; community deaths 150/250 = 60.0 % (64.2 % in week 49); 21-day Nord-Kivu 798 (+33.4 %, 57.4 % of national), Ituri 525 (−19.1 %); 41/69 zones active, 19 silent > 42 days; contacts 81.5 % seen (Nord-Kivu 77.6 %); Beni BCZ activities suspended 12 Dec over unpaid allowances, Masereka CT strike; HCW 454 cases / 73 deaths in the DHIS2 line list vs 272 in the SitRep; "there might be some inconsistencies due to retrospective updates"; ESR 32 / 33 not published) | ~2026-12-16 | 12-13 | https://iris.who.int/bitstreams/6825994d-efc1-49d8-b878-077160b2ab87/download (page https://www.afro.who.int/countries/democratic-republic-of-congo/publication/who-afro-situation-report-ebola-virus-disease-outbreak-drc-kenya-nigeria-06-31) |
| **WHO DON 636** (18 Dec, data 15 Dec: 13,392 / 6,710; last 21 days Nord-Kivu 801 = 58.4 %, Ituri 507, Haut-Uélé 52, Tshopo 10; 41 of 69 zones active; "ongoing undetected transmission"; "further international exportation remains possible"; Kenya to be declared free 23 Dec); **no BDBV DON after 636** (637 yellow fever, 638 MERS, 639–642 not published) | 2026-12-18 | 12-15 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON636 |
| **WHO** — "WHO chief concludes DR Congo visit", 20 Dec (13,566 / 6,800 at 18 Dec; 138 attacks on health care since May, 7 killed, 42 injured; "Transmission has slowed where response teams have safe access"; Tumaini expanded to Beni, fifth Ituri site at Rwampara) · DG statement after meeting Uganda's VP, 21 Dec (Uganda Ebola-free since 27 Aug; "I urge all countries that still maintain Ebola-related travel restrictions on Uganda to lift them"; Uganda–DRC cross-border agreement; "strong border surveillance … essential") · WHO AFRO Uganda news 21 Dec (VP Alupo: "there are no Ebola cases in Uganda") · WHO AFRO Kenya 23 Dec ("Kenya completes 42 days with no new Ebola cases"; enhanced PoE surveillance for 90 more days) · WHO AFRO CAR 22 Dec ("steps up Ebola preparedness": 47 suspects tested negative to 7 Dec, 40 official PoE reactivated, 3 mobile labs, readiness 50 → 76 %) · no DG press briefing, RRA v6 or IHR EC meeting 22–29 Dec | 12-20 · 12-21 · 12-21 · 12-23 · 12-22 | 12-18 · — · — · — · 12-07 | https://www.who.int/news/item/20-12-2026-who-chief-concludes-dr-congo-visit-with-urgent-appeal-for-peace-to-stop-ebola · https://www.who.int/news/item/21-12-2026-statement-by-who-director-general--dr-tedros-adhanom-ghebreyesus--after-meeting-ugandan-vice-president-jessica-alupo · https://www.afro.who.int/countries/uganda/news/who-director-general-visits-uganda-strengthen-cooperation-health-security-and-resilient-health · https://www.afro.who.int/countries/kenya/news/kenya-completes-42-days-no-new-ebola-cases · https://www.afro.who.int/countries/central-african-republic/news/central-african-republic-steps-ebola-preparedness |
| **UKHSA Outbreaks under monitoring, week 51** (updated 24 Dec; 13,637 / 6,843 at 19 Dec, +427 / +245 on the week; "transmission remains sustained across several affected provinces, while insecurity continues to hinder response activities"; week 52 not published) | 2026-12-24 | 12-19 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-51-week-ending-20-december-2026 |
| **IOM multi-country SitRep 31** (7–13 Dec; DRC 3,198,406 screenings, 208 alerts, 1 confirmed, 79 bodies intercepted; **South Sudan 228,833 screened, 80 alerts, 0 verified; Burundi 42,096, 0; Kenya 97,904, 0; Uganda "Not available"**; cumulative 94.7 m screenings, 1,512 alerts, 75 confirmed detected, 374 bodies; flow monitoring 2–29 Nov: 1 % of crossings from zones with new cases destined outside DRC; "festive season … possible under-reporting of alerts"; Tanzania Mabamba / Kyaka screening units; CAR Bangui IDP-camp alert of unspecified nature; SitRep 32 / 33 not found) | 2026-12-18 | 12-13 | https://crisisresponse.iom.int/sites/g/files/tmzbdl1481/files/uploaded-files/IOM_Multi-Country_BVD_SitRep_31_07-13Dec_2026.pdf |
| **epiforecasts *BVDOutbreakSize* real-time joint model, build of 22 Dec** ("last updated 22 December 2026, data as of 18 December 2026", 13,566 confirmed; **not rebuilt by the cutoff**: `observations.toml` still `as_of_date = "2026-12-18"`; **latest Rt 30 % 0.85–1.01, 60 % 0.77–1.12, 90 % 0.64–1.33; growth −0.011 to +0.001/day (30 %)**; cumulative infections 30 % 25,469–30,280, 90 % 19,996–39,907; **`p_drc_national` 30 % 0.525–0.636, 60 % 0.472–0.706, 90 % 0.387–0.812**; onset ascertainment 30 % 0.364–0.431, 90 % 0.270–0.542; death ascertainment 30 % 0.879–0.915, 90 % 0.795–0.950; 7-day reporting share 30 % 0.544–0.560, 90 % 0.518–0.583; onset-to-report gamma shape 0.88–1.04, scale 2.45–3.01 d; delay-corrected confirmed CFR 48.3 % (45.3–51.2), structural 0.49–0.54 (30 %); one-week forecast for the week to 25 Dec: 468 cases (90 % 344–634) and 241 deaths (190–306); provincial P(R > 1): Nord-Kivu 46 %, Ituri 15 %, Haut-Uélé 11 %, Tshopo 5 %; zone P(R > 1): Katwa 54 %, Kalunguta 53 %, Mutwanga 42 %, Oicha 42 %, Beni 30 %; **evaluation: the frozen fit's forecast for the week to 18 Dec (90 % 475–855) saw 408 — a miss, over-predicted**; pooled frozen scores cases relative skill 2.4 vs persistence, bias +0.29, 90 % coverage 0.81) | 2026-12-22 | 2026-12-18 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary.html (also `estimates/national.html`, `forecasts/national.html`, `forecasts/province.html`, `evaluation/forecast/national.html`); https://raw.githubusercontent.com/epiforecasts/BVDOutbreakSize/main/data/observations.toml |
| **Daily series relays** — ebola-tracker.org SitRep letters 222–227 (publication dates 24, 24, 26, 27, 29, 29 Dec; 24 Dec: 5,362 alerts, 117 / 578 positive (20.2 %), 1,874 Beni contacts lost / never seen; 25 Dec: 83 / 498 (16.7 %), 77 burials postponed in NK; 26 Dec: 71 / 470 (15.1 %), "cumulative rose 81 vs 47 new: retro additions Kayna 3 → 20, Alimbongo 6 → 22"; 27 Dec: 82 / 416 (19.7 %), 7-day average 57 cases / 35 deaths vs 62 / 35 the week before) · Al Jazeera / AP 27 Dec (14,001 / 7,066; Ituri > 8,800 at 48 % CFR, Nord-Kivu ~4,400 at 57 %; > 130 attacks on health facilities) · Koaci 26 Dec ("Le Nord-Kivu concentre désormais la plupart des nouvelles infections") | 12-24 … 12-29 · 12-27 · 12-26 | — | https://ebola-tracker.org/reports/SITREP_MVE_225.pdf (and letters 222–227) · https://www.aljazeera.com/news/2026/12/27/ebola-cases-soar-to-14000-in-dr-congo |
| **Kisangani / Tshopo**: actualite.cd 26 Dec (provincial health minister Bokongo: "C'est Ebola. Les gens meurent d'Ebola sur l'île" — Kisanga island, > 30 community deaths since late November, contact tracing to restart "à zéro") · ACP 21 Dec (11 suspected cases not isolated in Kabondo) · INSP N-0226 / N-0227 (the announcement carried in the PoE section; Tshopo cumulative 125 / 41 unchanged on 25–27 Dec) | 12-26 · 12-21 · 12-28/29 | — | https://actualite.cd/2026/12/26/kisangani-les-autorites-confirment-des-cas-debola-sur-lile-kisanga-apres-plus-de-30 |
| **Strikes / payment / attacks**: Radio Okapi 28 Dec ("plusieurs points de contrôle sanitaire abandonnés faute de …": Mavivi, Oicha, Katsana / Eringeti non-operational since Fri 25 Dec; 6–7 months of prime arrears; the Minister and the WHO DG "had promised a solution"; Bayengo Mufunza interview 27 Dec: staff "presque abandonnés, démotivés") · AFP 26 Dec (agents "font régulièrement grève pour réclamer des arriérés") · ACP 22 Dec (Drodro HGR "carrément paralysées" after the 18 Dec CODECO attack, 11 civilians killed, 7 humanitarian organisations suspended) · actualite.cd 27 Dec (Teturi / Mambasa 18 Dec: 6 SDB workers injured, clinic ransacked; UN coordinator Harneis statement 22 Dec) · ACP / Al Jazeera 26–27 Dec (seven youths arrested for attempting to torch the Sainte Josephine Batika centre, Beni) · MSF 24 Dec (attacks forcing patients and staff to flee) · Dr Étienne Kavuganyi Demsi (Mutwanga) died of BDBV 27 Dec · ALIMA 40-bed CTE opened at Beni (Sose Nyakunde) 29 Dec · no report that any arrears were paid | 12-28 · 12-26 · 12-22 · 12-27 · 12-26/27 · 12-24 · 12-27 · 12-29 | — | https://www.radiookapi.net/2026/12/28/actualite/sante/ebola-beni-plusieurs-points-de-controle-sanitaire-abandonnes-faute-de |
| **Provincial ledgers vs the national table**: Nord-Kivu synthèse of 17 Dec (Kivu Morning Post 18 Dec): 4,225 / 2,539 (Beni 1,453 / 1,059, Katwa 882 / 562, Butembo 428 / 229, Oicha 258, Mutwanga 245) against INSP's 4,150 / 2,373 at 19 Dec (+75 / +166) and 4,233 / 2,423 at 22 Dec (ECDC: +116 deaths); after the Kayna / Alimbongo batch (+33 / +13) the case gap is ~+42; Mandima's MCZ 511 deaths vs INSP 413 (+98); Ituri DPS (ACP 16 Dec): eight zones' cases 581 → 415 between weeks 45 and 50; HCW line list 454 vs SitRep 297 | 12-18 · 12-16 | 12-17 · 12-14 | https://kivumorningpost.com/2026/12/18/nord-kivu-33-nouveaux-cas-debola-confirmes-en-24-heures-au-grand-nord/ |
| **Uganda**: MoH "Additional measures to prevent the importation and spread of EVD" (dated 19 Nov, in force: 21-day quarantine for returnees, gathering ban in 34 high-risk districts, learner-movement ban, "continued movement of people across our borders, including through ungazetted crossing points") · MoH cancels two Faith of Unity gatherings at Kagadi (24–25 Dec, 13–14 Jan) as a precaution, 23 Dec (Rio Times 24 Dec; Afreeque 23 Dec; "no suspected or confirmed cases") · UNICEF Uganda 18 Dec (Fort Portal EOC "about 250 alerts … weekly across nine districts") · Health Policy Watch 21 Dec (Uganda bars entry from DRC, 21-day quarantine; Rwanda's 30-day ban; "27 % of expected contacts listed"; "63 % of confirmed deaths outside ETCs") · Daily Monitor "Border health teams hold the line against spreading Ebola threat" (~26–28 Dec) and IFRC "Holding the line: Uganda Red Cross volunteers … Mpondwe" (27 Dec) **exist but could not be read** (HTTP 403) · no December border reopening found · Ugandan support for a 40-bed CTE at Bulongo (Mutwanga) | 11-19 · 12-23/24 · 12-18 · 12-21 · ~12-27 | — | https://health.go.ug/download/additional-measures-to-prevent-the-importation-of-ebola?download=1 · https://www.riotimesonline.com/uganda-cancels-faith-of-unity-gatherings-kagadi-ebola/ · https://afreeque.com/fr/news/l-ouganda-annule-deux-rassemblements-religieux-face-a-ebola · https://www.unicef.org/uganda/stories/outbreak · https://healthpolicy-watch.news/travel-bans-on-african-countries-declared-ebola-free-should-be-lifted-says-who-and-civil-society-coalition/ · https://www.monitor.co.ug/uganda/news/national/border-health-teams-hold-the-line-against-spreading-ebola-threat-11261852 · https://www.ifrc.org/article/holding-line-uganda-red-cross-volunteers-protect-communities-ebolas-cross-border-threat |
| **South Sudan**: MoH weekly briefing 19 Dec via Daily News Egypt (**119 cumulative BVD alerts, no confirmed case; "all four recent alerts from Yei were negative"**; page 403, figures from the indexed extract) · WHO AFRO 12 Nov ("Before the first case": importation risk estimate 99 % in October; readiness 65 %; the October drill "can detect BVD but cannot yet contain it safely") · WHO AFRO 2 Dec (yellow fever in Morobo / Yei alongside Ebola readiness) · no item 21–29 Dec | 12-19 · 11-12 · 12-02 | — | https://africa.dailynewsegypt.com/south-sudan-ebola-preparedness/ · https://www.afro.who.int/countries/south-sudan/news/two-fronts-one-team-who-backs-south-sudans-yellow-fever-response-while-sustaining-ebola-readiness |
| **Central African Republic**: Afreeque 25 Dec (President Touadéra to the National Assembly 22 Dec: preparedness 82.2 %, "no cases of Ebola"; isolation sites at Béma and Ouango) · OCHA RCA SitRep 99 (as of 22 Dec, published 24 Dec: "two Ebola isolation facilities made operational in Bema and Ouango"; listing only, PDF not retrieved) · WHO AFRO 22 Dec (above) · DRC side: Nord-Ubangi 11 / 2 unchanged (46 days), Yakoma / Gbadolite / Mobayi-Mbongo PoE 2,806 screened, 0 alerts (N-0225), MSF leaving Yakoma / Wapinda 31 Dec | 12-25 · 12-24 · 12-22 | 12-22 · 12-22 · 12-07 | https://afreeque.com/en/news/central-african-republic-raises-ebola-preparedness-to-82-2 |
| **Rwanda** (no item 21–29 Dec; the 30-day DRC entry bar of 22 May in force per Health Policy Watch 21 Dec; UNICEF 14 Dec: Rubavu quarantine site) · **Burundi** (no item; IOM 42,096 screened / 0 alerts; UNICEF Burundi 18 Dec Gatumba fear-management story, no alert; the early-December Gatumba influx is from Uvira, where Sud-Kivu has had no case since 29 May) · **Tanzania** (no item; Mabamba / Kyaka screening units 11 Dec; a travel-industry claim that Tanzania was "declared free on 23 Dec" is a confusion with Kenya and not used) · **Republic of the Congo, Zambia, Angola** (no December item at all) · **Kenya** (declared free 23 Dec: Al Jazeera, WHO AFRO, ECDC) · no new country anywhere 21–29 Dec | 12-21 · 12-18 · 12-12 · 12-23 | — | https://www.moh.gov.rw/news-detail/notice-on-enhanced-ebola-prevention-measures · https://www.unicef.org/burundi/stories/overcoming-fear-ebola-children-and-parents-build-confidence-and-strengthen-their-protection · https://www.aljazeera.com/news/2026/12/23/kenya-officially-ebola-free-after-42-days-with-no-new-case-health-ministry |
| **Preprints**: SSRN, Verheyden, "Decomposing the rise in the reported CFR of the 2026 BVD epidemic, DRC, Nov–Dec 2026" (crude CFR 48.9 → 50.1 % between 18 Nov and 18 Dec; reporting delay explains ≤ 0.35 points; main driver the Beni / Katwa / Butembo share of new cases 12 → 33 %; page 403, figures from the indexed abstract) · genomicepi.com (updated 17 Dec): detection ≈ 31 % (29–32 %) for 18 Nov – 1 Dec, Rt 0.99 (0.89–1.11) on 18 Nov · no Lancet / Eurosurveillance / NEJM / MMWR item 15–29 Dec | ~12-20 · 12-17 | 12-18 · 12-01 | https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7855699 |
| Previous run's sources carried forward (WHO RRA v5 of 25 Nov; WHO DON 632; WHO AFRO ESR 29 — onset-to-report median 5 d / 90th percentile 14 d, "one confirmed case in three is still identified only after death"; WHO AFRO ESR 30; Africa CDC 3 Dec webinar — 11 % of confirmed cases were known contacts; Africa CDC 17 Dec — 6,645 contacts not seen, 4,406 in Beni; MoH "confirmed = a third of all cases", AP 13 Oct; INSP SE41 61.2 % of validated alerts tested; Reuters' 23 Nov satellite grave analysis; the Kivu 2018–20 export precedent; Uganda outbreak-end statement 27 Aug; medRxiv v3 of 2 Dec; the Tedros briefings of 11 and 16 Dec) | — | — | listed in `reasoning/2026-12-23_all-forecast-full.md` §1 and earlier |

Searched and **not found** at the cutoff: INSP SitRep N-0228 and any Ebola weekly table after SE47; any INSP / MoH
quantification of the Ituri 493 or the +314, or a closure statement; any explanation of the four silent Ituri deaths of 24
Dec or the Alimbongo −1 of 27 Dec beyond the one-line harmonisation statement; a case count for the Kisangani island cluster;
any WHO DON after 636; WHO AFRO ESR 32 or 33; WHO RRA v6; a fourth IHR EC meeting; a WHO DG briefing 22–29 Dec; an OCHA DRC
December sitrep; ECDC updates of 24 or 31 Dec (skipped; next 7 Jan); UKHSA week 52; Africa CDC files for 22, 23, 25–29 Dec or
a December briefing transcript; IOM SitRep 32 / 33; an epiforecasts build after 22 Dec; any December MMWR; the PARTNERS /
EBO-PEP results; a serosurvey; confirmation that any arrears were paid or the PoC re-staffed; a Nord-Kivu provincial synthèse
later than 17 Dec; a South Sudan MoH briefing after 19 Dec; any Rwanda, Burundi, Tanzania, Zambia, Angola or Congo MoH
statement in the window; the content of the Daily Monitor border piece and the IFRC Mpondwe feature (403); any confirmed,
probable or published suspected BDBV case in any of the nine neighbours; any new country with a case; any announced change
to INSP's reporting cadence over the holidays.

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| day | SitRep | cum cases | cum deaths | stated 24-h cases (province; top zones) | stated 24-h deaths (community + CTE) | samples / positivity | contacts seen | seam check and notes |
|---|---|---|---|---|---|---|---|---|
| Sun 20 Dec (prev. anchor) | N-0220 | 13,709 | 6,879 | 72 (NK 48 [Beni 21], It 23, HU 1) | 36 = 26 + 10 | NK 236 / 28 % | 77.4 % | ✓; Tumaini launch at Beni; "écarts de réconciliation des données" |
| Mon 21 Dec | N-0221 | 13,759 | 6,917 | 50 (NK 35 [Beni 17, Oicha 9, Kalunguta 3], It 15 [Bunia 5], HU 0) | 38 = 24 + 14 | NK 249 / 18 %; It 241 / 9 % | 78.6 % (NK 74.5) | ✓ national, provincial, zonal; anthrax response opens in Mutwanga; 2 CTE escapees (Haut-Uélé); isolation 890 |
| Tue 22 Dec | N-0222 | 13,828 | 6,955 | 69 (NK 47 [Beni 19, Mutwanga 13, Kalunguta 5, Oicha 5], It 19 [Bunia 6], **Tsh 3 [Kabondo]**, HU 0) | 38 = 26 + 12 | NK 321 / 16 %; It 183 / 17 % | 80.9 % (NK 76.8) | ✓; "écarts de compteurs entre tableaux"; lab-register harmonisation named as a recurring challenge; Rungu contacts displaced (ADF) |
| Wed 23 Dec | N-0223 | 13,875 | 6,974 | 47 (NK 28 [Mutwanga 10, Beni 9, Oicha 4], It 16 [Bunia 8, Nizi 4], HU 3 [Isiro 2, Watsa 1]) | 19 = 12 + 7 | NK 335 recv / 309 tested, 26 pending, 13 %; It 216 / 13 % | 78.9 % (NK 77.2) | ✓; the week's lowest death day; Bas-Uélé PCI supervisors' strike; 7 Bas-Uélé PoC silent |
| Thu 24 Dec | N-0224 | 13,946 | 7,021 | 71 (NK 50 [Beni 28, Kalunguta 5, Mutwanga 5], It 20 [Mambasa 6], Tsh 1 [Makiso-Kisangani], HU 0) | stated 43 = 28 + 15; **cumulative +47** | NK 372 recv / 315 tested, 38 pending, 19 %; 578 nationally, 20.2 % | 80.2 % (NK 78.6) | cases ✓; **+4 silent Ituri deaths** (Bunia +2 vs 1, Komanda +1 vs 0, Nizi +3 vs 2, Rwampara +2 vs 1), no narrative; strikes "affecting reporting"; EDS refused Banase / Zunguluka |
| Fri 25 Dec (Christmas) | N-0225 | 14,001 | 7,066 | 55 (NK 41 [Beni 26, Oicha 4], It 14 [Bunia 5, Mandima 4], HU 0, Tsh 0) | 45 = 25 + 20 | NK 289 / 13 %; 498 nationally, 16.7 % | **NK "ND"** (84.5 % excl. NK) | ✓; **Nord-Kivu contact / CTE / logistics / vaccination data not transmitted**; FARDC assault on the FONER PoC team (Mambasa); refusals at Nizi, Mongbwalu, Mahagi; EDS failure at Durba; 77 burials postponed in NK; GeneXpert cartridge / fuel shortage; Beni-area PoC abandoned from this day |
| Sat 26 Dec | N-0226 | 14,082 | 7,114 | stated 47 (NK 37 [Beni 15, Oicha 11, Katwa 5], It 10, HU 0, Tsh 0); **cumulative +81** | stated 34 = 14 + 20; **cumulative +48** | 470 nationally, 15.1 % | 80.0 % (NK 77.4; HU ND; Mutwanga 45.9) | **Kayna 3 / 2 → 20 / 7 and Alimbongo 6 / 4 → 22 / 13 "harmonisées" (+33 / +14, 0 stated new)**; Bunia +3 vs 2 stated; NK CTE data "ND" (isolation 229 "hors NK"); Beni 1,567 contacts lost / never seen; "Ebola confirmed on Kisanga island" announced (no count); Butsili HC vandalised |
| **Sun 27 Dec** | **N-0227** | **14,141** | **7,139** | 59 (NK 46 [Beni 14, Katwa 8, Oicha 8, Kalunguta 5, Butembo 4, Mutwanga 4], It 12 [Mandima 7], HU 1 [Watsa, "importé de Beni"], Tsh 0) | stated 26 = 17 + 9; **cumulative +25** | NK 238 recv / 208 tested, 30 pending, 21 %; 416 nationally, 19.7 % | **71.2 %** (NK 65.4, Mutwanga 30.4; Ituri 91.3 but 4 zones silent) | cases ✓; **Alimbongo deaths 13 → 12 (−1)**; **anchor**; Oicha decontamination strike (0 / 22 households), Tshopo staff strike, Bas-Uélé PCI strike; 65–76 EDS backlogs/day in NK; a body intercepted at the Kasenyi / Tchomia PoC; 15 / 62 Ituri PoC silent; "Aucune nouvelle zone" (69/178) |
| Mon 28 Dec | N-0228 | not published at the cutoff | | | | | | |

Week 52 (21–27 Dec) = **432 / 260** on the cumulative basis against **398 / 243** stated (50 + 69 + 47 + 71 + 55 + 47 + 59;
38 + 38 + 19 + 43 + 45 + 34 + 26). The seam check (national, each of the eight provinces, each of the 69 zones, cases and
deaths, on all seven transitions 20 → 27 Dec) found: four exact days (21, 22, 23, 25 Dec); **+4 silent Ituri deaths on 24 Dec**
(`DATA_NOTE_ITURI_SILENT_DEATHS`); **the Kayna / Alimbongo re-basing on 26 Dec** (+33 cases / +14 deaths with 0 stated new,
`DATA_NOTE_KAYNA_ALIMBONGO`) plus one silent Bunia case; **−1 Alimbongo death on 27 Dec**. The "à ventiler" row is 493 deaths /
0 cases on every day; the zone tables hold 78 rows every day (no zone added or dropped). Publication lag 1.4–3.0 days (N-0226
and N-0227 both on 29 Dec). Cross-checks: the INRB-UMIE build of 28 Dec reproduces every day 18–25 Dec nationally and every
comparable zone 20–25 Dec; US CDC (29 Dec) prints the 27 Dec day; Africa CDC prints 19, 22, 24 and 25 Dec (via its 24 Dec file
and the press relays); ECDC (23 Dec) prints 21 Dec; all identical.

**Organic week 52 = 399 / 247** (`WEEKLY_BATCHES = {27 Dec: (33, 13)}`): the cumulative basis minus the Kayna / Alimbongo net
batch. The silent Bunia case and the four silent Ituri deaths are kept as ordinary late entries (the +3 Yakoma and +1 Wapinda
precedents were kept the same way). The forecasts are scored on the cumulative series, so the weekly series of §2.2 carries
432 / 260; the organic values are what the level, trend and death ratio are estimated on (§4.1), with future batches forecast
as their own mixture.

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
| 20 Dec | 431 | 244 | −0.02 | seam-free |
| **27 Dec (wk52)** | **432** (organic **399**) | **260** (organic **247**) | +0.00 (organic −0.08) | Kayna / Alimbongo +33 / +13; +1 Bunia, +4 Ituri deaths silent; Christmas; 146 community deaths (60 % of stated) |

Daily stated counts of week 52: 50, 69, 47, 71, 55, 47, 59 (mean 56.9/day; the Christmas dip on 25–26 Dec with Nord-Kivu's data
missing; the week's highest day, Thursday 24 Dec, is the day before); deaths 38, 38, 19, 43, 45, 34, 26 (CTE deaths 20 / 20 on
25–26 Dec). Day-of-week profile over weeks 46–51 (`DOW_PROFILE_WEEKS`, printed by the script; week 52 excluded for its batch
Saturday and holiday Friday): Mon 0.136, Tue 0.154, Wed 0.154, Thu 0.136, Fri 0.131, Sat 0.146, Sun 0.144 of the week's cases.
With no observed day in +1 the profile is only printed this run (`remaining_share_* = 1.0`).

### 2.3 Provincial structure

Cumulative at 27 Dec (INSP N-0227 Tableau 1, un-harmonised death series; `PROVINCE_CUM_27DEC`): Ituri 8,853 / 4,245 (CFR
48.0 %; 28/36 zones), Nord-Kivu 4,515 / 2,588 (57.3 %; 18/34), Haut-Uélé 619 / 257, Tshopo 125 / 41, Bas-Uélé 13 / 4, Sud-Kivu
3 / 1, Sud-Ubangi 2 / 1, Nord-Ubangi 11 / 2; total 14,141 / 7,139 (50.5 %; 69/178 zones, 249 areas). Weekly-new cases by
province (`PROVINCE_WEEKLY_CASES`, weeks 49–52, cumulative basis): Ituri 187, 153, 141, **107**; Nord-Kivu 271, 272, 284,
**317**; Haut-Uélé 15, 11, 6, **4**; Tshopo 1, 1, 0, **4**; Nord-Ubangi 0, 1, 0, 0; the rest 0. Two-week provincial shares used
by Spillover (`province_share`): Nord-Kivu 0.696, Ituri 0.287, Haut-Uélé 0.012, Tshopo 0.005, Nord-Ubangi 0.

Zone-level week 52 (Tableau 2 deltas 20 → 27 Dec, cases / deaths): Beni +128 / +88, Oicha +44 / +10, Mutwanga +33 / +22,
Bunia +32 / +13, Kalunguta +24 / +12, Katwa +23 / +12, Mandima +19 / +9, Kayna +17* / +5*, Alimbongo +16* / +8*, Nizi +15 /
+11, Mambasa +14 / +11, Lita +11 / +5, Butembo +9 / +10, Rwampara +7 / +7, Mabalako +6 / +3, Lolwa +5 / +1, Musienene +5 / +7,
Vuhovi +5 / +6, Kyondo +4 / +7, Kabondo +3 / +3, Mangala +2 / +1, Masereka +2 / +1, Isiro +2 / +1, Watsa +2 / +2, Komanda +1 /
+2, Mongbwalu +1 / +2, Lubero +1 / 0, Makiso-Kisangani +1 / 0 (* re-based with 0 stated new); Aru, Ariwara, Mahagi, Tchomia,
Dungu, Wapinda, Dakwa, Yakoma, Kibirizi, Goma, Bafwasende, Lubunga, Mangobo, Wanie-Rukula unchanged. Beni's cumulative CFR is
65.4 % (1,609 / 1,052). Border belt (`BORDER_BELT_WEEKLY`, wk51 → wk52): Uganda's belt (Mutwanga, Aru, Mahagi, Ariwara,
Tchomia) 50 → **33** cases = 11.6 % → **8.3 %** of the organic week (7.6 % of the cumulative-basis week); South Sudan's (Aru,
Dungu, Watsa) 4 → 2 = 0.9 % → 0.5 %; CAR's (Wapinda, Dakwa, Yakoma, Bosobolo) 0 → 0.

### 2.4 Operational indicators, week 52 (INSP N-0221…N-0227)

Samples tested nationally 578 (24 Dec) → 498 → 470 → 416 (27 Dec) at 15–20 % positivity; Nord-Kivu 238–372 received/day with
26–38 pending on 23, 24 and 27 Dec and new-sample positivity 13–21 % (re-samples 23–34 %, death swabs 17–36 %); Ituri 183–217/day
at 9–17 %; contacts seen 80.9 % (22 Dec) → 71.2 % (27 Dec) — Nord-Kivu 74.5 → 65.4 % (Beni 60.1 % with 1,107 never seen,
Mutwanga 30.4 %, Oicha 89.5 %), Ituri 83–91 % with Bunia, Mandima, Mambasa and Nia-Nia not transmitting on 27 Dec, Haut-Uélé
79–87 % (not transmitted 26 Dec), Tshopo 85–93 %; Nord-Kivu's whole contact / CTE / logistics block "ND" on 25 Dec; patients in
CTE 890 → 929 → 909 → 874 → 846 → (229 "hors NK") → 900; recoveries 3,885 → 3,963; PPL 297 (Ituri 180, NK 47, HU 57, Tshopo
12, Bas-Uélé 1) with two new high-risk exposures at Kalunguta and Beni; Haut-Uélé PPL vaccination halted (budget exceeded);
Ervebo ~50,690 vaccinated by 27 Dec; EDS backlogs 65–76/day in Nord-Kivu (57–60 at Beni), 77 burials postponed on 25 Dec; PoE /
PoC: Ituri 185,560 passages/day with 15 of 62 PoC silent, Nord-Kivu 73,479 with the Beni-area PoC abandoned, Haut-Uélé report
completeness 29 % (5/17), Bas-Uélé 7 PoC silent, Nord-Ubangi 2,806 screened / 0 alerts; "Aucune nouvelle zone de santé
touchée" every day.

### 2.5 Response context, 21–29 Dec (what could move *reported* counts in the window)

Suppressing: New Year's Day (Fri 1 Jan) inside +1 and the 4 Jan holiday inside +2, after a Christmas that cut samples by a
quarter and blanked Nord-Kivu's data for a day; the Beni-area PoC abandoned since 25 Dec (6–7 months' arrears; "promised a
solution", nothing paid); the Oicha decontamination, Tshopo and Bas-Uélé strikes; the FARDC assault on the FONER PoC team; the
NK GeneXpert cartridge and fuel shortage (30 samples pending on 27 Dec); 4 Ituri zones and 15 of 62 Ituri PoC not reporting;
Haut-Uélé's PoE completeness 29 %; 21 Ituri PoC without water; contact follow-up 71 % (Mutwanga 30 %); Drodro's hospital
paralysed; Teturi's clinic ransacked; refusals at Nizi, Mongbwalu, Mahagi, Mandima; the Mutwanga anthrax response. Raising:
the deferred Christmas-week investigations, samples and data entries re-entering +1; the Kisangani island cluster (> 30
community deaths, "C'est Ebola", contact tracing restarting) which could print a Tshopo batch; the ALIMA 40-bed CTE at Beni
(29 Dec) and the Ugandan-supported Bulongo CTE; the Tumaini sites; the re-basing exercise, now visibly active, with ~+42
cases / +153 deaths of Nord-Kivu ledger gap and Mandima's +98 deaths still above the national table.

---

## 3. Corrections register and evaluation of the previous run (2026-12-23)

**No publication gap; three seams, all documented.** Every SitRep N-0221…N-0227 exists. The previous anchor (13,709 / 6,879) is
confirmed unchanged by the N-0221 arithmetic (13,709 + 50 = 13,759), by the INRB-UMIE build and by ECDC's 23 Dec print. The
week's seams (§2.1) are the +4 silent Ituri deaths of 24 Dec, the Kayna / Alimbongo re-basing of 26 Dec (+33 / +14, −1 on 27
Dec) and one silent Bunia case; none touches an earlier week, so the weekly series of §2.2 is the series of the previous run
plus week 52. The +314 harmonisation was not re-applied; the 493 are unchanged.

**Scoring the 2026-12-23 forecast against week 52 (realised 432 / 260 on the scored series; organic 399 / 247; anchor
14,141 / 7,139):**

| | forecast median | realised | ratio | 50 % band | 80 % band | 90 % band |
|---|---|---|---|---|---|---|
| +1 new cases (wk52) | 408 | 432 (organic 399) | **1.059** (0.978) | 361–464 (inside) | 322–520 | 299–560 (inside) |
| +1 new deaths (wk52) | 242 | 260 (organic 247) | **1.074** (1.021) | 213–276 (inside) | 191–318 | 178–365 (inside) |
| +1 cumulative cases | 14,117 | 14,141 | — | 14,070–14,173 (inside) | | 14,008–14,269 (inside) |
| +1 cumulative deaths | 7,121 | 7,139 | — | 7,092–7,155 (inside) | | 7,057–7,244 (inside) |
| turning point, cases +1 | continued 0.56 / peak 0.31 / reacc 0.13 | r = log(432 / 433.1) = **−0.003 → `continued_trend`** (organic −0.082, also inside ±0.15) | | | | |
| turning point, deaths +1 | continued 0.57 / peak 0.23 / reacc 0.20 | r = log(260 / 246.1) = **+0.055 → `continued_trend`** | | | | |
| death revision | P(a +130…480 step by +1) 0.04 | a +13 net step landed (Kayna / Alimbongo) — an order of magnitude below the mixture's size; not a "landing" in the mixture's terms, but the process it described did move | | | | |
| spillover +1 | ANY imported 0.121, Uganda 0.086 | no neighbour reported a confirmed case by the cutoff (§6) | | | | |

The case call was realised 6 % low on the scored series and 2 % high on the organic one: the named −3 % Christmas factor was
right in sign and small (the organic week printed −7.7 % against week 51, with Nord-Kivu's data missing for a day), and the
re-basing batch — carried last run only inside the symmetric 25 % shock mixture — added 8 %. The death call was 7 % low on the
scored series (organic +2 %), the organic ratio (0.602) landing above the assumed 0.572 on a week of 20 CTE deaths a day. Both
turning-point calls realised. The 90 % bands have now contained 20/21 at +1 and the 50 % bands 17/21 for cases; for deaths
the +1 50 % band has missed twice in twenty-one runs.

**What changes as a result** (§4.1): (i) the level is estimated on the **organic series** with the Kayna / Alimbongo batch
stripped and **week 52's weight lowered to one half** (`LEVEL_WEIGHTS` (0.7, 0.3) → (0.5, 0.5): 415.0 / 245.5), because the
week is a holiday week with missing-data days, not a new level; (ii) **re-basing batches become an explicit mixture for cases
and deaths** (`CASE_BATCH_P` 0.25 / 0.30, median 25; `DEATH_BATCH_P` same, median 12), since the scored series contains them and
the exercise is active; (iii) the growth-prior window grows with the plateau (`TREND_WEEKS` 14 → 15: −0.005/week, shrunk
−0.002); (iv) the attractor is **held at −0.01** (the organic series' fourth decline; §4.1 step 2); (v) the holiday factor is
**0.98 at +1 / 0.99 at +2** (New Year's Day; 4 Jan), smaller than Christmas's realised dip because the Christmas backlog
unwinds into the same week; `P_SHOCK` is **held at 0.25**; (vi) the death ratio moves to the organic four-week mean **0.590**;
the large **death-revision mixture is held near last run's** (0.05 / 0.10 / 0.15 / 0.19) with its size re-centred 250 → 200
(sd 0.45) now that the exercise proceeds zone by zone; (vii) Spillover lowers Uganda's multiplier 1.5 → 1.4 (belt share 11.6 →
8.3 %), retires CAR's multiplier (1.0) and exposure, moves one point of destination share from CAR to Rwanda (the southern-Lubero
re-basing), updates the base rate to 11,840 cases; (viii) Underreporting adds the genomic detection signal (0.31) and nudges
chain visibility (0.27), the alert cascade (0.39) and community-death capture (0.54) down a notch each; (ix) Late reporting
raises the backlog shares to 0.19 (cases) and 0.18 (deaths).

### Track record at +1, weekly-new cases, now twenty-one runs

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
| wk51 | 431 | 447 | 0.96 |
| **wk52** | **432** (organic 399) | **408** | **1.06** (0.98) |

Geometric-mean realised/forecast **0.983**, log-sd **0.153** (was 0.979 / 0.156; printed by the script from `TRACK_RECORD`,
which carries +1 entries only, scored on the cumulative series). The empirical log-sd implies a 90 % half-width of 1.645 ×
0.153 = 0.25 in log space; this run's model-based +1 band is ×0.70–1.40 of the median (log half-width ≈ 0.34; no day observed,
`P_SHOCK` 0.25, the batch mixture), wider than the empirical error, as a fully simulated holiday week with abandoned PoC and
an active re-basing exercise should be. Directionally, the no-change null has beaten eight of twenty-one calls; the eleven
flat forecasts of the series (runs 10-07 to 12-23) are its eleven most accurate.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = 0.5 × 399 + 0.5 × 431 = **415.0** (`LEVEL_WEIGHTS = (0.5, 0.5)` on the organic series);
   `level_deaths` = 0.5 × 247 + 0.5 × 244 = 245.5. Two judgment calls: (a) the **organic series** — `WEEKLY_BATCHES` strips the
   Kayna / Alimbongo re-basing (33 / 13 net) from week 52 before the level, trend, death ratio and noise are estimated,
   because those are earlier-period cases of two zones whose ledgers were re-based in one day (3 → 20, 6 → 22 with 0 stated
   new), not week-52 incidence; the ordinary silent entries (+1 Bunia, +4 Ituri deaths) are kept, as the +3 Yakoma and +1
   Wapinda were; (b) **equal weights** rather than the series' usual 0.7 / 0.3, because week 52 is a Christmas week with
   Nord-Kivu's data "ND" on 25 Dec, Haut-Uélé's on 26 Dec, samples down a quarter, the Beni-area PoC abandoned and contact
   follow-up at 71 % — a holiday-shaded observation of the same level as week 51 rather than a new level. The last three
   organic weeks' mean (423) and the fifteen-week mean (457) sit above the blend, the stated seven-day run-rate (56.9/day =
   398) below it; the cumulative-basis week (432) sits above it by the batch.
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × OLS slope of log(weekly organic cases) over the last TREND_WEEKS =
   15 weeks` = 0.5 × (−0.0047) = **−0.002**. The script prints the slope for every window: 3-week −0.047, 4-week −0.053, 5-week
   −0.047, 6-week −0.030, 7-week −0.018, 8-week −0.014, 9-week −0.014, 10-week −0.017, 11-week −0.016, 12-week −0.013, 13-week
   −0.012, 14-week −0.004, **15-week −0.005**; the two-week end-point slope is −0.047. The rule written into the script: the
   trend window is the current regime, never shorter than the regime's lowest point plus its rebound — the regime began when
   the series left the 570–590 level in week 38, so the window is fifteen weeks and contains the week-39 trough.
   - `SHRINK_TREND = 0.5`: the no-change null has beaten eight of twenty-one directional calls.
   - `G0_SD = 0.13`: the sd of the weekly log step over weeks 31–52 is 0.103; the OLS slope averages fifteen weeks.
   - `PHI = 0.70`, **`G_LONGRUN = −0.01` (held)**. The attractor was set to −0.01 last run by the series' three-decline rule. On
     the cumulative basis week 52 printed +0.2 % (432 vs 431), which the rule would read as the run ending; on the organic
     basis it printed −7.7 %, a fourth decline. The attractor is decided on the organic series, because the +33 that makes the
     difference is a ledger re-basing, not transmission. What agrees with the lean: Ituri 187 → 153 → 141 → **107** (its
     lowest week of the plateau; Rwampara 20 → 7, Mangala 15 → 2; Ituri's DPS: eight zones 581 → 415 between weeks 45 and 50);
     Haut-Uélé 6 → 4; the published model (build 22 Dec, data to 18 Dec) Rt 0.85–1.01 (30 %), growth −0.011 to +0.001/day, "0
     of 8 provinces more likely than not growing" (Nord-Kivu P(R > 1) 46 %, Ituri 15 %), its over-prediction at seven
     consecutive frozen cut-offs; the stated seven-day average 62 → 57/day; WHO AFRO 31's −7.8 % in week 50; four provinces
     42+ days silent. What argues against: Nord-Kivu 284 → 317 (73 % of the week; **Beni 128 = its highest week ever**, Oicha
     32 → 44, Katwa 23, Kalunguta 24); the model's zone P(R > 1) Katwa 54 %, Kalunguta 53 %, Mutwanga 42 %, Oicha 42 %;
     Nord-Kivu new-sample positivity 13–21 % with 26–38 samples pending a day; contact follow-up collapsing (NK 65 %, Mutwanga
     30 %, Beni 1,107 never seen); the Kisangani island cluster; the abandoned PoC; the ledgers (+42 / +153) that further
     re-basings would step toward. Held: −0.01/week is a halving time of ~70 weeks, a lean rather than a trend.
   - `G_INNOV_SD = 0.10`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic mean path is g = −0.004, −0.006, −0.007, −0.008 → 413.2, 410.7, 407.7, 404.4 expected organic cases before
   the holiday factor; after it 405.0, 406.6, 407.7, 404.4; the median simulated path growth is −0.006/week.
3. **Observation noise, the holiday factor and the re-basing batches.** Reported weekly counts are negative-binomial around
   the path mean with `NB_SIZE_CASES = 80` (CV ≈ 0.11 at 415/week; stated daily counts ranged 47–71 this week) and a
   **reporting-shock mixture**: with probability **`P_SHOCK = 0.25`** (held) a week's reported count is multiplied by
   `exp(N(0, SHOCK_SD = 0.22))` — the precedents listed in the script (now including the Christmas 55 / 47 pair with Nord-Kivu's
   data missing), plus the named one-off events of §2.5 inside +1/+2 (the abandoned PoC, the strikes, the FARDC assault, the
   cartridge shortage, the silent Ituri PoC on the suppressing side; the Kisangani cluster, the new CTEs, the deferred
   Christmas work on the other). Symmetric by design. **`HOLIDAY_REPORT_FACTOR = (0.98, 0.99, 1.00, 1.00)`** multiplies the
   *mean* of the reported count in +1 (28 Dec – 3 Jan, New Year's Day) and +2 (4–10 Jan, the 4 Jan holiday). Last run set 0.97
   for Christmas week and 0.98 for this New Year week; Christmas realised −7.7 % on the organic series (the dip on 25–26 Dec:
   55, 47 against 71 and 59 around it, with Nord-Kivu's data missing both days) — larger than the −3 % assumed, though part of
   it is the lean and part a deferral that re-enters +1. The factor is kept at −2 % / −1 % rather than raised, because one
   holiday Friday in +1 (as Christmas was) is offset by the Christmas backlog (30 pending NK samples, the ND days, 65–76 EDS
   backlogs/day) unwinding into the same week; the shortfall is assumed to re-enter within the late-reporting window (§8,
   `LR_CASE_BACKLOG_P` raised) rather than be lost. **New this run — re-basing batches** (`CASE_BATCH_P = (0.25, 0.30, 0.30,
   0.30)`, `CASE_BATCH_SIZE = 25`, `CASE_BATCH_SIZE_SD_LOG = 0.6`): each horizon week independently, with probability 0.25 at +1
   (holiday week, fewer validation meetings) and 0.30 after, a positive batch of 25 × exp(N(0, 0.6)) cases (90 % ~9–67; the
   33 realised and the ~42 of Nord-Kivu case gap still open are inside) enters the reported count, on top of the organic NB
   draw. Evidence: the Kayna / Alimbongo re-basing is the first positive case batch of the plateau larger than the +3 Yakoma
   entry; N-0222 names "écarts de compteurs entre tableaux" and lab-register harmonisation as a recurring challenge; ECDC
   keeps DRC data "under continuous review and harmonisation"; WHO AFRO 31 warns of "inconsistencies due to retrospective
   updates"; medium batches landed in one of the last nine weeks, but the exercise is visibly active. Expected contribution
   ≈ +7 cases at +1 and +9 a week after (the script prints 7.4, 9.1, 9.0, 9.0); negative revisions (the −10 Beni, the −2
   Lubunga) are small precedents left inside the shock mixture. **No day of the +1 week is observed** (`OBSERVED_IN_WINDOW =
   []`), so the whole week is simulated. Expected +1 cases on the mean path = 405 organic + 7 batch ≈ 412; the simulated
   median is **411** (organic 403).
4. **Deaths.** (a) Organic: reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`,
   negative-binomial with `NB_SIZE_DEATHS = 50`, where `dcr` is logit-normal around `DCR_MEAN = 0.590` (the last four organic
   weeks' deaths divided by the same lagged mix: 0.634, 0.557, 0.563, **0.602**) with `DCR_SD_LOGIT = 0.15` and no drift.
   `DCR_LAG_WEIGHT = 0.35` because roughly a third of a week's confirmed deaths are deaths in care of cases confirmed earlier
   (community deaths, 60 % of the stated total, are confirmed and counted as cases on the same day). The mean is two points
   above last run's 0.572: week 52 printed 20 CTE deaths a day on 25–26 Dec and the mix is now 73 % Nord-Kivu (CFR 57.3 %, Beni
   65.4 %); the cumulative CFR is 50.5 %, the model's delay-corrected confirmed CFR 48.3 % (45.3–51.2 %), and the SSRN
   decomposition attributes the CFR rise to the Beni / Katwa / Butembo share of new cases (12 → 33 %), which rose again. The
   organic +1 death median is **238** against a level of 245.5 (the holiday factor and the lean). (b) **Death batches**
   (`DEATH_BATCH_P = (0.25, 0.30, 0.30, 0.30)`, `DEATH_BATCH_SIZE = 12`, sd 0.6; 90 % ~4–32; the +13 realised and the +4 silent
   Ituri deaths inside), drawn independently of the case batches (deaths-only and cases-only re-basings have both occurred);
   expected +3.6 at +1, +4.3 after. (c) **Large revision mixture** (`DEATH_REVISION_P_CUM = (0.05, 0.10, 0.15, 0.19)`,
   `DEATH_REVISION_SIZE = 200`, `DEATH_REVISION_SIZE_SD_LOG = 0.45`): on each path a provincial-base reconciliation step enters
   the INSP cumulative death series in at most one horizon week, with cumulative probability 0.05 by the end of +1, 0.10 by +2,
   0.15 by +3, 0.19 by +4 (hazard 0.05, 0.05, 0.05, 0.04), landing in that week's reported new deaths; its size is 200 ×
   exp(N(0, 0.45)), a central 90 % range of ~95–420 that puts the Nord-Kivu-type +116 / +153 landing near the centre and the
   Ituri-type +314 inside the upper half. Held near last run's 0.04 → 0.18: a notch up because the exercise has restarted in
   print, a notch below run 12-16's 0.06 → 0.20 because it is proceeding in small zone batches that drain the gap. Cases are
   untouched by this mixture (N-0169 left the Ituri case total unchanged). The script prints the realised share: the revision
   landed on 0.189 of paths (0.050 / 0.102 / 0.150 / 0.189 by +1…+4).
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution, i.e. the bounds of
the central q % interval; `median` is the 0.5 quantile. Counts are rounded to integers after quantile extraction and the
ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 (3 Jan) | 288 | 358 | **411** | 470 | 577 |
| cases | new | +2 (10 Jan) | 253 | 339 | **413** | 503 | 670 |
| cases | new | +3 (17 Jan) | 218 | 320 | **414** | 537 | 779 |
| cases | new | +4 (24 Jan) | 189 | 300 | **412** | 567 | 894 |
| cases | cumulative | +1 | 14,429 | 14,499 | **14,552** | 14,611 | 14,718 |
| cases | cumulative | +2 | 14,719 | 14,857 | **14,971** | 15,103 | 15,335 |
| cases | cumulative | +3 | 14,969 | 15,196 | **15,393** | 15,625 | 16,063 |
| cases | cumulative | +4 | 15,184 | 15,516 | **15,812** | 16,182 | 16,900 |
| deaths | new | +1 | 168 | 210 | **245** | 286 | 388 |
| deaths | new | +2 | 153 | 205 | **251** | 309 | 439 |
| deaths | new | +3 | 135 | 196 | **253** | 328 | 491 |
| deaths | new | +4 | 118 | 184 | **252** | 344 | 545 |
| deaths | cumulative | +1 | 7,307 | 7,349 | **7,384** | 7,425 | 7,527 |
| deaths | cumulative | +2 | 7,491 | 7,574 | **7,643** | 7,731 | 7,910 |
| deaths | cumulative | +3 | 7,658 | 7,793 | **7,909** | 8,055 | 8,319 |
| deaths | cumulative | +4 | 7,806 | 7,999 | **8,176** | 8,389 | 8,788 |

(The CSV carries all nineteen quantile columns; the `+1` cumulative row equals 14,141 + the `+1` new row at every column,
e.g. 14,141 + 411 = 14,552; 7,139 + 245 = 7,384.)

**Interval width across horizons.** The +1 90 % band for new cases is 288–577 (×0.70–1.40 of the median; log half-width
0.34): a fully simulated week with the NB noise (CV 0.11), the growth prior (sd 0.13), the holiday factor, the 25 % shock
mixture and the batch mixture (the organic band is 283–567). It widens to 253–670 at +2 (×0.61–1.62), 218–779 at +3 and
189–894 at +4 (×0.46–2.17) as the AR(1) growth path compounds — the upper tail widens faster than the lower in count space
because the paths are lognormal-like. The cumulative bands widen more slowly in relative terms (14,429–14,718 at +1 = ±1.0 %,
15,184–16,900 at +4 = −4 % / +7 %) because the anchor is fixed and only the increments are uncertain. The death bands are
relatively wider (+1 ×0.69–1.58) for the lower NB size, the ratio's own uncertainty, the death batches and the revision
mixture's right tail (388 at hi90 at +1 against 340 without batches and revision).

**Reading.** The central path is a plateau with a faint lean, flat in print: +1 at 411 (an organic 403 under the New Year
factor plus an expected +7 of re-basing), then 413, 414, 412 as the holiday factor lifts, the attractor pulls at −1 %/week
and the batch expectation rises to +9. The probability that +1 prints below week 52's 432 is 0.60; below the organic 399,
0.44. The published model's 468 (344–634) for the week to 25 Dec (now realised at 435 = 14,001 − 13,566, under its median but
inside its 90 % band) sits at this run's hi30; its frozen one-week forecasts have over-predicted at the centre at every
cut-off since early November, so its central value is read as information about the upper half of the distribution. Deaths follow at ~0.59 of cases with an expected +4 of death batches and a 5 %
chance of a +200-type reconciliation step at +1 (19 % by +4). Watch-points that would move the next run: a New Year week
under ~370 stated (a second holiday dip of Christmas's size) would raise the holiday factor for future holidays and confirm
the lean; a Nord-Kivu stated week above ~320 with Beni still at 120+ and Oicha rising would reverse the lean; a Tshopo batch
from Kisangani; a second re-basing (Katwa, Beni, Mandima) landing; the PoC re-staffed or the strikes spreading; N-0228's
publication timing.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases** (cumulative basis): 475 → 383 → 487 → 463 → 486 → 508 → 472 → 458 → 442 → 454 → 480 → 474 → 438 → 431 → 432;
  organic: … 431 → 399. Log steps (organic) −0.22, +0.24, −0.05, +0.05, +0.04, −0.07, −0.03, −0.04, +0.03, +0.06, −0.01,
  −0.08, −0.02, −0.08; fifteen-week OLS slope **−0.005/week** (three-week −0.047); doubling time on the fifteen-week slope
  ~140 weeks (i.e. none); the series' one-step noise sd is 0.103. Rt proxies: the published model's Rt 0.85–1.01 (30 %) on
  data to 18 Dec, growth −0.011 to +0.001/day; genomicepi's 0.99 (0.89–1.11) on 18 Nov; this run's own two-week organic
  ratio 399 / 431 = 0.93 and the cumulative-basis ratio 1.00. Provincially: Nord-Kivu +12 % (organic 284 → 284 = flat on the
  stated basis), Ituri −24 %, Haut-Uélé −33 %, Tshopo 0 → 4.
- **New deaths**: 222 → 192 → 224 → 233 → 221 → 285 → 239 → 228 → 239 → 239 → 250 → 302 → 251 → 244 → 260 (organic 247); log
  steps +0.05, +0.19, −0.18, −0.03, +0.06 (organic +0.01); fifteen-week OLS slope **+0.014/week** — the deaths series drifts
  up with the Nord-Kivu share; the ratio to lagged cases 0.634, 0.557, 0.563, 0.602.
- **Regime label** (`TP_CURRENT_REGIME = "plateau"`): fifteen weeks inside 383–508 on the cumulative basis; the organic 399
  and the re-based 432 are both inside one noise sd of the level (415); neither a holiday dip nor a ledger batch makes a
  regime. The lean is carried by the Numbers attractor (−0.01), which the classifier reads through the paths.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 *reported* paths of `new_c` (and `new_d`) — batches and revisions included,
since the regimes are defined on the reported series — and computes at each horizon k the net log change
`r_k = log(new_k / level)` against the organic level (415.0 cases / 245.5 deaths). With `TP_PLATEAU_BAND = 0.15` (one and a
half noise sds; a net change inside ±15 % is not distinguishable from the plateau's own noise) and `TP_EXCURSION_BAND = 0.30`:

- `reacceleration`: r_k > +0.15 (new_k > 482 cases / 285 deaths at the end of +k);
- `peak_decline`: r_k < −0.15 (new_k < 357 cases / 211 deaths);
- `plateau`: |r_k| ≤ 0.15 **and** some intermediate horizon j < k left ±0.30 (an up-then-back or down-then-back excursion:
  the net change is near zero but the dynamics did change; zero at +1 by construction);
- `continued_trend`: |r_k| ≤ 0.15 with no such excursion — the plateau simply persists.

Path weights are uniform, so each probability is the share of paths in the regime; `any_substantial_change` is the sum of
the three change regimes and `continued_trend` its complement (components rounded first so the identities hold exactly in the
CSV). Results:

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | **0.54** | 0.46 | 0.00 | 0.25 | 0.21 |
| cases | +2 | 0.35 | 0.65 | 0.04 | 0.31 | 0.30 |
| cases | +3 | 0.23 | 0.77 | 0.07 | 0.35 | 0.35 |
| cases | +4 | 0.16 | 0.84 | 0.09 | 0.38 | 0.37 |
| deaths | +1 | **0.49** | 0.51 | 0.00 | 0.26 | 0.25 |
| deaths | +2 | 0.31 | 0.69 | 0.07 | 0.28 | 0.34 |
| deaths | +3 | 0.19 | 0.81 | 0.11 | 0.32 | 0.38 |
| deaths | +4 | 0.12 | 0.88 | 0.14 | 0.35 | 0.39 |

Reading against the Numbers rows: at +1 the cases' `peak_decline` mass (0.25) is the share of paths below 357, which sits
just under the Numbers lo50 (358) — i.e. a quarter of the distribution; the `reacceleration` mass (0.21) is the
share above 482, between hi50 (470) and hi60 (486). Both tails are larger than last run's (0.31 / 0.13 became 0.25 / 0.21)
because the band is now centred on an organic level below the scored week and no observed day narrows +1, and because the
batch mixture adds a right tail. From +2 the tails grow as the growth path compounds (the g quantiles are ±0.22 at every
horizon; what compounds is their product), and `plateau` appears as paths that leave ±30 % and return (0.04 → 0.09). Deaths
start more evenly split (0.49 / 0.26 / 0.25) for the wider NB noise, the death batches and the 5 % revision landing at +1,
which alone is in `reacceleration`; by +4 the revision (19 %) and the deaths' upward drift make `reacceleration` the largest
single change regime (0.39). The probabilities are point-in-time, not cumulative, and need not be monotone (the components
are; the aggregate is because the plateau is a regime one can only leave, on these paths, by compounding).

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every one of the 40,000 Numbers paths, a weekly importation hazard per neighbour:

`h_i(k) = BASE_PER_CASE × level_cases × DEST_SHARE_i × PROXIMITY_i × (new_cases_k / level_cases)`

- **`BASE_PER_CASE`** = (`SPILL_PRIOR_EVENTS` + `SPILL_OBS_EVENTS`) / (`SPILL_PRIOR_CASES` + `SPILL_OBS_CASES`) = (2.0 + 1.9) /
  (3,470 + 11,840) = **2.55 × 10⁻⁴ confirmed export events per DRC confirmed case** (printed by the script). The Gamma prior
  is the Kivu 2018–20 precedent (two export events — Uganda June 2019 and the Goma-to-Uganda case — over 3,470 cases); the
  likelihood is this outbreak's export record since Uganda's last import of 16 Jul: the Kenyan index (Beni → Kampala → Nairobi,
  confirmed 6 Oct; weight 1.0), the Nigerian case (Abuja, 20 Oct; weight 0.5 for the disputed Uganda / DRC origin) and the
  Mutwanga patient who died in Uganda (Kasese, Oct; weight 0.4, never confirmed by Uganda) over ~11,840 DRC cases (2,300 →
  14,141). No new export event 21–29 Dec (US CDC 29 Dec, ECDC 23 Dec, Africa CDC 24 / 28 Dec, IOM 31; Kenya declared free 23
  Dec; South Sudan 119 alerts all negative; CAR 47 negative; Uganda "no cases").
- **`SPILL_DEST_SHARE`** (sums to 1 over the nine neighbours + "other"): Uganda **0.55**, South Sudan 0.08, **CAR 0.06** (was
  0.07), **Rwanda 0.08** (was 0.07), Republic of the Congo 0.04, Burundi 0.03, Tanzania 0.02, Zambia 0.01, Angola 0.01, other
  0.12. The one change: a point moves from CAR (a belt silent for a second week, Nord-Ubangi 46 days past its last case, 0
  alerts at the Yakoma / Gbadolite / Mobayi-Mbongo PoE, Bas-Uélé 79 days, the Viadana exposure elapsed) to Rwanda (the Kayna
  / Alimbongo re-basing, 3 → 20 and 6 → 22, reveals more transmission on the Butembo – Kanyabayonga – Goma road in southern
  Lubero than the national table showed; Kibirizi / Kanyabayonga and Goma still at one case each; Rwanda's 30-day entry bar
  and Rubavu quarantine unchanged). Uganda is held at 0.55: the only neighbour with realised precedent, the staging country
  of both October air exports, fronting 73 % of national incidence (Beni's record 128, Oicha 44, Mutwanga 33), with the MoH's
  own "continued movement … through ungazetted crossing points" and ~100 irregular entries a day at Mpondwe (Oct), IOM's
  festive-season warning and Uganda's screening data "Not available"; shaded by the land border still closed to general
  traffic, the 21-day quarantine, the 34-district gathering ban (enforced at Kagadi on 23 Dec), Fort Portal's ~250 alerts a
  week, and both October exports having been confirmed outside the neighbour set. South Sudan 0.08 held (the highest neighbour
  alert volume, 80/week, all negative; open borders; WHO's own 99 % importation estimate; containment judged inadequate in
  the October drill; yellow fever in Yei / Morobo; but Aru / Ariwara / Mahagi 0 and Haut-Uélé 4). Burundi 0.03 held (the
  Gatumba influx is from Uvira, where Sud-Kivu has had no case since 29 May; 0 alerts).
- **`SPILL_PROXIMITY`** carries what changed *inside* the national count — the border belt's share of incidence
  (`BORDER_BELT_WEEKLY`): **Uganda 1.5 → 1.4** (belt share 11.6 % → 8.3 % of the organic week; two-week mean 9.9 % against the
  8.1 % that set 1.5; Mutwanga 49 → 33 with 13, 10, 5, 0, 0, 4 over 22–27 Dec; held above 1.3 because Mutwanga's follow-up fell
  to 30.4 %, a Mutwanga physician died of BDBV on 27 Dec, a body was intercepted at the Kasenyi / Tchomia PoC on 27 Dec, the
  Beni-area PoC are abandoned, Beni itself is one to two hours from Kasindi and festive mobility peaks in +1); **South Sudan
  1.1** (held: belt 0.5 %, Watsa's import from Beni, Haut-Uélé PoE completeness 29 %, two escapees); **CAR 1.1 → 1.0** (belt 0,
  no contacts, 0 PoE alerts); all others 1.0.
- `P(imported by +k) = 1 − exp(−Σ_{j≤k} h_i(j))` on each path; **local transmission** = importation by week j × `SPILL_ONWARD_P`
  (Uganda 0.35, South Sudan 0.45, CAR 0.45, Rwanda 0.25, Congo 0.40, Burundi 0.40, Tanzania 0.35, Zambia 0.35, Angola 0.35;
  unchanged) observable from week j + 1 (`SPILL_LOCAL_LAG_WEEKS = 1`; 0.35 partial credit within the same week), clipped to
  ≤ imported.
- **`EXPOSURES`** (realised before the cutoff, independent of the path): the CAR Viadana exposure is **retired** (three weeks
  elapsed, Bas-Uélé 0 positives); the South Sudan exposure for the two Haut-Uélé CTE escapees is **reduced** 0.002 → 0.001,
  front-loaded (0.60 by +1).
- **`ANY_NEIGHBOUR`** is computed on each path as 1 − Π_i (1 − p_i) — neighbours conditionally independent *given the DRC
  path* — then averaged, so the shared DRC trajectory induces positive dependence; the rounded value is held inside
  max_i p_i ≤ ANY ≤ min(1, Σ_i p_i) and made non-decreasing. Current weekly hazards (`_H_now`, printed): Uganda 0.0815, South
  Sudan 0.0093, Rwanda 0.0085, CAR 0.0063, Congo 0.0042, Burundi 0.0032, Tanzania 0.0021, Zambia / Angola 0.0011.

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported +1 | +2 | +3 | +4 | local +1 | +2 | +3 | +4 |
|---|---|---|---|---|---|---|---|---|
| Uganda | **0.079** | 0.153 | 0.223 | **0.288** | 0.010 | 0.037 | 0.062 | 0.086 |
| South Sudan | 0.010 | 0.020 | 0.030 | 0.040 | 0.001 | 0.006 | 0.010 | 0.014 |
| Rwanda | 0.009 | 0.017 | 0.026 | 0.035 | 0.001 | 0.003 | 0.005 | 0.007 |
| Central African Republic | 0.006 | 0.013 | 0.020 | 0.026 | 0.001 | 0.004 | 0.007 | 0.010 |
| Republic of the Congo | 0.004 | 0.009 | 0.013 | 0.018 | 0.001 | 0.002 | 0.004 | 0.006 |
| Burundi | 0.003 | 0.006 | 0.010 | 0.013 | 0.000 | 0.002 | 0.003 | 0.004 |
| Tanzania | 0.002 | 0.004 | 0.007 | 0.009 | 0.000 | 0.001 | 0.002 | 0.003 |
| Zambia | 0.001 | 0.002 | 0.003 | 0.004 | 0.000 | 0.000 | 0.001 | 0.001 |
| Angola | 0.001 | 0.002 | 0.003 | 0.004 | 0.000 | 0.000 | 0.001 | 0.001 |
| **ANY_NEIGHBOUR** | **0.112** | 0.213 | 0.304 | **0.385** | 0.014 | 0.054 | 0.092 | 0.128 |

(Intermediate horizons for the smaller neighbours are in the CSV; every series is non-decreasing, local ≤ imported, and ANY
sits inside its bounds, e.g. +4 imported: max 0.288 ≤ 0.385 ≤ Σ 0.437.) Compared with last run (Uganda 0.086 → 0.314, ANY
0.121 → 0.414): Uganda is lower by the multiplier (1.5 → 1.4) and the lower level (433 → 415); CAR lower by its share,
multiplier and exposure; Rwanda higher by its share; South Sudan unchanged. Drivers that could not be assessed: Uganda's own
alert and test counts for the window (IOM "Not available"; the Daily Monitor border piece and the IFRC Mpondwe feature
unreadable), whether Uganda's border measures changed over the holidays, Lake Albert and informal-crossing volumes, the
South Sudan MoH figures after 19 Dec, any Rwanda / Burundi / Tanzania statement in the window, and the extent of the
Kisangani cluster (far from every border, but a river hub).

---

## 7. Underreporting (present-state nowcast)

### 7.1 Method

`reporting_rate_draws` combines named signals — each a (median reporting rate, logit-scale sd) pair — by precision weighting
on the logit scale, then widens the posterior by `UR_EXTRA_SD = 0.35` for the blind spots all surveillance-derived signals
share, and draws 40,000 values; `underreporting_rate = 1 − rr` and `underreporting_factor = 1 / rr` are taken quantile by
quantile from the same draws (so the medians map to medians and the bounds swap sides). Signals this run (`UR_SIGNALS_CASES`,
`UR_SIGNALS_DEATHS`; changes in bold):

| metric | signal | median | logit sd | rests on |
|---|---|---|---|---|
| cases | epiforecasts `p_drc_national` (confirmed / modelled infections) | 0.58 | 0.50 | 30 % 0.525–0.636, 90 % 0.387–0.812 (build 22 Dec, data 18 Dec; not rebuilt) |
| cases | epiforecasts onset-triangle ascertainment | 0.40 | 0.50 | 30 % 0.364–0.431, 90 % 0.270–0.542 |
| cases | **genomic-epidemiology detection estimate (new)** | **0.31** | 0.60 | genomicepi.com (17 Dec): detection ≈ 31 % (29–32 %) for 18 Nov – 1 Dec; an unreviewed web source, wide sd |
| cases | MoH "confirmed = one third of all cases" | 0.35 | 0.60 | AP 13 Oct; ECDC 23 Dec "larger than currently reported"; WHO DG "detected late or not at all"; HPW "27 % of expected contacts listed" |
| cases | chain visibility (known-contact share) | **0.27** (was 0.29) | 0.60 | 11 % of confirmed cases were known contacts (Africa CDC); follow-up 80.9 → 71.2 % (NK 65.4 %, Beni 1,107 never seen, Mutwanga 30.4 %); NK data "ND" 25 Dec; Mabalako ~1,100 lost; Kisangani tracing restarting "à zéro"; "one case in three found only after death" |
| cases | alert cascade | **0.39** (was 0.41) | 0.50 | 61.2 % of validated alerts tested (SE41) × ~0.75 alerted; samples 578 → 416 with NK positivity rising to 21 % on 26–38 pending/day; cartridge shortage; PoC abandoned; 15/62 Ituri PoC silent; HU PoE 29 %; the FARDC assault; the strikes; Kisangani's 30 deaths uninvestigated for a month |
| cases | CFR coherence | 0.60 | 0.50 | observed 50.5 % vs HCW 28 %, trial cohort 24 %, historical BDBV 30–50 %, given rr_d ~0.72 |
| deaths | epiforecasts death ascertainment | 0.89 | 0.45 | 30 % 0.879–0.915, 90 % 0.795–0.950 (un-harmonised series) |
| deaths | community-death capture | **0.54** (was 0.57) | 0.50 | 60 % of stated deaths are community deaths (AFRO 31: 60 %; HPW 63 %); Kisangani > 30 community deaths before any confirmation; 65–76 EDS backlogs/day, 77 burials postponed, EDS failures / refusals, the forced Kabondo burial, bodies at PoC; Mandima +98, NK ledger +153; zero probable deaths reported |
| deaths | excess-grave satellite analysis | 0.55 | 0.60 | Reuters 23 Nov: Bunia 1,077 excess vs 707 official by early Nov; no new analysis |
| deaths | CFR coherence | 0.68 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ~0.43, true CFR 35–45 % |

Posterior on the logit scale (printed by the script via the draws): cases mean −0.30, sd 0.40 (→ median 0.43); deaths mean
+0.94, sd 0.44 (→ 0.72). The new genomic signal and the three downward nudges move the case median 0.451 → 0.428; the deaths
median 0.726 → 0.719. Signals that could not be assessed: a serosurvey (none); a case-mix-adjusted CFR for the window; the
share of the Kisangani deaths that will ever be swabbed; Uganda's or any neighbour's independent estimate.

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.277 | 0.361 | **0.428** | 0.494 | 0.593 |
| cases | underreporting_rate | 0.407 | 0.506 | **0.572** | 0.639 | 0.723 |
| cases | underreporting_factor | 1.69 | 2.02 | **2.34** | 2.77 | 3.61 |
| deaths | reporting_rate | 0.555 | 0.656 | **0.719** | 0.775 | 0.840 |
| deaths | underreporting_rate | 0.160 | 0.225 | **0.281** | 0.344 | 0.445 |
| deaths | underreporting_factor | 1.19 | 1.29 | **1.39** | 1.52 | 1.80 |

Coherence: `underreporting_rate` lo90 = 1 − `reporting_rate` hi90 (0.407 = 1 − 0.593); `underreporting_factor` hi90 = 1 /
`reporting_rate` lo90 (3.61 = 1 / 0.277). Implied true burden at the anchor: 14,141 / 0.428 ≈ **33,000 infections** (90 %
23,800–51,000) and 7,139 / 0.719 ≈ **9,900 deaths** (8,500–12,900); the implied true CFR ≈ 0.30, consistent with the
historical BDBV range once the HCW and trial cohorts are weighed. The model's cumulative-infection band (20,000–39,900 at
18 Dec) sits inside this run's.

---

## 8. Late reporting (recent-week backfill, cohort = week 52 by onset / by date of death)

### 8.1 Method

`simulate_late` draws, for each of 40,000 scenarios, a delay distribution and simulates a cohort of 400 eventually-reported
events occurring uniformly over the seven days of the week, then records the share reported by the week's end (`unreported_this_week`
= 1 − that share), and by 7, 14, 21, 28 days after it (`still_unreported_+k`); `late_report_+k` is the incremental share
arriving in week +k. The identities `unreported_this_week = Σ late_+k + still_+4` and `still_+k = unreported_this_week −
Σ_{j≤k} late_+j` hold exactly on every scenario; the CSV quantiles are taken per quantity, so they hold only approximately
for the medians (gap printed: +0.005 cases, +0.012 deaths).

- **Cases**: onset → confirmed-report delay = mixture of a *fast* gamma (mean `LR_CASE_DELAY_MEAN = 7.0` d × exp(N(0, 0.15)),
  shape 2.2) and a *backlog* gamma (mean 21 d, shape 2) with weight **`LR_CASE_BACKLOG_P = 0.19`** (was 0.16; × exp(N(0, 0.5))).
  The fast component matches WHO AFRO ESR 29's onset-to-report median 5 d / 90th percentile 14 d and the published model's
  7-day reporting share (30 % 0.544–0.560, fitted on pre-holiday data; this run's mixture gives ~0.50 — deliberately under
  it). The backlog share rises because the Christmas week deferred investigation, sampling and data entry of exactly this
  cohort (NK contact and CTE data "ND" 25–26 Dec, Haut-Uélé's contacts not transmitted, samples 578 → 416, 26–38 NK samples
  pending a day on a cartridge shortage, 1,107 Beni contacts never seen, Mutwanga 30 %), the Kayna / Alimbongo batch shows
  weeks-old ledger catch-ups do arrive, the Kisangani cluster's cases will enter with a long delay if at all, the Beni-area
  PoC are abandoned and New Year's Day sits in +1; against it the Ituri labs ran 183–217 samples a day without closure.
- **Deaths**: death → confirmed-death delay fast gamma mean `LR_DEATH_DELAY_MEAN = 3.3` d (× exp(N(0, 0.20)), shape 1.6:
  in-care deaths next day, community deaths by post-mortem swab in 1–4 d) with backlog weight **`LR_DEATH_BACKLOG_P = 0.18`**
  (was 0.16; mean 21 d): the visible queue is longer (65–76 EDS backlogs/day in Nord-Kivu, 77 burials postponed on Christmas
  Day, EDS failures at Durba and Banase, bodies intercepted at PoC, the forced Kabondo burial, four silent Ituri deaths entering
  three days late) and the harmonisation channel (Kayna / Alimbongo +13 net; Mandima +98; Nord-Kivu +153) is active again.
  The part of the gap the Reuters grave analysis says is never recovered belongs to underreporting, not here.
- `LR_PUBLICATION_LAG_DAYS = 0`: counts are keyed on the reporting date, so the holiday upload lags (1.4–3 days) are not part
  of the delay.
- Signals that could not be assessed: an onset line list (none published after SitRep 200); the lab turnaround over the
  New Year; how many of the Kisangani deaths will be swabbed retrospectively.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.698 | 0.750 | **0.785** | 0.818 | 0.858 |
| cases | late_report_fraction | +1 | 0.377 | 0.430 | **0.460** | 0.487 | 0.520 |
| cases | late_report_fraction | +2 | 0.120 | 0.157 | **0.185** | 0.210 | 0.245 |
| cases | late_report_fraction | +3 | 0.030 | 0.050 | **0.065** | 0.083 | 0.112 |
| cases | late_report_fraction | +4 | 0.010 | 0.020 | **0.030** | 0.040 | 0.062 |
| cases | still_unreported_fraction | +1 | 0.203 | 0.270 | **0.323** | 0.380 | 0.465 |
| cases | still_unreported_fraction | +2 | 0.068 | 0.103 | **0.135** | 0.175 | 0.250 |
| cases | still_unreported_fraction | +3 | 0.030 | 0.050 | **0.070** | 0.095 | 0.147 |
| cases | still_unreported_fraction | +4 | 0.015 | 0.027 | **0.040** | 0.055 | 0.090 |
| deaths | unreported_this_week | 0 | 0.417 | 0.490 | **0.542** | 0.597 | 0.680 |
| deaths | late_report_fraction | +1 | 0.287 | 0.335 | **0.370** | 0.402 | 0.445 |
| deaths | late_report_fraction | +2 | 0.030 | 0.050 | **0.068** | 0.090 | 0.127 |
| deaths | late_report_fraction | +3 | 0.012 | 0.023 | **0.035** | 0.050 | 0.080 |
| deaths | late_report_fraction | +4 | 0.007 | 0.015 | **0.022** | 0.032 | 0.055 |
| deaths | still_unreported_fraction | +1 | 0.078 | 0.123 | **0.162** | 0.218 | 0.330 |
| deaths | still_unreported_fraction | +2 | 0.037 | 0.065 | **0.093** | 0.131 | 0.213 |
| deaths | still_unreported_fraction | +3 | 0.022 | 0.040 | **0.057** | 0.083 | 0.137 |
| deaths | still_unreported_fraction | +4 | 0.012 | 0.025 | **0.035** | 0.052 | 0.085 |

Reading: 79 % of the week-52 cases that will ever be confirmed were not yet in the series at the anchor (the week's onsets
mostly confirm in the following week), 46 % arrive in the week to 3 Jan, 19 % in the week to 10 Jan, and ~4 % after four weeks
(the backlog tail — up from 3 % last run); for deaths 54 % were pending at the anchor, 37 % arrive in the first week and
~3.5 % after four. The right-truncation magnitude is large for cases (a median 7-day fast delay plus a 19 % slow tail) and
moderate for deaths; the delay shape is "fast lab catch-up with a dragged backlog", the backlog a little heavier than last
run for the holiday and the active re-basing.

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points

The regime probabilities are computed by `classify_paths` from the same 40,000 paths of `new_c` and `new_d` that produce the
Numbers quantiles (§5.2), never from the median alone: each path is classified at each horizon by its own net change and the
path weights (uniform) are summed. The median case path (411 at +1) is `continued_trend`; 0.25 of the paths end +1 below 357
and 0.21 above 482, and these tails are the lo50-ish and hi55-ish regions of the Numbers distribution (lo50 358, hi50 470,
hi60 486). The deaths' `reacceleration` at +1 (0.25) contains the 0.05 of paths on which the large revision lands and the
paths with a death batch (the Numbers hi90 for +1 deaths, 388 vs 340 without batches and revision, is the same mass). The
attractor (−0.01) the classifier reads is the Numbers attractor; the classifier's reference level (415.0 / 245.5) is the
Numbers level; the paths it classifies are the reported paths, batches included, as the regimes are defined on the reported
series — which is why a re-basing can print a `reacceleration` without any change in transmission (§5.2).

### 9.2 Numbers ↔ Underreporting

The Numbers forecast *reported* counts. Ascertainment is assumed **stable over the window** at the nowcast's level (cases
0.43, deaths 0.72), with three named exceptions that are changes in reporting, not in transmission: the `HOLIDAY_REPORT_FACTOR`
(−2 % / −1 % of the mean at +1 / +2, a deferral recovered in late reporting), the reporting-shock mixture (25 % per week,
symmetric; the strikes, the abandoned PoC, the Kisangani batch risk) and the **re-basing batches** (an expected +7–9 cases and
+4 deaths a week; a transfer of already-ascertained cases from provincial ledgers into the national series, so neither a change
in true incidence nor in the long-run reporting rate — they *are* the late arrival of reports the nowcast counts as "ever
reported"). The reported death-to-case relationship (0.590 of the lagged organic case mix) is consistent with the different
ascertainment of the two series: rr_d / rr_c = 0.719 / 0.428 = 1.68, so a true CFR of ~30 % (§7.2) is reported as 0.30 × 1.68
≈ 0.50 — the observed cumulative CFR (50.5 %) — and the weekly ratio of 0.59 is that cumulative CFR plus Nord-Kivu's
higher-CFR weight (73 %) in the current mix. The death-revision mixture is likewise a change in *reported* deaths with no
change in true deaths, which is why it sits in Numbers and in late reporting (§9.3) and not in the reporting-rate nowcast.

### 9.3 Late reporting ↔ Underreporting

The two partition the missing reports: underreporting is the share that never arrives (1 − rr), late reporting the delay
among the share that does. Implied share of the week-52 cohort's *true* cases reported by +k, `rr × (1 − still_+k)` with the
medians (printed by the script): cases **0.290, 0.370, 0.398, 0.410** (→ 0.428 as k → ∞); deaths **0.602, 0.653, 0.678,
0.694** (→ 0.719). Plausibility: by +2 (10 Jan) about 37 % of the true week-52 infections and two-thirds of the true week-52
deaths are in the confirmed series, the remainder being either in the backlog (a few per cent) or never ascertained (57 % of
cases, 28 % of deaths). This matches the model's picture (reported-by-T onsets against 20,000–39,900 onsets to date) and the
WHO reading that a third of confirmed cases are found only after death (those enter the series with a death-length delay and
are part of the "fast" component here). The assumption that the cohort's ascertainment matches the nowcast is stated, not
tested; a Christmas week with Nord-Kivu's data missing for a day and Mutwanga's follow-up at 30 % could ascertain *less* than
the average, in which case the cohort's eventual rr is below 0.43 and the +1/+2 reported counts in Numbers are
correspondingly lower — the direction the holiday factor and the attractor already lean.

### 9.4 Late reporting ↔ Numbers

Late reports arriving inside the horizon weeks are part of the reported counts in Numbers. On the plateau the inflow of
newly confirmed cases from earlier onset weeks balances the outflow of the current week's unreported cases: a week's reported
count ≈ 0.21 × (this onset week's eventual total) + 0.46 × (last week's) + 0.19 × (two weeks ago) + … — stable weights on a
stable series give the stable level the Numbers use. Two places where the deliverables share an assumption: (i) the holiday
shortfall is deferred, not lost (`LR_CASE_BACKLOG_P` 0.19), so the Numbers do not add it back explicitly in +3/+4 and the
nowcast is untouched; (ii) the re-basing batches of Numbers (`CASE_BATCH_*`) and the backlog component of late reporting
describe the same mechanism from two ends — the batches are the arrival, in the national series, of reports that an earlier
cohort's "still unreported" tail contained; the week-52 cohort's own 4 % four-week tail is of that kind. **Reading the recent
dip in this light**: the stated Christmas week (398) is partly real easing (the attractor, Ituri's fall), partly deferral (the
ND days, the pending samples) that re-enters +1; the scored series did not dip only because a batch landed. A rebound week in
+1 of ~430–460 stated would therefore not be a reacceleration of transmission, and the classifier's `reacceleration` threshold
(482) is set above that range for that reason. The death-revision mass (5 % at +1, 19 % by +4) is the same "pending confirmed
deaths of earlier cohorts" that the late-reporting backlog component (0.18) describes for the current cohort; both are in the
same direction and neither is in the nowcast.

### 9.5 Spillover ↔ the rest

Same anchor (14,141 / 7,139 at 27 Dec), same level (415.0), same paths: every neighbour's hazard scales with the simulated
national weekly cases on the path (batches included — a re-based case is not an exportable one, but at +7–9 a week on 415 the
distortion is 2 %, inside the rounding), so the Turning-point `reacceleration` tail is where most importation mass sits and
the `peak_decline` tail where least; the slightly lower level and leaning path leave the four-week cumulative probabilities a
little below last run's except where a share moved. The hotspot read is shared: Nord-Kivu at 73 % of incidence with Beni's
record week and Mutwanga's follow-up at 30 % drives Uganda (multiplier 1.4) and, through the provincial shares and the
southern-Lubero re-basing, Rwanda; Ituri's fall to 107 and Haut-Uélé's to 4 keep South Sudan at 1.1 with one small exposure;
the silent Nord-Ubangi belt returns CAR to 1.0. The underreporting nowcast enters implicitly: the base rate is per *confirmed*
case and the export precedents were themselves confirmed abroad, so unascertained DRC cases are inside the rate; a
neighbour's detection capacity (Uganda's screening data unavailable; CAR's isolation sites just operational; South Sudan's
informal crossings) is what limits `imported_case` to *officially confirmed* cases and is carried by the destination shares.

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** (16 rows): header exact; lo90 ≤ … ≤ median ≤ … ≤ hi90 on every row; all counts non-negative integers;
  cumulative ≥ anchor (14,141 / 7,139) at every quantile; cumulative non-decreasing across +1…+4 at every quantile; `+1`
  cumulative = anchor + `+1` new at every one of the nineteen quantile columns.
- **Turning points** (40 rows): `continued_trend + any_substantial_change = 1` and `any_substantial_change = plateau +
  peak_decline + reacceleration` exactly (components rounded first); all probabilities in [0, 1]; computed from the Numbers
  paths; non-monotone across horizons allowed.
- **Spillover** (80 rows): non-decreasing across +1…+4 for every neighbour and event; `local_transmission ≤ imported_case`
  everywhere; `max_i p_i ≤ ANY_NEIGHBOUR ≤ min(1, Σ_i p_i)` at every horizon and event (e.g. +4 imported: max 0.288 ≤
  0.385 ≤ Σ 0.437).
- **Underreporting** (6 rows): `underreporting_rate` = 1 − flipped `reporting_rate` within 0.0015 at every quantile;
  `underreporting_factor` = 1 / flipped `reporting_rate` within 0.02; rates in (0, 1]; ordering on every row.
- **Late reporting** (18 rows): `still_unreported` non-increasing in k and ≤ `unreported_this_week` at every quantile; all
  fractions in [0, 1]; the identities hold exactly on every scenario (median gap +0.005 / +0.012 printed).
- **Shared frame**: `forecast_date` 2026-12-30 and `anchor_date` 2026-12-27 identical in all five CSVs; `days_from_anchor`
  7 / 14 / 21 / 28; `horizon_date` 2027-01-03 / 01-10 / 01-17 / 01-24; `current_week_ending` 2026-12-27.
- **Determinism**: a second run of the script reproduced all five files byte for byte (md5 compared); the repository
  validator `scripts/validate_forecasts.py` passes.

---

## 11. Limitations

- **The organic / scored split is a judgment.** Stripping the Kayna / Alimbongo batch from the level and forecasting batches
  as a mixture is the coherent reading, but the batch probability (25–30 %/week) and size (median 25) rest on one realised
  event and two ledger gaps; if INSP re-bases Katwa (+81) or Beni in one go the +1 count could print 480+ without any change
  in transmission.
- **The holiday factor remains thin-evidence**: Christmas realised −7.7 % organic against an assumed −3 %; the −2 % for New
  Year assumes the Christmas backlog offsets the holiday, which is untested.
- **The attractor rule was applied on a series of my own construction** (organic); on the scored series the rule would have
  reset it to 0.
- **No observed day in +1**: the whole week is simulated, and N-0228's timing itself is uncertain over the holiday.
- **The Kisangani cluster is unquantified**: "> 30 community deaths" with no confirmed count could enter the series as a
  Tshopo batch of any size, or never; it sits only in the shock mixture and the batch tail.
- **The revision mixtures are guesses about a process that has restarted**: 5–19 % with a 95–420 size for the large step,
  25–30 % with 4–32 for death batches; the harmonisation could land as a zone allocation (national-neutral), a provincial-base
  step, a subtraction, or not at all.
- **Spillover rests on 1.9 weighted events**; the Uganda-side surveillance picture is blind for the window (IOM "Not
  available"; two relevant articles unreadable).
- **Underreporting has no serosurvey**; the new genomic signal is an unreviewed web estimate; every other signal is model- or
  surveillance-derived and the 0.35 extra sd is a judgment.
- **Late reporting has no onset line list** after SitRep 200 and is calibrated to a published model fitted on pre-holiday
  data.

---

## 12. Summary

The run anchors on an observed week: 14,141 confirmed cases / 7,139 confirmed deaths at Sunday 27 Dec (INSP N-0227), week 52
= 432 / 260 on the scored cumulative series but 398 / 243 stated — a Christmas week that printed flat only because INSP
re-based the Kayna and Alimbongo ledgers (+33 / +13) on 26 Dec — the fifteenth week of a 383–508 plateau, with Nord-Kivu at 73 %
of incidence (Beni's record 128, Oicha 44, Mutwanga 33), Ituri at its lowest (107), Haut-Uélé 4 and a Kisangani island cluster
announced but uncounted; no day of the +1 week is observed. The previous run's +1 calls were realised within 6–7 % on the
scored series (408 → 432, 242 → 260; 2 % on the organic series), both turning points as called, a small reconciliation step
landed, no neighbour case. The central path is a plateau with a faint lean, read on an organic level of 415 with re-basing
batches forecast explicitly: +1 median 411 new cases (90 % 288–577; New Year week, abandoned PoC, a −1 % attractor, a named −2 %
holiday factor, +7 expected re-basing), then 413, 414, 412; deaths 245 at +1 on a 0.590 ratio with +4 expected death batches and
a 5 % chance of a +200-type reconciliation step (19 % by +4); four-week cumulative medians 15,812 / 8,176. Turning points read
the same paths: continued plateau 0.54 at +1 with the tails 0.25 down / 0.21 up, even from +2; deaths 0.49 / 0.26 / 0.25.
Spillover: ANY_NEIGHBOUR imported case 0.11 → 0.39 over +1…+4, Uganda 0.08 → 0.29 (multiplier lowered to 1.4 on a belt back
to 8 %), South Sudan 0.04, Rwanda 0.04, CAR 0.03 at +4, local transmission anywhere 0.13 by +4; no neighbour has a case or a
pending alert. Case reporting is nowcast at 0.43 (90 % 0.28–0.59), death reporting 0.72 (0.56–0.84), an implied true burden of
~33,000 infections and ~9,900 deaths; 79 % of week 52's eventually-reported cases (54 % of deaths) were still unreported at the
anchor, 46 % (37 %) arriving in the week to 3 Jan and ~4 % after four weeks. The five deliverables are produced from one
simulation and one set of named parameters, reconciled in §9, and pass every structural check.
