# BDBV 2026 DRC outbreak — full forecast, run 2026-12-02

**`forecast_date` 2026-12-02 (Wednesday, ISO week 49) · `anchor_date` 2026-11-29 (Sunday, end of epi week 48) ·
`current_week_ending` 2026-11-29 · horizons +1…+4 = 2026-12-06, 12-13, 12-20, 12-27 (`days_from_anchor` 7, 14, 21, 28) ·
`country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central African
Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Nineteenth weekly run of this series (previous runs are indexed in `forecasts/all/METHODS.md`). All five CSVs are produced
by **`reasoning/code/forecast_2026-12-02.py`** (numpy only, fixed seed 20261202, 40,000 Monte-Carlo paths);
`python3 reasoning/code/forecast_2026-12-02.py --check` rebuilds them byte for byte and runs the structural self-checks.
Every number in the CSVs is traceable to a `DATA` row or a named parameter in the `P = dict(...)` block of that script; this
document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-12-02_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-12-02_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-12-02_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-12-02_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-12-02_full.csv` | 18 |

---

## 0. Headline

**Eleventh week of the plateau; the highest week since October; Nord-Kivu now out-reports Ituri.** Weekly-new confirmed
cases: 475 (wk38) → 383 → 487 → 463 → 486 → 508 → 472 → 458 → 442 → 454 → **480** (wk48, +5.7 %); confirmed deaths 222 →
192 → 224 → 233 → 221 → 285 → 239 → 228 → 239 → 239 → **250**. The anchor Sunday is an observed SitRep: **12,366 confirmed
cases / 6,082 confirmed deaths at 29 Nov** (INSP N-0199, uploaded 30 Nov 18:53 UTC together with N-0198). Every SitRep of
the week was published (N-0193…N-0199; N-0172 of 2 Nov is still the only gap in the series), the seven stated 24-hour case
counts (69, 66, 68, 87, 78, 64, 48) sum exactly to the Sunday-to-Sunday difference, the stated deaths (35, 37, 39, 35, 47,
31, 26 = 250) equal the cumulative step, and every daily step reconciles nationally, per province and per health zone. **No
day of the +1 week is observed**: N-0200 (Mon 30 Nov) was not uploaded at the cutoff. The +314 Ituri death harmonisation
was not re-applied in thirty reports; the 493 "à ventiler" deaths are unchanged.

**The map tilted further to Nord-Kivu.** Nord-Kivu 227 → **255** (53 % of the week; Beni 105 → **113** at a 64 % CFR,
Mabalako 7 → **27**, Oicha 29 → 26, Mutwanga 28 → 22, Katwa 16, Musienene 7 → 14, Kalunguta 7 → 10), Ituri 199 → **185**
(Bunia 59 → 53, Mandima 50 → 43, Rwampara 17 → 24, Lita 8 → 17, Nizi 18 → 11, Mambasa 17 → 10, Mangala 18 → 3), Haut-Uélé
27 → 30 (Pawa 10, Watsa 3 → **8**, Wamba 7), Tshopo 1 → **10** (Makiso-Kisangani 8). No new zone (69/178; Kibirizi stayed at
its single case). Contact follow-up ended the week at **77.8 %** (Nord-Kivu 71.5 %). Outside the SitReps: FARDC–CRP
fighting at Iga-Barrière / Lopa / Lindji (Djugu) ran to 26 Nov with OCHA counting ~50,000 displaced since 19 Nov and ~4,000
from Nizi into Bunia; the WHO team is still out of Mongbwalu and MSF handed the Mongbwalu CTE to the Ministry on 30 Nov;
PoC Iga-Barrière and Avakubi were down all week and the Nizi and Lita labs for three days; the Butembo / Katwa staff went
back to work "en attendant" (25 Nov) while the Isiro stoppage has no published outcome; the Nord-Kivu governor banned wakes
and funerals on 26 Nov; a Beni health centre was vandalised with an arson attempt on 29 Nov; the Nord-Kivu provincial
ledger runs +97 cases / +182 deaths above the national table; the Tumaini trial gave its first ChAdOx1-BDBV doses in Bunia
on 30 Nov. WHO (27 Nov) kept the PHEIC, counted ≥ 94 attacks on health care and is "deeply concerned by continued
transmission"; the published model (build 1 Dec, data to 24 Nov) keeps Rt at 0.90–1.05 (30 % CrI) with Katwa (56 %) and
Oicha (44 %) the zones most likely growing, and forecasts 493 (357–673) for the week to 1 Dec. No neighbour reported a
confirmed or suspected case; a Kinshasa → Bujumbura traveller flagged at Nairobi on 29 Nov tested negative.

**The previous run (2026-11-25) under-called the week by 7 %**: +1 median 447 new cases against **480** realised (ratio
1.074; 50 % band 398–501, inside), deaths 230 against 250 (1.087; 50 % 203–263, inside); cumulative 12,333 vs 12,366 and
6,062 vs 6,082; both turning-point calls realised (`continued_trend`, given 0.62 for cases and 0.55 for deaths; r = +0.064
and +0.045, inside the ±0.15 band); the revision did not land (given 0.04); no neighbour reported a confirmed case
(ANY_NEIGHBOUR imported 0.15 at +1). §3 scores it and §4.1 states what changes: the trend window grows with the plateau
(`TREND_WEEKS` 10 → 11), the long-run attractor **stays at 0** (two rises inside one noise sd do not earn a lean, by the
same rule that needed three declines), no observed day enters +1 (a full-week band), `P_SHOCK` stays 0.20, the
death-revision mixture is cut again (0.04 → **0.03** at +1; 0.12 → 0.10 at +4), Spillover lowers Uganda's proximity
multiplier 1.4 → 1.3 on a border-belt share that fell 6.4 % → 5.4 %, raises South Sudan's 1.1 → 1.2 for Watsa and Ariwara,
and fades the escapee exposures; Underreporting reads the model's `p_drc_national` (0.55) and nudges the chain-visibility,
alert-cascade and community-death signals down one notch each; Late reporting is unchanged.

**Central path**: +1 median **470** new cases (90 % 335–653; the whole week simulated), then 471, 473, 472; deaths **247** at
+1 (organic median 244, the mixture adding the 3 % revision mass; 90 % 171–379), four-week cumulative median **14,271**
cases (13,551–15,544) and **7,103** deaths (6,735–7,745). Turning points (plateau regime, ±15 % band): continued plateau
0.56 at +1 falling to 0.16 at +4, `peak_decline` 0.23 → 0.38, `reacceleration` 0.21 → 0.38; for deaths 0.50 / 0.25 / 0.25 at
+1. Spillover: `ANY_NEIGHBOUR` imported case 0.15 → 0.47 across +1…+4, Uganda 0.10 → 0.34, South Sudan 0.06 and CAR 0.05 at
+4, every other neighbour ≤ 0.04. Case reporting is nowcast at **0.45** (90 % 0.30–0.62), death reporting at **0.73**
(0.57–0.85); 78 % of week 48's eventually-reported cases (52 % of deaths) were still unreported at the anchor, almost all
arriving within two weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (retrieved 2026-12-02 00:05–01:20 UTC, i.e. at or before the information cutoff).

### 1.1 Primary: INSP daily situation reports (national MoH / Institut National de Santé Publique)

| SitRep | reporting date | uploaded (UTC, WordPress media API `date_gmt`) | URL |
|---|---|---|---|
| N-0192 (previous anchor) | 2026-11-22 | 2026-11-24 23:06 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N192_22-11-2026_corrige_VF.pdf |
| N-0193 | 2026-11-23 | 2026-11-24 23:11 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N193_23-11-2026_corrige_VF.pdf |
| N-0194 | 2026-11-24 | 2026-11-26 00:25 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N194_24-11-2026_corrige_VF.pdf |
| N-0195 | 2026-11-25 | 2026-11-27 06:04 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N195_25-11-2026_corrige_VF.pdf |
| N-0196 | 2026-11-26 | 2026-11-27 19:25 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N196_26-11-2026_corrige_VF.pdf |
| N-0197 | 2026-11-27 | 2026-11-29 11:32 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N197_27-11-2026_corrigee_VF.pdf |
| N-0198 | 2026-11-28 | 2026-11-30 18:45 (`_VF-2.pdf`; the `_VF.pdf` and `_VF-1.pdf` names 404) | https://insp.cd/wp-content/uploads/2026/11/SitRep_N198_28-11-2026_corrige_VF-2.pdf |
| **N-0199** | **2026-11-29** | **2026-11-30 18:53** (newest asset on insp.cd at the cutoff; md5 c05874d1190902fbc4ee6bb4e5cc45a4) | https://insp.cd/wp-content/uploads/2026/11/SitRep_N199_29-11-2026_corrige_VF.pdf |
| N-0200 | 2026-11-30 | **not uploaded** at the cutoff (guessed file names under /2026/11/ and /2026/12/ 404; the post page returns the site's bot challenge; the posts API lists no N-0200) | — |
| N-0201 | 2026-12-01 | **not uploaded** (404) | — |
| INSP weekly table SE46 (CNC meeting 25 Nov; week 15–21 Nov) | 2026-11-21 | 2026-11-30 09:12 | https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE46_2026.pdf |
| INSP weekly tables SE47 / SE48 | — | **not published** (404) | — |

The media API (`https://insp.cd/wp-json/wp/v2/media?per_page=40&orderby=date&order=desc&media_type=application`, queried
2 Dec 00:09 UTC) and the posts API list N-0199 as the newest item; posts exist for every SitRep (e.g.
https://insp.cd/sitrep-n199-mve-bdbv-29-11-2026/, post date 2026-11-30T18:56). Publication lag this week was 1.0–1.9 days
after the reporting date. Each PDF was downloaded and text-extracted (`pdftotext -layout`); the headline box, Tableau 1
(province), Tableau 2 (province × health zone), Tableau 3 (alerts), the laboratory, contact, EDS, case-management, PoE and
vaccination sections were read, and every daily delta reconciles with the SitRep's own stated 24-hour count nationally,
per province and per zone (§2.1). Headline box = Tableau 1 total = Tableau 2 total on every day.

Earlier days in the `DATA` block (30 Aug – 22 Nov, N-0108…N-0192) are carried from the previous runs' primary-sourced
tables. 21–29 Nov are reproduced identically, day by day, by the epiforecasts `observations.toml` (as of 29 Nov; its
`confirmed_case_history` / `confirmed_death_history` streams are sourced from the INRB-UMIE `BDBV2026-Data` transcription
of the INSP SitReps); 24 Nov by ECDC's 26 Nov update (12,021 / 5,904) and by WHO's 27 Nov statement ("over 12,000 cases and
5,900 deaths … as of 24 November"); 27 Nov by Reuters, AP, Al Jazeera and UN News (12,254 / 6,025); 29 Nov by US CDC's 1
Dec summary (12,366 / 6,082). A second, independent download of N-0192…N-0199 from the ebola-tracker.org mirror gave the
same national, provincial and zone figures.

### 1.2 Cross-validation, modelling inputs and context

| source | published | data cut | URL |
|---|---|---|---|
| **ECDC epidemiological update** of 26 Nov (DRC **12,021 / 5,904 at 24 Nov**; "517 new confirmed cases and 274 deaths" since the 19 Nov update (data to 16 Nov) in Ituri, Nord-Kivu, Haut-Uélé and Tshopo; Ituri 8,140 / 3,843 (28/36 zones), Nord-Kivu 3,181 / 1,779 (18/34), Haut-Uélé 561 / 240, Tshopo 111 / 35, Sud-Kivu 3 / 1, Bas-Uélé 13 / 4, Sud-Ubangi 2 / 1, Nord-Ubangi 10 / 1; 69 of 178 zones; 1,092 in isolation, 3,332 recovered, 85.1 % of contacts followed; "it is likely that the outbreak in DRC is larger than currently reported"; "data … under continuous review and harmonisation"; outside DRC Uganda 20, Kenya 9, Nigeria 1) | 2026-11-26 | 11-24 | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-26 |
| **US CDC situation summary** (DRC **12,366 / 6,082 at 29 Nov**; Uganda 20 / 2 + 1 probable, "no reported active cases"; Kenya 9 / 2, "no community spread"; Nigeria 1 / 0; France 1 / 0; "no cases … confirmed in the United States"; "frequent population movement and cross-border travel increase the risk of spread to Uganda, South Sudan, Rwanda") | 2026-12-01 | 11-29 | https://www.cdc.gov/ebola/situation-summary/index.html |
| **WHO: "WHO issues updated Ebola response recommendations, calling for improved security and accelerated research"** (the DG agreed with the third IHR EC of 17 Nov that the event remains a PHEIC; updated temporary recommendations issued 25 Nov; "over 12,000 cases and 5,900 deaths … as of 24 November 2026"; the Committee "remains deeply concerned by continued transmission and the high number of Ebola-related deaths"; **≥ 94 verified attacks on health care in the DRC since the PHEIC**; recommendations: safe access for responders, faster vaccine / therapeutic trials, prevention of nosocomial transmission "including infections linked to unsafe injection practices", shorter onset-to-care delays, intensified action "where new cases are occurring or community transmission is increasing"; for other countries targeted traveller assessment without unnecessary travel disruption) · **WHO Rapid Risk Assessment v5** (25 Nov, data to 8 Nov: "very high" DRC, "high" Kenya / Nigeria) · **WHO via UN News (30 Nov)**: 12,254 / 6,025; Ituri 8,219 / 3,879; **"Nord-Kivu : 3 314 cas et 1 860 morts … les cas et les décès progressent rapidement depuis plusieurs semaines"**; attacks "se sont multipliées depuis fin octobre"; 80 EIR health workers for Aru / Mahagi · UN News 26 Nov (12,021 / 5,904; Ituri's share "a diminué … mais le virus se propage vers d'autres parties du pays"; 10 Ebola workers evacuated from Akwe on 24 Nov) · UN News 1 Dec (OCHA: "nearly 50,000 people … forced from their homes by fighting in Djugu Territory since 19 November"; "Without security and access, we risk losing ground"; Tumaini trial: "200 volunteers, drawn from among the contacts of positive cases") · **WHO AFRO (1 Dec)**: Haut-Uélé 6,376 alerts (1,677 validated at 29 Nov), 6,238 contacts listed, 2,397 under follow-up, 8 zones affected "in addition to five zones currently preparing for potential cases" | 2026-11-27 · 11-25 · 11-30 · 11-26 · 12-01 · 12-01 | 11-24 · 11-08 · 11-27 · 11-24 · — · 11-29 | https://www.who.int/news/item/27-11-2026-who-issues-updated-ebola-response-recommendations--calling-for-improved-security-and-accelerated-research · https://www.who.int/publications/m/item/who-rapid-risk-assessment-ebola-disease-caused-by-bundibugyo-virus--democratic-republic-of-the-congo-v5 · https://news.un.org/fr/story/2026/11/1159918 · https://news.un.org/fr/story/2026/11/1159911 · https://news.un.org/en/story/2026/12/1168914 · https://www.afro.who.int/countries/democratic-republic-of-congo/news/haut-uele-province-strengthens-alert-management-response-bundibugyo-virus-disease |
| **epiforecasts *BVDOutbreakSize* real-time joint model, results build of 1 Dec** (summary "last updated 1 December 2026, data as of 24 November 2026", 12,021 confirmed; **latest Rt 30 % 0.90–1.05, 60 % 0.83–1.15, 90 % 0.68–1.37; growth −0.007 to +0.003/day (30 %; 90 % −0.026 to +0.025)**; doubling time intervals span zero; cumulative infections 30 % 22,903–27,065, 60 % 20,728–30,027, 90 % 17,597–35,354; **`p_drc_national` 30 % 0.503–0.606, 60 % 0.453–0.674, 90 % 0.372–0.806**; median modelled onset ascertainment 30 % 0.363–0.430, 90 % 0.272–0.548; death ascertainment 30 % 0.878–0.916, 90 % 0.795–0.953; 7-day reporting share 30 % 0.543–0.560, 90 % 0.518–0.584; structural CFR 30 % 0.49–0.54 (90 % 0.41–0.63), delay-corrected confirmed CFR 44.5–51.0 % (90 %); **one-week forecast for the week to 1 Dec: 493 cases (90 % 357–673; 30 % 457–530) and 238 deaths (181–299; 30 % 224–250)**, cumulative 12,378–12,694 / 6,085–6,203 (90 %); Rt on 1 Dec 0.98 (0.66–1.45); provincial R at the cut-off (90 %): Ituri 0.59–1.32, Nord-Kivu 0.67–1.52, Haut-Uélé 0.59–1.69, Tshopo 0.50–1.32, Nord-Ubangi 0.58–1.75; **zone P(R > 1): Katwa 56 %, Oicha 44 %, Rwampara 40 %, Bunia 38 %, Beni 36 %, Nizi 32 %, Mutwanga 31 %, Mandima 29 %, Mambasa 22 %, Mangala 20 %**; zone forecasts for the week to 1 Dec: Beni ~83 (39–158), Bunia ~66 (26–131), Mandima ~42 (14–94); joint fit "passes the convergence checks with warnings" (worst R-hat 1.05, lowest bulk ESS 76); **evaluation: the frozen 17 Nov fit's forecast for the week to 24 Nov (30 % 517–608, 90 % 390–794) saw 408** — inside 90 %, below the 30 % band, relative skill 1.93 vs baseline (worse), bias +0.06 over five frozen cut-offs; deaths 226 vs 229–255 (30 %), skill 0.65 (better), bias −0.04) | 2026-12-01 | 2026-11-24 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary.html (also `estimates/national.html`, `forecasts/national.html`, `evaluation/forecast/national.html`); https://raw.githubusercontent.com/epiforecasts/BVDOutbreakSize/main/data/observations.toml (`as_of_date = "2026-11-29"`) |
| **INRB-UMIE BDBV2026-Data** (via the epiforecasts observation file, whose national streams are sourced from the repository's `data/insp_sitrep/processed`): 11,821 / 5,810 (21 Nov) … 12,366 / 6,082 (29 Nov), identical to the SitReps day by day; the repository's own API listing could not be parsed at retrieval (rate-limited response), so the repository build date is not recorded this week | 2026-11-29 (observation file) | 2026-11-29 | https://github.com/INRB-UMIE/BDBV2026-Data |
| **INSP weekly table SE46** (CNC of 25 Nov, uploaded 30 Nov): week 15–21 Nov = **445 cases / 244 deaths** (ratio 54.8 %): Nord-Kivu 227 / 139, Ituri 194 / 89, Haut-Uélé 22 / 12, Tshopo 2 / 4; contacts seen 80.4 %; 68 zones at 21 Nov; its headline box labelled "au 21/11" actually carries N-0193's 11,955 / 5,867; **EpiEstim Rt table (data to 21 Nov; cases last 7 d [delay-corrected]; Rt median / previous week): Beni 15 [72] 0.92 / 0.79 (r −0.026/day, "stable / déclin"), Katwa 15 [29] 1.06 / 1.32 (3/3 weeks > 1, r +0.036, doubling 19 d), Mandima 9 [39] 0.92 / 0.62, Nizi 9 [25] 1.24 / 0.98, Rwampara 9 [19] 0.74 / 0.74, Mangala 8 [35] 1.84 / 1.18, Bunia 6 [30] 1.07 / 0.71, Mambasa 5 [19] 1.02 / 0.82**; new health area Doko (Watsa, first case 16 Nov); 22 zones silent ≥ 21 d (Goma 194 d, Ariwara 97 d — since broken, Dungu 65, Kayna 51, Alimbongo 23, Tchomia 24); the 493 "décès non ventilés par province" excluded from the provincial table | 2026-11-30 | 2026-11-21 | https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE46_2026.pdf |
| **Nord-Kivu provincial ledger** (ACP, STAR-RDC project launch, Beni): "3 368 cas confirmés, 2 012 décès, 494 guéris, 62 sortis sans avis médical, 800 cas actifs, 18/34 ZS" at 26 Nov — **+97 cases / +182 deaths above INSP's 3,271 / 1,830** on the same date · **Nord-Kivu governor's communiqué** (26 Nov): suspension of "deuils, veillées mortuaires et cultes" in all affected zones, burials by EDS teams with ≤ 20 relatives; the Beni-zone figures read out (1,057 confirmed + probable, 332 alive, 725 deaths, 453 = 62.6 % outside treatment centres) against INSP's Beni 1,036 / 672 at 25 Nov · Tshopo DPS (19 Nov data, reported 26 Nov): ≥ 109 cases, > 35 deaths, Bafwasende 20 / 10 (INSP 19 / 3) · Mandima civil-society ledger (627 / 445 at 15 Nov) not updated | 2026-11-27 · 11-26 / 11-28 · 11-26 | 11-26 · 11-25 · 11-19 | https://acp.cd/province/nord-kivu-lancement-du-projet-de-reponse-a-lepidemie-debola-a-beni/ · https://www.reporter.cd/ebola-au-nord-kivu-le-gouverneur-suspend-les-deuils-et-autorise-seulement-20-personnes-a-participer-aux-enterrements/ · https://actualite.cd/2026/11/28/ebola-suspension-des-cultes-la-memoire-des-defunts-et-des-veillees-mortuaires-au-nord · https://www.radiookapi.net/2026/11/28/actualite/sante/ebola-bafwasende-les-autorites-preparent-la-reprise-des-activites-de |
| **Security (Djugu / Bunia / Mongbwalu)**: CRP entered Iga-Barrière, Lindji and Lopa on 23 Nov, announced a pause on 24 Nov that did not hold, FARDC retook Iga-Barrière and Lopa on 26 Nov (≥ 10 dead; RN27 traffic "très limité"); new IDP influx into northern Bunia (Radio Okapi 26 Nov); N-0198: "afflux d'environ 4 000 déplacés de guerre en provenance de la ZS de Nizi"; 10 Ebola workers evacuated from Akwe HGR on 24 Nov after > 3 days; WHO team relocated from Mongbwalu to Bunia (no return reported); **MSF handed the 20-bed Mongbwalu CTE to the Ministry effective 30 Nov** ("ne signifie pas que l'épidémie est terminée ou maîtrisée"; "l'ampleur réelle de l'épidémie est probablement sous-estimée"; transmission "y compris dans de nouvelles zones où la surveillance, les tests et l'accès aux soins sont limités"); MONUSCO patrols in Bunia (AP 30 Nov) · **Beni**: Ngongolio health centre (Mulekera) vandalised on 29 Nov by youths demanding a body, 26 windows and Ebola kits destroyed, attempted arson (N-0199: "tentative d'incendie … maîtrisés par l'équipe de sécurité et la CREC"; AP: "They pelted the windows with stones") · **Lubero**: Kitobindo burial dispute with shots fired (25 Nov); FRN–Wazalendo fighting in the Graben 23–26 Nov, "des milliers de civils" displaced to Kikuvo / Kirumba / Kayna / Kaseghe and toward Beni, "des analystes craignent une propagation … en raison de la promiscuité" · **Mambasa**: ADF attack at Bandimukumu (22 Nov, 5 killed) · **Bafwasende** (Tshopo): response suspended since late October, provincial ministers on site, "la date de reprise … n'a pas encore été annoncée" (28 Nov) · **Bas-Uélé**: PoC PK12 Isiro destroyed by striking motorcycle-taxi drivers (N-0196) | 2026-11-26 · 11-29 · 11-26 · 11-25 / 11-28 / 11-30 · 11-30 · 11-26 · 11-28 · 11-28 | — | https://www.reporter.cd/ituri-les-fardc-reprennent-iga-barriere-et-lopa-apres-des-combats-contre-la-crp/ · https://congoquotidien.com/2026/11/29/ituri-affrontements-nord-bunia-dix-morts · https://fr.allafrica.com/stories/202611260691.html · https://news.un.org/en/story/2026/11/1168883 · https://actualite.cd/2026/11/25/ebola-en-ituri-msf-amorce-le-transfert-de-la-gestion-du-centre-de-traitement-de · https://actualite.cd/2026/11/28/ebola-en-ituri-apres-le-transfert-du-cte-de-mongbwalu-msf-releve-des-insuffisances-dans · https://www.congoquotidien.com/2026/11/30/ebola-mongbwalu-cte-reste-ouvert/ · https://actualite.cd/2026/11/30/beni-le-centre-de-sante-de-ngongolio-vandalise-sur-fond-de-rumeurs-liees-ebola · https://www.pbs.org/newshour/world/ebola-death-toll-in-congo-exceeds-6000-as-attacks-disrupt-health-response · https://www.radiomoto.net/2026/11/26/nord-kivu-ebola-vive-tension-lors-de-lenterrement-dun-infirmier-a-kitobindo/ · https://www.radiomoto.net/2026/11/28/nord-kivu-situation-humanitaire-alarmante-dans-le-sud-de-lubero-apres-les-combats-entre-frn-et-wazalendo-dans-le-graben/ · https://www.congoquotidien.com/2026/11/28/mambasa-attaque-adf-cinq-civils-tues/ |
| **Strikes / workforce**: Butembo and Katwa zones (press point 25 Nov): "confirment la grève des prestataires de soins et des hygiénistes", but "les agents ont toutefois repris le service en attendant la prise en compte de leurs revendications"; MCZ Katwa: "la maladie est en train d'être éradiquée" with new cases "venant de Beni, de l'Ituri et d'Isiro"; Butembo: "résistance forte dans l'aire de santé de Malende" · Isiro CTE "grève sèche" from 21 Nov: no published outcome (the CTE kept admitting and discharging per N-0195…N-0199) · N-0194: "mouvements de grève à Tchomia"; Sud-Ubangi relays unpaid, providers on strike · N-0199: "retards dans le paiement des primes des prestataires de terrain … dans plusieurs provinces" · Butembo civil society (30 Nov) on the local "flambée": "il n'y a aucune mesure contraignante" | 2026-11-25 · 11-30 | — | https://www.radiomoto.net/2026/11/25/les-zones-de-sante-de-butembo-et-katwa-rassurent-sur-la-bonne-evolution-de-la-riposte-contre-ebola/ · https://www.radiomoto.net/2026/11/30/butembo-face-a-la-flambee-debola-edgar-mateso-pointe-un-manque-de-responsabilite/ |
| **Zone news**: **Kasindi** (Mutwanga): mayor closed two private centres on 27 Nov after they admitted five Ebola patients; Kasindi commune **95–96 confirmed / 52 deaths since 14 Sep**; 17 of 22 Mutwanga health areas affected, 175 confirmed / ~70 deaths by the zone's count (1 Dec); **Bulongo CTE** (Uganda-built, 21 Nov) discharged its first three cured on 27 Nov · **Kibirizi / Kanyabayonga**: still the single 22 Nov case; CEPROMI access restricted; no contact count published · **Mandima**: "2 cas non alimentés signalés à Mandima (Makeke)"; Some PK26 nurse reports 5 confirmed; chief convened 50 leaders (26 Nov) · **Wapinda** (Nord-Ubangi): local document (data to 19 Nov) "> 400 cas suspects, 7 cas confirmés, 2 décès", no CTE, > 45 days without support, an INRB lab requested; N-0199: 32 suspects hospitalised (18 Yakoma, 14 Wapinda), suspect-bed occupancy 107.7 % · **Watsa**: community resistance to rings (N-0195), 2–3 community deaths investigated (N-0198/199), suspect intercepted at PoC Aungba → Durba CTE · MSF Beni (26 Nov): "au moins 25 % des malades d'Ebola sont des enfants de moins de 5 ans" · Beni workshop (28 Nov) recommends closing private facilities "qui séquestrent les patients suspects" | 2026-11-28 · 12-01 · 11-27 · 11-28 · 11-27 · 11-29 · 11-28 | — | https://afreeque.com/en/news/ebola-kasindi-closes-two-health-centres-after-five-patients-admitted · https://www.radiomoto.net/2026/12/01/beni-17-aires-de-sante-sur-les-22-que-compte-la-zone-de-sante-de-mutwanga-touchees-par-ebola/ · https://www.radiomoto.net/2026/11/27/beni-3-personnes-gueries-debola-a-bulongo/ · https://www.congoquotidien.com/2026/11/28/ebola-kanyabayonga-acces-cepromi-limite/ · https://www.congoquotidien.com/2026/11/29/ebola-wapinda-riposte-manque-moyens/ · https://www.radiomoto.net/2026/11/28/epidemie-debola-25-des-malades-debola-sont-des-enfants-de-moins-de-5-ans-msf-alerte/ |
| **Underreporting signals**: Reuters (29 Nov, restating its 23 Nov satellite grave analysis): "the true death toll could be substantially higher" (Bunia 1,077 excess deaths vs 707 official by early November); Prof. Muyembe to Reuters: the early gap was "logical" given late detection; AP (30 Nov): new cases "are emerging among people who were not monitored as contacts"; Reuters / Africa CDC: only ~15 % of new cases from known contact lists; Al Jazeera (29 Nov): "continues to outpace containment efforts"; MSF (28 Nov): response "concentrated in some areas at the expense of other hotspots", Haut-Uélé "dramatically overlooked"; no new grave-count analysis this week | 2026-11-29 · 11-30 · 11-26 · 11-29 · 11-28 | — | https://cyprus-mail.com/2026/11/29/ebola-deaths-in-congo-exceed-6000-government-data-show · https://www.aljazeera.com/news/2026/11/29/ebola-deaths-surpass-6000-in-dr-congos-worst-outbreak · https://www.timeslive.co.za/news/africa/2026-11-26-congos-ebola-cases-exceed-12000-as-responders-struggle-to-contain-outbreak/ |
| **Vaccines / therapeutics**: first ChAdOx1-BDBV doses of the Tumaini phase 2/3 trial in Bunia on 30 Nov (200 contacts first; SII ~620,000 doses stockpiled; Gavi APC up to 1.5 m doses); MSF Access (30 Nov) on access terms; Ervebo cumulative Nord-Kivu 6,800 (29 Nov), Haut-Uélé 5,474, Tshopo 15,964 (INSP); Uganda's UVRI started a phase I mRNA-BDBV trial at Entebbe (27 Nov); therapeutic-trial results (MBP134 / remdesivir / obeldesivir) expected "within three weeks" (Africa CDC via CIDRAP) | 2026-12-01 · 11-30 · 11-28 · 12-01 | — | https://abcnews.com/International/wireStory/testing-ebola-vaccine-begins-congo-6000-people-died-138562980 · https://www.reporter.cd/vaccination-a-bunia-le-ministere-de-la-sante-lance-un-essai-defficacite-plutot-quun-essai-clinique/ · https://msfaccess.org/msfs-response-introduction-chadox1-bdbv-vaccine-tumaini-trial · https://www.aljazeera.com/news/2026/11/28/uganda-starts-mrna-ebola-vaccine-trial-in-first-for-africa · https://www.cidrap.umn.edu/ebola/ebola-deaths-top-6000-dr-congo-vaccine-enters-new-phase-testing |
| **Uganda**: no confirmed, probable or suspected case 25 Nov – 2 Dec in CDC, ECDC, UKHSA, the Ugandan MoH or press; Qatar lifted its Uganda restrictions (23 Nov; Africa CDC welcomed it 26 Nov); **Canada extended its DRC / Uganda / South Sudan immigration measures to 25 Feb 2027** (27 Nov); Kisoro / Bunagana: crossing closed since May, gardens and markets banned (Daily Monitor 27 Nov); Kanungu / Kisoro tightened controls; Bulongo CTE operational; N-0199 Nord-Kivu PoE: 94,791 travellers, 0 alerts; **no follow-up on the Kasindi escapees of 30 Oct or the Budaka absconder** | 2026-11-24 · 11-26 · 11-27 · 11-27 | — | https://observer.ug/news/qatar-eases-ebola-related-travel-restrictions-on-uganda/ · https://africacdc.org/news-item/africa-cdc-welcomes-qatars-decision-to-lift-ebola-related-travel-and-visa-restrictions-on-uganda/ · https://www.cicnews.com/2026/11/canada-extends-ebola-related-immigration-and-travel-bans-until-february-2027-1182950.html · https://monitor.co.ug/uganda/news/national/kisoro-border-communities-seek-food-aid-as-dr-congo-crossing-restrictions-bite-5686798 |
| **South Sudan**: no confirmed or suspected case; **the Morobo County Ebola screening centre was attacked and vandalised on the night of 22/23 Nov by "suspected NAS rebels", three civilians abducted** (Eye Radio 25 Nov); the Yei alert of early November still has no published result; N-0198/199 Haut-Uélé PoE: a suspect at Lanza PoC transferred toward Durba, a child's body from Ariwara swabbed, **two corpses intercepted "non swabés ni sécurisés"** (29 Nov); WHO AFRO 1 Dec Haut-Uélé feature | 2026-11-25 · 11-30 · 12-01 | — | https://eyeradio.org/three-civilians-abducted-in-attack-on-ebola-screening-centre-in-morobo/ |
| **Kenya**: a 29-year-old traveller Kinshasa → Bujumbura flagged at JKIA on 29 Nov with chills, isolated at Nairobi Police Hospital, **tested negative** (National Virology Reference Laboratory; MoH DG Amoth 30 Nov: "has tested negative for the virus"; "remains free of active Ebola transmission"); countdown Day 19 on 30 Nov, target 23 Dec · **Nigeria**: 1 / 0, 62 contacts exited follow-up; end-of-outbreak possible "as early as 7 December" · **CAR**: ministry (23 Nov) deplores travellers "au niveau du port Sao … qui refusent de se soumettre aux procédures de contrôle", calls for vigilance at informal PoE during the "transhumance et … pêche" season; no alert · **Rwanda**: 3,266 suspects tested May–Aug, all negative; > 500,000 travellers screened; 94 % readiness; 30-day DRC-travel entry bar kept · **Burundi**: the Bujumbura death of 5 Nov still has no result; FRN rebels took Luvungi / Lubarika (30 Nov) sending "waves of people" across Gatumba with screening moved to a military base (Sud-Kivu has 3 cumulative cases, 0 new) · **Tanzania**: clinical-management training in Moshi 30 Nov – 4 Dec; a "first case in Mwanza" headline on an unreachable page contradicted by MoH, WHO, CDC and ECDC — treated as false · **Republic of the Congo, Zambia, Angola**: nothing dated 25 Nov – 2 Dec · IOM multi-country SitRep 28 (16–22 Nov): 3.66 m screenings in the week, 83.5 m cumulative, 74 confirmed cases ever detected at PoE/PoC | 2026-11-30 · 11-30 · 11-23 · 11-28 · 12-01 · 11-30 · 11-30 | — | https://www.the-star.co.ke/news/2026-11-30-congolese-national-isolated-at-jkia-tests-negative-for-ebola-moh-says · https://citizen.digital/article/passenger-isolated-at-jkia-tests-negative-for-ebola-in-initial-test-cs-duale-says-n394815 · https://oubanguimedias.com/2026/11/23/le-ministere-de-la-sante-appelle-a-une-vigilance-accrue-face-aux-risques-sanitaires-aux-points-dentree/ · https://umunota.com/mu-bantu-3266-bakekwagaho-ebola-u-rwanda-rwapimye-nta-numwe-wayisanzwemo/ · https://nexvanimedia.com/news/thousands-flee-burundi-kabila-rebels-congo · https://dailynews.co.tz/tanzania-bolsters-its-emergency-response-teams-with-special-training-on-clinical-management-of-ebola-virus/ · https://reliefweb.int/report/democratic-republic-congo/multi-country-bundibugyo-ebola-virus-disease-outbreak-situation-report-no-28-16-22-november-2026 |
| Previous run's sources carried forward (WHO DON 630 of 20 Nov; WHO AFRO External SitRep 27, data to 15 Nov — onset-to-report median 5 d, 90th percentile 14 d; Africa CDC six-month report of 20 Nov — 11 % of confirmed cases from contact lists; MoH "confirmed = a third of all cases", AP 13 Oct; INSP SE41 61.2 % of validated alerts tested; MMWR 75(35) alert testing 72 %; Kivu 2018–20 export precedent; Uganda outbreak-end statement 27 Aug; the Kasindi escapees of 30 Oct; Reuters' 23 Nov grave analysis; the Nord-Kivu provincial ledger of 7 Nov; Mandima civil society 15 Nov) | — | — | listed in `reasoning/2026-11-25_all-forecast-full.md` §1 |

Searched and **not found** at the cutoff: INSP SitRep N-0200 / N-0201 and the SE47 / SE48 weekly tables; any INSP, Ministry
or Council-of-Ministers explanation, re-application or withdrawal of the +314 Ituri deaths or of the 493 "à ventiler"; a
Council of Ministers communiqué for 27 Nov (the Primature lists only the 103rd meeting of 20 Nov); any WHO DON after 630
(DON 631–638 probed, 404); WHO AFRO External SitRep 28 or 29; an Africa CDC press briefing dated 26–27 Nov; UKHSA
"Outbreaks under monitoring" week 47 / 48 (its case-locations page was updated 26 Nov with no new country); a CDC CFA
update after 2 Nov; any peer-reviewed or preprint estimate of Rt, CFR, ascertainment or delays for this outbreak 25 Nov –
2 Dec; a Nord-Kivu DPS bulletin itself (only ACP's relay); a settlement of the Butembo / Katwa / Musienene or Isiro
strikes; the fate of the two Kasindi escapees, the Budaka absconder, the Bujumbura body's test result, the Yei alert's
result or Haut-Uélé's four escapees; the WHO team's return to Mongbwalu; a second Kibirizi case or its contact count; the
outcome of the Nord-Ubangi "Radi-one" positive of 28 Nov; any confirmed, probable or published suspected BDBV case in any
of the nine neighbours; any new country with a case. **Coverage note**: the international-agency sweep of this run was cut
short when the research sub-agent assigned to it was stopped by a model safeguard before reporting; the WHO statement, ECDC
update, US CDC summary, epiforecasts pages and the observation file above were then retrieved directly, but WHO AFRO
SitRep 28, the UKHSA weekly page and the INRB-UMIE repository metadata were not re-checked beyond what is stated.

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| date | SitRep | cum cases | cum deaths | 24 h cases (by province) | 24 h deaths (community swab+ / CTE) | samples / positives | contacts seen | Δ check |
|---|---|---|---|---|---|---|---|---|
| Sun 22 Nov | N-0192 | 11,886 | 5,832 | 65 (NK 29, It 28, HU 8) | 22 = 18 + 4 | 310 / 65 (17.1 %) | 75.7 % | previous anchor |
| Mon 23 Nov | N-0193 | 11,955 | 5,867 | 69 (It 34, NK 34, HU 1) | 35 = 22 + 13 | 505 / 69 (13.6 %) | 77.6 % | ✓; NK lab 89 results "non ventilés"; Ariwara +1 |
| Tue 24 Nov | N-0194 | 12,021 | 5,904 | 66 (NK 31, It 26, HU 7, Tsh 2) | 37 = 18 + 19 | 514 / 66 (12.4 %) | 85.1 % | ✓; Nizi lab disrupted; Tchomia EDS strike; Ariwara +2 |
| Wed 25 Nov | N-0195 | 12,089 | 5,943 | 68 (NK 36, It 20, HU 9, Tsh 3) | 39 = 25 + 14 | 369 / 68 (13.5 %) | 82.1 % (NK 67.8) | ✓; Nizi and Lita labs suspended (security); Watsa +4 |
| Thu 26 Nov | N-0196 | 12,176 | 5,978 | **87** (NK 54 [Beni 28, Mutwanga 13], It 27, HU 3, Tsh 3) | 35 = 25 + 10 | 750 / 87 (10.9 %) | 79.2 % | ✓; Ituri 73 death-sample results "à préciser"; highest day since 17 Nov |
| Fri 27 Nov | N-0197 | 12,254 | 6,025 | 78 (NK 43 [Beni 21], It 32, HU 3) | **47** = 32 + 15 | 566 / 78 (12.1 %) | 77.6 % | ✓; Ituri 65 results pending; PoC Avakubi / Iga-Barrière halted; body-bag refusals; Aru +1 |
| Sat 28 Nov | N-0198 | 12,318 | 6,056 | 64 (It 30, NK 26, HU 7, Tsh 1) | 31 = 21 + 10 | 546 / 64 (11.7 %) | 74.4 % | ✓; alert table omits Nord-Kivu; Mutwanga +5 CTE deaths; **Nord-Ubangi: one blood sample positive "sur Radi-one", not entered** |
| **Sun 29 Nov** | **N-0199** | **12,366** | **6,082** | **48 (NK 31, It 16, Tsh 1, HU 0)** | 26 = 14 + 12 | 419 / 48 (11.4 %) | 77.8 % (NK 71.5, It 83.5, HU 84.1) | ✓ — **anchor**; "Aucune nouvelle zone" (69/178); À ventiler 493 unchanged; Ngongolyo (Beni) arson attempt; PoC Avakubi, Iga-Barrière, Butuhe paralysed |
| Mon 30 Nov | N-0200 | not published at the cutoff | | | | | | |

"Δ check" = the change in the cumulative equals the SitRep's stated 24-hour count, nationally and per province and zone
(the collection step's `parse.py` / `deltas.py`; zone deltas sum to 480 for the week: Nord-Kivu 255 / 151, Ituri 185 / 89,
Haut-Uélé 30 / 10, Tshopo 10 / 0). Week 48 = 12,366 − 11,886 = **480** / 6,082 − 5,832 = **250**, the difference of two
*observed* Sundays and exactly the sum of the seven stated daily case counts (69 + 66 + 68 + 87 + 78 + 64 + 48) and death
counts (35 + 37 + 39 + 35 + 47 + 31 + 26). No seam, no silent revision, no harmonisation, no new zone on any day. On the
seven days, 157 of the 250 stated deaths (**63 %**) were swab-positive community deaths (64 % in week 47). Samples 3,669
(369–750/day, mean 524), positivity 10.9–13.6 %, drifting down through the week. The day-of-week profile over weeks 43–48
(printed by the script) is Mon 0.154, Tue 0.152, Wed 0.154, Thu 0.134, Fri 0.134, Sat 0.130, Sun 0.142 for cases; week 48
itself was mid-week-heavy (87 on the Thursday) with the week's lowest day on the Sunday (48; the previous Sundays printed
65, 56, 70, 65). Publication lag was 1.0–1.9 days (N-0198 and N-0199 uploaded eight minutes apart on the evening of 30 Nov).

**The harmonisation.** Ituri cumulative deaths by SitRep: 3,815 (22 Nov) → 3,832 → 3,843 → 3,854 → 3,863 → 3,879 → 3,895
→ 3,904 (29 Nov); increments 17, 11, 11, 9, 16, 16, 9 — each equal to the stated Ituri 24-hour deaths. The "À ventiler" row
prints **493 in every Tableau 2 from N-0192 to N-0199** (CFR cell "NA"; "#DIV/0!" in N-0192), footnoted "*Il s'agit des
décès confirmés survenus dans les différents CTE de la province qui sont en cours de ventilation pour être classifiés par
zone de santé"; zone deaths + 493 = province deaths each day. National CFR 49.1–49.2 %, Ituri 47.2 % all week. Thirty
reports (N-0170…N-0199) are now on the reverted series. The INSP weekly table SE46 (uploaded 30 Nov) excludes the 493
from its provincial table ("décès non ventilés par province").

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
| **2026-11-29 (wk48)** | **480** | **250** | **1.057** | **12,366** | **6,082** |

Weeks 30–37 are the corrected series from the previous runs' corrections registers; weeks 38–47 from the daily tables of the
earlier runs; week 48 is computed from the daily table above. The sd of the weekly log step over weeks 31–48 is **0.112**;
the last four steps are −0.03, −0.04, +0.03, +0.06. The published model's one-week forecast for the week to 27 Nov (frozen
20 Nov fit; median 508, 90 % 366–703, 30 % 468–547) saw a Friday-to-Friday week of 492 (21–27 Nov: 59 + 65 + 69 + 66 + 68 +
87 + 78) — inside its 30 % band, the first time in seven evaluations that its case stream was not biased high.

### 2.3 Provincial structure

| province | cum 29 Nov (cases / deaths) | wk45 | wk46 | wk47 | **wk48** (daily 23–29 Nov) | wk48 deaths | CFR |
|---|---|---|---|---|---|---|---|
| Ituri | 8,265 / 3,904 (28/36 HZ) | 223 | 227 | 199 | **185** (34, 26, 20, 27, 32, 30, 16) | 89 | 47.2 % |
| Nord-Kivu | 3,371 / 1,891 (18/34) | 202 | 169 | 227 | **255** (34, 31, 36, 54, 43, 26, 31) | 151 | 56.1 % |
| Haut-Uélé | 583 / 245 (8/13) | 24 | 35 | 27 | **30** (1, 7, 9, 3, 3, 7, 0) | 10 | 42.0 % |
| Tshopo | 119 / 35 (7/23) | 6 | 10 | 1 | **10** (0, 2, 3, 3, 0, 1, 1) | 0 | 29.4 % |
| Bas-Uélé | 13 / 4 (4/11) | 0 | 0 | 0 | 0 | 0 | 30.8 % |
| Sud-Kivu | 3 / 1 | 0 | 0 | 0 | 0 | 0 | no case since 29 May |
| Sud-Ubangi | 2 / 1 | 0 | 0 | 0 | 0 | 0 | 57 days without a case |
| Nord-Ubangi | 10 / 1 (2/11) | 3 | 1 | 0 | **0** | 0 | one pending positive (28 Nov) |

69 of 178 health zones affected ("Aucune nouvelle zone" on every day of the week; Kibirizi, 22 Nov, is still the newest).
Week-48 zone deltas on the cumulative basis (wk47 in brackets): **Beni 113** (105), **Bunia 53** (59), **Mandima 43** (50),
**Mabalako 27** (7), **Oicha 26** (29), Rwampara 24 (17), **Mutwanga 22** (28), Lita 17 (8), Katwa 16 (16), Musienene 14 (7),
Nizi 11 (18), Kalunguta 10 (7), Mambasa 10 (17), Pawa 10 (12), Mongbwalu 9 (1), Kyondo 8 (5), **Watsa 8** (3), Makiso-Kisangani
8 (0), Butembo 7 (7), Wamba 7 (10), Fataki 7 (2), Lubero 4 (2), Masereka 4 (9), Boma Mangbetu 4, Ariwara 3 (0), Mangala 3
(18), Vuhovi 3 (2), Kabondo 2 (1), Aru 1 (1), Biena 1 (2), Nyankunde 1 (3), Bambu 1, Kambala 1, Rimba 1, Rungu 1; **Komanda
0 (1), Nia-Nia 0 (2), Isiro 0 (2), Kibirizi 0 (1), Mahagi 0, Tchomia 0, Dungu 0, Wapinda 0, Yakoma 0, Goma 0, Kayna 0,
Alimbongo 0, Bafwasende 0**, and every Bas-Uélé, Sud-Kivu and Sud-Ubangi zone 0. Beni + Bunia + Mandima = 44 % of the week
(47 %); the Nord-Kivu–Ituri border belt (Beni, Oicha, Mabalako, Mutwanga, Mandima, Mambasa, Komanda, Lita) = 258 = **54 %**
(54 %). The last two weeks' provincial mix (the descriptive hotspot read used in §6) is **Nord-Kivu 52 %, Ituri 41 %**,
Haut-Uélé 6 %, Tshopo 1 %, Nord-Ubangi 0 — the first run in which Nord-Kivu is the larger province. The Nord-Kivu provincial
coordination's own ledger (ACP, 27 Nov: 3,368 cases / 2,012 deaths at 26 Nov) runs **+97 cases and +182 deaths above INSP's
3,271 / 1,830** on the same date (previous gap ~+70 / +200); the Beni-zone ledger read by the governor (1,057 confirmed and
probable, 725 deaths at 25 Nov) is 21 cases and 53 deaths above INSP's Beni 1,036 / 672 — the national series is the one
forecast.

### 2.4 Operational indicators, week 48 (INSP N-0193…N-0199)

- **Laboratory**: 3,669 samples over the seven days (369–750/day), positivity 10.9–13.6 % nationally; Nord-Kivu 201–336
  samples/day with new-sample positivity 13–22 % and post-mortem positivity **32–34 %** (25 of 78 corpse swabs on 27 Nov);
  Ituri's Nizi and Lita labs **suspended 25 Nov for security** (13/15 → 15/15 on 28 Nov), 73 death-sample results "à
  préciser" (26 Nov), 65 results pending (27 Nov); Haut-Uélé **3 of 13 labs** all week (performance "23 %"); Bas-Uélé 26 of 50
  samples non-conformant (26 Nov); Nord-Ubangi 21 samples pending in the zones (26 Nov), 9 in transit (27 Nov), **one blood
  sample positive on Radi-one (28 Nov) not entered in the cumulative**.
- **Alerts**: 2,380–5,004 notified a day (N-0198's table omits Nord-Kivu), 263–562 validated suspects, 115–278 transferred
  to CT/CTE; Wapinda suspect-bed occupancy 107.7 % (29 Nov) with 32 suspects hospitalised in Nord-Ubangi.
- **Contacts**: 77.6 % (23 Nov) → 85.1 → 82.1 → 79.2 → 77.6 → 74.4 → **77.8 % (29 Nov; 30,216 of 38,832)**; Nord-Kivu
  **67.8–77.0 %** (71.5 % at the anchor), Ituri 73.7–92.1 % on an oscillating denominator (16.4k–28.0k), Haut-Uélé 82.6–91.6 %;
  "toujours inférieur au seuil de 95 %" every day.
- **Community deaths**: swab-positive community deaths 22, 18, 25, 25, 32, 21, 14 (23–29 Nov) = 157 of 250 (63 %); Nord-Kivu
  EDS 122 alerts to treat / 89 done / 79 swabbed on 27 Nov with body-bag refusals at Musienene, Mutwanga and Kalunguta, 1 body
  neither swabbed nor secured on 29 Nov; Ituri 17 of 74 EDS alerts failed (23 %) on 25 Nov, 18 of 81 (22 %) on 27 Nov, 14
  deferred on 26 and 27 Nov; Haut-Uélé two corpses intercepted "non swabés ni sécurisés" (29 Nov), swab refusals and a
  stoned response vehicle; Bas-Uélé 0 EDS on 2–3 death alerts (26–27 Nov, "faible remontée des alertes").
- **Beds / isolation**: "in isolation / CTE" 1,161 (23 Nov) → 1,092 → 1,248 → 1,183 → 1,160 → 1,222 → **1,194 (29 Nov)** on
  the new, unexplained basis of N-0193; recoveries 3,307 → 3,421 (+114 in the week); Ituri bed occupancy 34–36 %; Mandima /
  Biakato / Bambu / Fataki / Lolwa CTs "faible capacité d'accueil"; 53 frontline workers (PPL) infected cumulatively (stated 26,
  27, 29 Nov).
- **Security / access**: FARDC–CRP fighting at Iga-Barrière / Lopa / Lindji (Djugu) 22–26 Nov, FARDC retaking Iga-Barrière and
  Lopa on 26 Nov; OCHA: ~50,000 displaced in Djugu since 19 Nov, ~4,000 from Nizi into Bunia (N-0198); PoC **Iga-Barrière
  (Nizi) and Avakubi (Nia-Nia) non-functional all week**, Butuhe (Nord-Kivu) since 26 Sep; the WHO team relocated from
  Mongbwalu to Bunia with no report of return; MSF handed the Mongbwalu CTE to the Ministry on 30 Nov (centre stays open);
  Bafwasende's response still suspended ("date de reprise … pas encore annoncée", 28 Nov); PoC PK12 Isiro (Bas-Uélé)
  destroyed by striking motorcycle-taxi drivers (26 Nov); Ngongolyo health centre (Beni) vandalised with an arson attempt on
  29 Nov; Kitobindo (Lubero) burial dispute with shots fired (25 Nov); FRN–Wazalendo fighting in southern Lubero 23–26 Nov
  displacing thousands toward Kirumba / Kayna / Beni; ADF attack at Bandimukumu (Mambasa) 22 Nov; WHO: ≥ 94 attacks on health
  care since the PHEIC. No SitRep mentions the Djugu fighting as such; N-0199's challenges box names Avakubi, Iga-Barrière
  and Butuhe.
- **Workforce**: Butembo / Katwa staff "ont repris le service en attendant" (25 Nov, no settlement); the Isiro CTE's "grève
  sèche" (from 21 Nov) has no published outcome while the CTE kept admitting; Tchomia strike (N-0194); Sud-Ubangi relays
  unpaid and providers on strike (N-0194); N-0199: "retards dans le paiement des primes … dans plusieurs provinces"; Bas-Uélé
  pay-outs under armed guard.
- **Vaccination / trials**: Ervebo Nord-Kivu 5,233 (22 Nov) → **6,800** (29 Nov; 5,981 PPL + 819 contacts; 699 doses left),
  Haut-Uélé 5,474 (86 % of target), Tshopo 15,964; **the first ChAdOx1-BDBV doses of the Tumaini phase 2/3 trial were given in
  Bunia on 30 Nov** (200 contacts first; SII ~620,000 doses stockpiled; Gavi up to 1.5 m); therapeutic-trial results (MBP134 /
  remdesivir / obeldesivir) expected "within three weeks". **Nothing here bends a four-week forecast of reported counts**: 200
  trial doses in a 480-a-week epidemic, with unknown efficacy and a ~10-day immunity lag.

### 2.5 Response context, 23 Nov – 2 Dec (what could move *reported* counts in the window)

- **Detection-suppressing** (argue for an artefact share in any dip and for lumpy catch-up later): the Djugu displacement
  (~50,000; Nizi / Iga-Barrière / Mongbwalu tracing and PoC down; Nizi and Lita labs out for three days; the WHO team out of
  Mongbwalu); Haut-Uélé's 3 of 13 labs and 65–73 pending Ituri results; Bafwasende and Lwemba suspended; Ngongolyo's
  vandalism and the Kitobindo shots (teams withdraw after such incidents); the Isiro stoppage of unknown status; Bas-Uélé's
  52 % non-conformant samples and 0 EDS; Nord-Kivu contacts at 68–77 %; the N-0198 alert table missing Nord-Kivu; the
  Mongbwalu CTE handover (30 Nov) — a transition week. These keep `P_SHOCK` at 0.20.
- **Detection-raising**: the Nord-Kivu governor's 26 Nov ban on wakes and funerals with EDS-only burials (more swabbed
  bodies); post-mortem positivity 32–34 % (a sweep prints as a lump, as on 17 and 26 Nov); the one pending Nord-Ubangi
  positive; the Nord-Kivu ledger +97 / +182 and the Beni ledger +21 / +53 — any reconciliation is a step up; WHO's 80 EIR
  health workers for Aru / Mahagi; Ituri's free-care policy in 14 zones from 28 Nov (more care-seeking → more testing).
- **Transmission-raising**: Nord-Kivu 227 → 255 (Beni 113 with 64 % CFR, Mabalako 7 → 27, Musienene 7 → 14, Kalunguta 7 → 10,
  Mutwanga 22 with Kasindi commune at 95 confirmed, Kyondo 8); the displacement of ~50,000 in Djugu and thousands in
  southern Lubero into host families ("promiscuité"); Tshopo 1 → 10 (Kisangani's Makiso 8); Watsa 3 → 8; private facilities
  admitting suspects (Kasindi's two centres closed 27 Nov; Beni workshop on "structures privées qui séquestrent"); MSF:
  "25 % des malades … enfants de moins de 5 ans" (household transmission); > 85 % of new cases outside contact lists (AP, 30
  Nov); WHO (30 Nov): Nord-Kivu "les cas et les décès progressent rapidement depuis plusieurs semaines".
- **Transmission-lowering / neutral**: Ituri 199 → 185 (Mangala 18 → 3, Nizi 18 → 11, Mambasa 17 → 10, Bunia 59 → 53, Mandima
  50 → 43), Haut-Uélé's Pawa / Wamba easing, Nord-Ubangi 0 for the second week, Sud-Ubangi 57 days clean; positivity drifting
  down 13.6 → 11.4 % through the week on 369–750 samples; Butembo / Katwa staff back at work (the MCZ Katwa: "la maladie est
  en train d'être éradiquée" locally); Nord-Kivu's funeral ban; Ervebo rings 6,800 in Nord-Kivu; SE46's EpiEstim table (data
  to 21 Nov): Beni 0.92 (declining), Mandima 0.92, Rwampara 0.74, Bunia 1.07 → 0.71, against Katwa 1.06 → 1.32, Nizi 1.24,
  Mangala 1.84 → 1.18.

---

## 3. Corrections register and evaluation of the previous run (2026-11-25)

**No publication gap, no seam.** Every SitRep N-0193…N-0199 exists. The previous anchor (11,886 / 5,832) is confirmed
unchanged by the N-0193 arithmetic (11,886 + 69 = 11,955) and by ECDC's 26 Nov update (12,021 / 5,904 at 24 Nov =
N-0194). Every published daily delta 193 → 199 reconciles nationally, per province and per zone; there is no step / stated
mismatch anywhere in the week (last week's Lubunga −2 was the previous seam; nothing of the kind this week). The +314
harmonisation was not re-applied (§2.1). The one open data item is the Nord-Ubangi "Radi-one" positive of 28 Nov, which
is not in the cumulative: if confirmed it enters as +1 in the +1 window (inside the NB noise).

**Scoring the 2026-11-25 forecast against week 48 (realised 480 / 250; anchor 12,366 / 6,082):**

| | forecast median | realised | ratio | 50 % band | 80 % band | 90 % band |
|---|---|---|---|---|---|---|
| +1 new cases | 447 | 480 | **1.074** | 398–501 (inside) | 358–559 | 334–598 (inside) |
| +1 new deaths | 230 | 250 | **1.087** | 203–263 (inside) | 181–303 | 169–348 (inside) |
| +1 cumulative cases | 12,333 | 12,366 | — | 12,284–12,387 (inside) | | 12,220–12,484 (inside) |
| +1 cumulative deaths | 6,062 | 6,082 | — | 6,035–6,095 (inside) | | 6,001–6,180 (inside) |
| turning point, cases +1 | continued 0.62 / peak 0.20 / reacc 0.18 | r = log(480 / 450.4) = +0.064 → `continued_trend` (plateau persists; inside ±0.15) | | | | |
| turning point, deaths +1 | continued 0.55 / peak 0.27 / reacc 0.18 | r = log(250 / 239.0) = +0.045 → `continued_trend` | | | | |
| death revision | P(landed by +1) 0.04 | did not land | | | | |
| spillover +1 | ANY imported 0.150, Uganda 0.105 | no neighbour reported a confirmed case by the cutoff (§6) | | | | |

The case call — a flat plateau around ~447 with an observed Monday — was realised inside the 50 % band for the eighth week
running, but **under-called by 7 %**: the week's Thursday–Friday pair (87 / 78, Nord-Kivu 54 / 43 with Beni 28 / 21 and
Mutwanga 13) carried the week to 480, the highest since week 43 (508). The no-change null (454) erred by 26 against the
forecast's 33; the forecast's downward tilt came entirely from the just-under-profile Monday (69), which turned out to be
the week's *median* day, not a low one. The death call was realised at ratio 1.087 (organic median 228; the weekly ratio
stayed at 0.52 and the level rose). The published model's one-week-ahead (508 for the Friday week to 27 Nov) saw 492 —
inside its 30 % band and, for the first time in seven evaluations, not biased high; it beat this run on the week (ratio
0.97 vs 1.07). The 90 % bands have now contained 17/18 at +1 and the 50 % bands 14/18.

**What changes as a result** (§4.1): (i) the plateau regime and the level blend are kept — the eleven-week range is still
383–508 and 480 sits inside it; (ii) the growth-prior window grows with the plateau (`TREND_WEEKS` 10 → 11: 475 … 480 →
+0.004/week, the shrunk prior +0.002); (iii) the long-run attractor **stays at 0**: two consecutive rises (+2.7 %, +5.7 %) do
not meet the rule that moved it to −0.01 after three declines and back after they ended, and the evidence splits (§4.1
step 2); (iv) there is **no observed day inside +1** (N-0200 not published), so the +1 band is a full-week band, wider than
last week's; (v) `P_SHOCK` stays at **0.20** (the Djugu displacement, the Mongbwalu handover and the pending Ituri / Nord-Ubangi
results are of last week's size); (vi) the death-revision mixture is cut again (0.04 → **0.03** at +1; 0.12 → 0.10 at +4)
after a third week on the old series; (vii) Spillover lowers Uganda's proximity multiplier 1.4 → 1.3 on a belt share that
fell 6.4 % → 5.4 % while Beni and Kasindi stay hot, raises South Sudan's 1.1 → 1.2 for Watsa 8 (Doko, the Kibali belt) and
Ariwara's +3, keeps CAR's 1.2 for the pending Nord-Ubangi positive and Wapinda's bed occupancy, fades the Kasindi and
Haut-Uélé escapee exposures; (viii) Underreporting reads the model's updated ascertainment, nudges the chain-visibility and
community-death signals for the 85 % off-list share and the EDS failure rates; (ix) Late reporting keeps the backlog shares
at 0.14 (the Djugu belt's deferred confirmations are a week older, the Haut-Uélé lab gap and the pending Ituri results
replace them).

### Track record at +1, weekly-new cases, now eighteen runs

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
| **wk48** | **480** | **447** | **1.07** |

Geometric-mean realised/forecast **0.978**, log-sd **0.164** (was 0.973 / 0.167; printed by the script from `TRACK_RECORD`).
The 90 % bands have contained 17/18 at +1 and the 50 % bands 14/18. The empirical log-sd implies a 90 % half-width of
1.645 × 0.164 = 0.27 in log space; this run's model-based +1 band is ×0.71–1.39 of the median (log half-width ≈ 0.33; no day
of the week is observed), a touch wider than the empirical error, as a full-week band should be. Directionally, the
no-change null has beaten eight of eighteen calls; the eight flat forecasts of the series (runs 10-07 to 11-25) are its eight
most accurate.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = 0.7 × 480 + 0.3 × 454 = **472.2** (`LEVEL_WEIGHTS = (0.7, 0.3)`); `level_deaths` = 0.7 × 250 +
   0.3 × 239 = 246.7. Judgment call: "now" is a blend rather than the latest week because the series' one-step noise (11 %)
   is larger than its drift; week 48 is complete and reconciles everywhere, but its step (+5.7 %) is half a noise sd and
   its Thursday (87) was a single Nord-Kivu-heavy day. The last three weeks' mean (459) and the eleven-week mean (464) sit
   below the blend, the seven-day run-rate (68.6/day) on it. The same weights apply to deaths.
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × OLS slope of log(weekly cases) over the last TREND_WEEKS = 11
   weeks` = 0.5 × (+0.0036) = **+0.002**. The script prints the slope for every window: 3-week +0.041, 4-week +0.017,
   5-week +0.003, 6-week −0.012, 7-week −0.012, 8-week −0.006, 9-week −0.007, 10-week +0.006, **11-week +0.004**; the
   two-week end-point slope is +0.041. The rule written into the script: the trend window is the current regime, never
   shorter than the regime's lowest point plus its rebound — the regime began when the series left the 570–590 level in
   week 38, so the window is eleven weeks and contains the week-39 trough, which is why the long window reads +0.4 %/week
   while the three-week window reads +4 %/week and the six-week window −1 %/week.
   - `SHRINK_TREND = 0.5`: the no-change null has beaten eight of eighteen directional calls.
   - `G0_SD = 0.13`: the sd of the weekly log step over weeks 31–48 is 0.112; the OLS slope averages eleven weeks.
   - `PHI = 0.70`, **`G_LONGRUN = 0.0`** (unchanged). The rule that moved the attractor to −0.01 after three consecutive
     declines (run 11-18) and back to 0 when the run ended (11-25) is applied symmetrically: two consecutive rises (+2.7 %,
     +5.7 %, both inside one noise sd) do not earn a positive attractor. What would argue for a lean up: Nord-Kivu 169 →
     227 → 255 (Beni 113 at a 64 % CFR, Mabalako 7 → 27, Musienene and Kalunguta doubling; WHO, 30 Nov: Nord-Kivu's cases
     and deaths "progressent rapidement depuis plusieurs semaines"), Nord-Kivu now 52 % of the last two weeks, SE46's
     EpiEstim Katwa 1.32 (3/3 weeks > 1), Nizi 1.24 and Mangala 1.18, the published model's Katwa 56 % / Oicha 44 % /
     Rwampara 40 %, ~50,000 displaced in Djugu and thousands in southern Lubero into host families, Tshopo 1 → 10, Watsa
     3 → 8, > 85 % of new cases off contact lists, Nord-Kivu contacts 68–77 %, the Ngongolio attack, MSF's "probablement
     sous-estimée". What would argue for a lean down: the published model keeps Rt 0.90–1.05 (30 %) and growth −0.007 to
     +0.003/day on data to 24 Nov and forecasts a flat 493 for the week to 1 Dec; Ituri 227 → 199 → 185 with SE46's Beni
     0.92, Mandima 0.92, Rwampara 0.74 and Bunia 0.71 declining and the model's Ituri R centred under 1; positivity
     drifting 13.6 → 11.4 % through the week; Nord-Ubangi and Sud-Ubangi clean; the funeral ban, 6,800 Ervebo doses in
     Nord-Kivu, Butembo / Katwa staff back. The two sides balance; with the attractor at 0 and PHI 0.7, the central path is
     flat and its lean is entirely the shrunk +0.002 prior.
   - `G_INNOV_SD = 0.10`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic median path is g = +0.002, +0.001, +0.001, +0.001 → cumulative factors 1.002, 1.003, 1.004, 1.005 →
   473, 474, 474, 475 expected cases on a full week; the simulated medians (470, 471, 473, 472) sit ~0.5 % below it because
   the negative-binomial and shock mixtures are right-skewed around the mean.
3. **Observation noise and the unobserved +1 week.** Reported weekly counts are negative-binomial around the path mean
   with `NB_SIZE_CASES = 80` (CV ≈ 0.11 at 470/week; daily counts ranged 48–87 this week and 39–109 last week, but the weekly
   aggregate's log steps stay at ±0.03–0.07) and a **reporting-shock mixture**: with probability `P_SHOCK = 0.20`
   (unchanged) a week's reported count is multiplied by `exp(N(0, SHOCK_SD = 0.22))` — the 22 Jul WHO batch, the 22 Aug
   incomplete day, the 26 Sep Mandima dump, the unpublished 3 Oct and 2 Nov days, the 40 / 97 pair of 17–18 Oct, the −1
   seam of 12 Oct, the −10 Beni revision of 21 Oct, the 88 / 96 pair of 24–25 Oct, the +3 silent Yakoma entry of 28 Oct,
   the 30–31 Oct death harmonisation / reversion, the 41 of 7 Nov, the Nord-Kivu 7 of 13 Nov, the Lubunga +2 / −2 of 15–16
   Nov, the 109 / 43 / 39 of 17–20 Nov and this week's 87 / 48 pair are the precedents, and the +1/+2 windows carry the
   named one-off events of §2.5 (the Djugu displacement, the PoCs and labs down, the Mongbwalu handover, Haut-Uélé's 3 of
   13 labs, the pending Ituri results, Bafwasende and Lwemba, the Ngongolio attack on the suppressing side; the funeral
   ban's swabbed bodies, the pending Nord-Ubangi positive, the Nord-Kivu and Beni ledgers, free care in Ituri on the
   other). The shock is symmetric: the suppressing and raising events are of similar size and neither is certain. **No day
   of the +1 week is observed** (`OBSERVED_IN_WINDOW = []`): N-0200 was not uploaded at the cutoff, so every path simulates
   all seven days and the +1 band (×0.71–1.39 of the median) is wider than last week's (×0.75–1.34, with a Monday known).
4. **Deaths.** (a) Organic: reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`,
   negative-binomial with `NB_SIZE_DEATHS = 50`, where `dcr` is logit-normal around `DCR_MEAN = 0.522` (the last four weeks'
   deaths divided by the same lagged mix: 0.493, 0.534, 0.531, **0.531**) with `DCR_SD_LOGIT = 0.15` and no drift
   (`DCR_DRIFT_PER_WEEK = 0`). `DCR_LAG_WEIGHT = 0.35` because roughly a third of a week's confirmed deaths are deaths in care
   of cases confirmed earlier (community deaths, 63 % of the total this week, are confirmed and counted as cases on the
   same day). No drift: the ratio (0.53) has been flat for three weeks; Nord-Kivu (CFR 56.1 %) at 53 % of new cases with
   151 deaths on 255 cases pulls it up, Ituri's 89 on 185 and the community share pull it down. The four-week mean (0.522)
   sits one point below the last three weeks, which is why the organic +1 death median is **244** against a level of 247.
   (b) **Revision mixture** (`DEATH_REVISION_P_CUM = (0.03, 0.06, 0.08, 0.10)`, `DEATH_REVISION_SIZE = 314`,
   `DEATH_REVISION_SIZE_SD_LOG = 0.30`): on each path a reconciliation step enters the INSP cumulative death series in at
   most one horizon week, with cumulative probability 0.03 by the end of +1, 0.06 by +2, 0.08 by +3, 0.10 by +4 (a hazard
   0.03, 0.03, 0.02, 0.02), landing in that week's reported new deaths; its size is 314 × exp(N(0, 0.30)), i.e. a central 90 %
   range of ~190–510 that covers the Mandima-type (+95), Nord-Kivu-type (+182) and Ituri (314) gaps. Cases are untouched.
   What changed since last run's 0.04 → 0.12: the +1 hazard of 0.04 did not realise for a third week; thirty reports (1–29
   Nov) are on the old series with the 493 untouched; SE46 now states in print that the 493 are excluded from its
   provincial table; WHO (27 Nov), ECDC and US CDC print the reverted series. What keeps it above zero: the footnote says
   the exercise is live, the Nord-Kivu ledger gap widened to +182 deaths, the Beni-zone ledger is +53, and Reuters' grave
   counts add public pressure to reconcile without saying when. The script prints the realised share: the revision landed
   on 0.102 of paths (0.030 / 0.061 / 0.081 / 0.102 by +1…+4).
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution, i.e. the bounds of
the central q % interval; `median` is the 0.5 quantile. Counts are rounded to integers after quantile extraction and the
ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 | 335 | 411 | **470** | 536 | 653 |
| cases | new | +2 | 290 | 387 | **471** | 574 | 767 |
| cases | new | +3 | 248 | 363 | **473** | 612 | 893 |
| cases | new | +4 | 214 | 341 | **472** | 652 | 1,037 |
| cases | cumulative | +1 | 12,701 | 12,777 | **12,836** | 12,902 | 13,019 |
| cases | cumulative | +2 | 13,030 | 13,184 | **13,312** | 13,462 | 13,732 |
| cases | cumulative | +3 | 13,311 | 13,566 | **13,792** | 14,063 | 14,571 |
| cases | cumulative | +4 | 13,551 | 13,928 | **14,271** | 14,707 | 15,544 |
| deaths | new | +1 | 171 | 212 | **247** | 287 | 379 |
| deaths | new | +2 | 151 | 201 | **246** | 303 | 434 |
| deaths | new | +3 | 131 | 191 | **248** | 321 | 484 |
| deaths | new | +4 | 114 | 180 | **247** | 344 | 551 |
| deaths | cumulative | +1 | 6,253 | 6,294 | **6,329** | 6,369 | 6,461 |
| deaths | cumulative | +2 | 6,434 | 6,514 | **6,582** | 6,668 | 6,868 |
| deaths | cumulative | +3 | 6,594 | 6,726 | **6,842** | 6,990 | 7,269 |
| deaths | cumulative | +4 | 6,735 | 6,929 | **7,103** | 7,329 | 7,745 |

(The CSV carries all nineteen quantile columns; the five shown are the ones a reader checks first. The organic death
quantiles, printed by the script, are 171 / 244 / 347 at +1 and 113 / 244 / 522 at +4 for q05 / q50 / q95.)

**Why this path.** Eleven weeks of oscillation between 383 and 508 around a mean of ~464, the last four steps −4 %, −4 %,
+3 % and +6 %, all within one noise sd; a complete and clean data week; positivity 11–14 % on ~524 samples/day; a published
Rt of 0.90–1.05 with Katwa and Oicha the zones most likely growing; the agencies' "continued transmission" against the
model's flat 493; Nord-Kivu's second rise (Beni 113, Mabalako 27) against Ituri's third ease (Mangala 3, Nizi 11, Mambasa
10); the response visibly weaker (contacts 77.8 %, Djugu's 50,000 displaced, PoCs and labs down, the Mongbwalu handover,
Ngongolio) — which this run treats as a plateau whose engine keeps rotating (Beni–Mutwanga–Bunia–Pawa last week;
Beni–Mabalako–Bunia–Mandima–Watsa this week) and which, by the series' own rule, has not yet earned a lean. The four-week
increment median is **1,905** cases (90 % 1,185–3,178) against the flat-at-472 null of 1,889 and the previous run's 1,806.

**Interval width across horizons.** The 90 % band on new cases is ×0.71–1.39 of the median at +1 and ×0.45–2.20 at +4:
the growth-rate random walk compounds (the sd of the cumulative log-growth grows roughly as √k × 0.10 on top of the g₀
uncertainty of 0.13), while the observation-noise share of the width is roughly constant; the +1 band is a full-week band
this run because no day is observed. For cumulative counts the *relative* width narrows with the anchor in the denominator
(12,701–13,019 at +1 is ±1.2 %; 13,551–15,544 at +4 is ±7.0 %) even as the absolute width grows, because the anchor is
observed. **Deaths are wider and right-heavy**: the organic band is ×0.70–1.42 at +1 (smaller NB size, ratio
uncertainty), and the revision mixture puts a second, broad mode ~190–510 above it carrying 3 % of the mass at +1 (the hi80
→ hi90 step 334 → 379 in the CSV is where the mixture's upper mode begins; last week 303 → 348 at 4 %) and 10 % by +4
(where, spread over four landing weeks, it widens the band rather than splitting it: 114–551 for +4 new deaths,
6,735–7,745 cumulative). The case bands are near-symmetric in log space; no skew is imposed beyond the mixtures' own.

**Reported death-to-case relationship.** On the organic path the implied cumulative CFR drifts from 49.2 % to 49.6 % at +4
(weekly ratio 0.522 against the cumulative 49.2 %); with the revision mass the +4 cumulative medians give 7,103 / 14,271 =
**49.8 %**, i.e. the median path carries about a sixth of a 314-sized step's 1.3-point CFR effect. The ratio path is held
flat inside the observed range 0.49–0.53 of the last four weeks.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases**: 475 → 383 → 487 → 463 → 486 → 508 → 472 → 458 → 442 → 454 → 480; log steps −0.22, +0.24, −0.05, +0.05,
  +0.04, −0.07, −0.03, −0.04, +0.03, +0.06; eleven-week OLS slope **+0.004/week** (ten-week +0.006, six-week −0.012,
  four-week +0.017, three-week +0.041); the published model's Rt at 24 Nov is 0.90–1.05 (30 % CrI; 90 % 0.68–1.37), growth
  −0.007 to +0.003/day (30 %), doubling-time intervals spanning zero; zone P(R > 1) Katwa 56 %, Oicha 44 %, Rwampara 40 %,
  Bunia 38 %, Beni 36 %; SE46's EpiEstim (to 21 Nov): Beni 0.92 declining, Katwa 1.32 rising (doubling 19 d), Nizi 1.24,
  Mangala 1.18, Mandima 0.92, Rwampara 0.74; WHO EC: "continued transmission"; WHO on Nord-Kivu: rising "depuis plusieurs
  semaines"; the model: a flat 493. The doubling time on the eleven-week slope is ~190 weeks, on the three-week slope ~17
  weeks, the halving time on the six-week slope ~56 weeks — none is a trend. Positivity 11–14 % on ~524 samples/day,
  alerts ~3,500–5,000/day, validated suspects ~260–560/day. **Current regime: plateau** — volatile, 383–640 for eighteen
  weeks and 383–508 for eleven; the last four steps are each within a noise sd and net to +1 % over four weeks. Nord-Kivu's
  engine is Beni + Mabalako + Oicha + Mutwanga (+ Katwa, Musienene, Kalunguta), Ituri's Bunia + Mandima + Rwampara + Lita;
  Haut-Uélé's focus moved to Watsa / Pawa; Tshopo woke in Kisangani.
- **New deaths**: 222 → 192 → 224 → 233 → 221 → 285 → 239 → 228 → 239 → 239 → 250; log steps −0.15, +0.15, +0.04, −0.05,
  +0.25, −0.18, −0.05, +0.05, 0.00, +0.05; eleven-week OLS slope +0.015/week (the week-43 spike reverted and the series
  settled at ~0.52 of cases); the death series lags cases by roughly a week and is noisier (daily 26–47 this week); the
  ratio 0.53 for the third week. **Current regime: plateau** — with a pending reconciliation step in the *reported* series
  now at 3–10 % (§4.1 step 4b) that, if it lands, is read by the classifier as a reacceleration of reported deaths in that
  week and as an excursion thereafter.

`TP_CURRENT_REGIME = "plateau"` for both metrics.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 simulated paths of the *new* reported series (never the cumulative) and
assigns the path at each horizon to exactly one regime by the **net log change at the end of +k relative to now**,
`r_k = log(new_+k / level_now)` with `level_now` = 472.2 (cases) / 246.7 (deaths):

| regime | rule (plateau regime) | reading |
|---|---|---|
| `reacceleration` | `r_k > +TP_PLATEAU_BAND` (= +0.15, i.e. > 549 cases / > 287 deaths) | net upward: the week ends materially above today's level |
| `peak_decline` | `r_k < −0.15` (< 406 cases / < 212 deaths) | net downward: the plateau breaks into a decline |
| `plateau` | `|r_k| ≤ 0.15` **and** an intermediate week left ±`TP_EXCURSION_BAND` (= ±0.30, i.e. < 350 or > 637 cases; < 183 or > 333 deaths) | up-then-down / down-then-up: a substantial excursion that nets to zero |
| `continued_trend` | `|r_k| ≤ 0.15` with no such excursion | the plateau simply persists |

`any_substantial_change = reacceleration + plateau + peak_decline`; `continued_trend = 1 − any_substantial_change`.
Components are rounded to two decimals first and the aggregates are formed from the rounded components, so the identities
hold exactly in the CSV. `TP_PLATEAU_BAND = 0.15` is tied, as in every previous run, to the reported series' own one-step
noise (sd of the weekly log step 0.112); `TP_EXCURSION_BAND = 0.30` is two noise sds. At +1 there is no intermediate week, so
`plateau` is 0 by construction and every inside-band path is `continued_trend`. Probabilities are point-in-time (the
classification is re-done at each horizon), so they need not be monotone in k.

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.56 | 0.44 | 0.00 | 0.23 | 0.21 |
| cases | +2 | 0.37 | 0.63 | 0.03 | 0.30 | 0.30 |
| cases | +3 | 0.24 | 0.76 | 0.06 | 0.35 | 0.35 |
| cases | +4 | 0.16 | 0.84 | 0.08 | 0.38 | 0.38 |
| deaths | +1 | 0.50 | 0.50 | 0.00 | 0.25 | 0.25 |
| deaths | +2 | 0.32 | 0.68 | 0.06 | 0.31 | 0.31 |
| deaths | +3 | 0.19 | 0.81 | 0.11 | 0.35 | 0.35 |
| deaths | +4 | 0.13 | 0.87 | 0.12 | 0.37 | 0.38 |

**Reading.** At +1 the median case path (470) sits just under the level (472.2; r = −0.005), inside the ±15 % band
(406–549), which holds 0.56 of the paths (0.62 last week: with no observed day the +1 distribution is a full-week one and
more paths leave the band); the tails are near-symmetric, **0.23 down against 0.21 up**: the attractor is 0, and the
0.02 surplus on the downward side is the right skew of the mixtures in count space (more paths below 406 than above 549
when the median is a touch under the level). From +2 the split stays within 0.01 of even at every horizon (0.30 / 0.30,
0.35 / 0.35, 0.38 / 0.38); by +4 the compounding random walk has carried 0.76 of the paths out of the band in one direction
or the other, `plateau` (excursion-and-return) reaches 0.08, and `continued_trend` falls to 0.16 — the arithmetic
statement that an eleven-week-old plateau in a series with 11 % weekly noise is not expected to still look like one four
weeks on. One more week of this series is read as even between breaking down (Ituri easing for a third week, the model's
Ituri R under 1, positivity drifting down, the Djugu disruption suppressing detection) and breaking up (Nord-Kivu's second
rise, Katwa / Oicha growing, 50,000 displaced, contacts under 80 %, the ledgers entering), and from +2 as even.
**Deaths** at +1: 0.50 / 0.25 / 0.25 — the organic distribution alone (median 244 against a level of 246.7, r = −0.011)
gives 0.51 `continued_trend`, 0.26 `peak_decline` and 0.23 `reacceleration` (printed by the script); the revision mixture
moves 0.03 of the paths at +1 into `reacceleration` (a +314 step takes a 244 week to ~560, r = +0.82), net 0.25 / 0.25 /
0.50. At +2…+4 the paths on which the revision has landed and passed are classified `plateau` (an excursion beyond ±0.30
that nets back inside the band) — the death `plateau` component (0.06–0.12) exceeds the case one (0.03–0.08) for this
reason — while the paths on which it lands in that week join `reacceleration` (0.31 → 0.38 against the cases' 0.30 →
0.38); `continued_trend` for deaths is 0.13 at +4. The regimes are defined on the reported series, so this is the correct
reading of a reporting artefact the series may still be carrying; the organic death dynamics are the same plateau as the
cases, with the ratio held at its four-week mean leaning the organic path a point down.

**Against last run**: `any_substantial_change` for cases moves 0.38/0.62/0.75/0.82 → **0.44/0.63/0.76/0.84** (the +1 value
up 0.06 because no day of the week is observed; the tails balanced at every horizon); for deaths 0.45/0.67/0.80/0.89 →
**0.50/0.68/0.81/0.87**, the +1 tails now even (0.25 / 0.25) as the organic median moved to within 1 % of the level and the
revision share fell 0.04 → 0.03.

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every Numbers path, a weekly importation hazard per neighbour and integrates it:

- **Base rate** `base = (SPILL_PRIOR_EVENTS + SPILL_OBS_EVENTS) / (SPILL_PRIOR_CASES + SPILL_OBS_CASES)` = (2 + 1.9) /
  (3,470 + 10,070) = **2.88 × 10⁻⁴ export events per DRC confirmed case** (was 2.99 × 10⁻⁴) — a Gamma-Poisson posterior
  mean. Prior: the Kivu 2018–20 outbreak produced two export events to Uganda in 3,470 cases. Likelihood: this outbreak has
  produced **1.9 weighted events** (unchanged: the Kenyan index 1.0, the Nigerian case 0.5, the Mutwanga patient who died in
  Uganda 0.4; nothing new on any of them this week) over the ~10,070 confirmed cases since Uganda's last import (16 Jul;
  cumulative ~2,300 then → 12,366 now). No new export event occurred 23 Nov – 2 Dec: ECDC (26 Nov), UKHSA (26 Nov) and US
  CDC (1 Dec) list the same countries; WHO kept the PHEIC on 27 Nov naming no new country; the one suspected import of the
  window (JKIA, 29 Nov) tested negative on 30 Nov; Kenya's countdown runs to 23 Dec and Nigeria's to ~7 Dec; South Sudan's
  Yei alert has no published result; no neighbour reported a suspect. Uganda's own May–July episode (15 imported + 5
  locally acquired confirmed cases, outbreak over 27 Aug) is *not* counted in the likelihood because it was concurrent
  with the DRC declaration; it is what defines Uganda's destination share and onward-transmission probability.
- **Current weekly hazard** `H_i,now = base × level_cases × SPILL_DEST_SHARE_i × SPILL_PROXIMITY_i`, so Uganda's is
  2.88e-4 × 472.2 × 0.55 × 1.3 = **0.097/week** (a 32 % four-week cumulative probability on a flat DRC path before the
  realised exposures; last run 0.104/week). On each path the hazard scales with the simulated national weekly cases (`new_c /
  level_cases`); the provincial mix is held at its current value (the descriptive border shares from `BORDER_PROVINCES` are
  Uganda 0.67, Rwanda 0.18, South Sudan 0.08, Tanzania 0.03, Burundi 0.03, Zambia 0.02, Angola 0.02, CAR 0.01, RoC 0.001 —
  Rwanda's rose with Nord-Kivu's share).
- **Border-belt proximity multiplier** (`SPILL_PROXIMITY`; 1.0 unless named). The hazard is proportional to *national*
  weekly cases, so a change in *where* the cases are relative to a border is invisible to it; this factor carries what changed
  inside the national count. The script computes the border belt's share of national incidence from `BORDER_BELT_WEEKLY`:
  Uganda's belt (Mutwanga, Aru, Mahagi, Ariwara, Tchomia) fell from **6.4 % of national incidence in week 47 to 5.4 % in week
  48** (Mutwanga 28 → 22, Ariwara 0 → 3, Aru 1 → 1; Mahagi, Tchomia 0); South Sudan's (Aru, Dungu, Watsa) rose 0.9 % → **1.9 %**
  (Watsa 3 → 8, Aru 1); CAR's (Wapinda, Dakwa, Yakoma, Bosobolo) stayed at 0. The multipliers are **Uganda 1.3 (was 1.4),
  South Sudan 1.2 (was 1.1), CAR 1.2 (unchanged)**. Uganda's 5.4 % sits midway between the 3.4 % of week 46 (1.3) and the
  7.9 % of week 45 (1.4); what keeps it above 1: Kasindi commune at 95–96 confirmed since September with private centres
  admitting suspects, Beni at 113 a week, Bulongo's Uganda-built CTE now treating, the two Kasindi escapees still
  unaccounted for; against it the closed Bunagana / Kisoro crossings and the 19 Nov quarantine rules. South Sudan rises
  for Watsa's Doko cluster in the Kibali belt, Ariwara's +3 after 97 silent days, four escapees and the Morobo
  screening-centre attack. CAR stays at 1.2 for the pending Nord-Ubangi positive, 32 hospitalised suspects, Wapinda's
  unserved cluster and the ministry's port Sao complaint.
- **Destination shares** (`SPILL_DEST_SHARE`, sum to 1 over the nine neighbours plus "other"; all unchanged this run):

| destination | share | rests on |
|---|---|---|
| Uganda | 0.55 | the only neighbour with realised precedent (2019 ×2; 2026 ×15 imports) and the staging country of both October exports; Mutwanga 22 (13 on 26 Nov), Kasindi 95–96 confirmed, 17 of 22 Mutwanga health areas affected, Beni 113, Bulongo's CTE discharging, Ariwara +3, Kibirizi (fronting Bunagana) still at one case; shaded by the closed crossings, the 19 Nov measures and the fact that both October exports were *confirmed* outside the neighbour set |
| other | 0.10 | Kenya-type and Nigeria-type air exports and medevacs; both chains closed; the JKIA negative shows the channel is watched |
| South Sudan | 0.09 | Watsa 12 → 20 (Doko new), Pawa 10, Wamba 7, Ariwara +3 and Aru +1 on the Aba / Faradje axis, four escapees, two un-swabbed corpses at Haut-Uélé PoCs; Morobo screening centre attacked; WHO AFRO: five Haut-Uélé zones "preparing for potential cases"; readiness 72.5 %, "can detect but cannot yet contain" |
| Central African Republic | 0.08 | Nord-Ubangi 0 for a second week but one blood sample positive on Radi-one (28 Nov) not yet entered, 32 suspects hospitalised, Wapinda's beds at 108 %, 21 samples pending; CAR's ministry: non-compliance at port Sao, transhumance / fishing season |
| Rwanda | 0.07 | Kibirizi / Kanyabayonga at one case with restricted access and no contact count; southern Lubero's displaced moving toward Kirumba / Kayna; Lubero 4, Kayna / Alimbongo / Goma 0; Rwanda 3,266 suspects negative, 94 % readiness, 30-day entry bar |
| Republic of the Congo | 0.04 | Ubangi river corridor from Nord-Ubangi (0, one pending) and Sud-Ubangi (57 days clean); health-worker vaccination since 16 Nov |
| Burundi | 0.03 | Sud-Kivu silent since 29 May; the Gatumba influx of 30 Nov – 1 Dec comes from Uvira (0 active cases); the Bujumbura body's exposure retired last run |
| Tanzania | 0.02 | Priority 2; clinical training in Moshi; nothing else |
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
  - **Kasindi escapees of 30 Oct**: a fifth week without any report of recapture or crossing (Radio Moto's 1 Dec Mutwanga
    update and the 28 Nov Kasindi item are silent); only an onward chain could still surface: import 0.005 → **0.0025**
    (0.60, 0.90, 1.00, 1.00); local 0.005 → **0.0025** (0.45, 0.80, 1.00, 1.00).
  - **Haut-Uélé's four escapees of 22 Nov** (South Sudan): no follow-up in N-0193…N-0199 or WHO AFRO's Haut-Uélé feature; the
    incubation window for the escape date runs to ~13 Dec: 0.004 → **0.003**, timing advanced (0.50, 0.85, 1.00, 1.00).

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.097 / 0.186 / 0.266 / 0.338 | 0.013 / 0.045 / 0.075 / 0.102 |
| South Sudan | 0.016 / 0.032 / 0.048 / 0.063 | 0.002 / 0.009 / 0.016 / 0.023 |
| Central African Republic | 0.013 / 0.026 / 0.040 / 0.054 | 0.002 / 0.008 / 0.014 / 0.020 |
| Rwanda | 0.010 / 0.019 / 0.029 / 0.040 | 0.001 / 0.003 / 0.006 / 0.008 |
| Republic of the Congo | 0.006 / 0.011 / 0.017 / 0.023 | 0.001 / 0.003 / 0.005 / 0.008 |
| Burundi | 0.004 / 0.008 / 0.013 / 0.017 | 0.001 / 0.002 / 0.004 / 0.006 |
| Tanzania | 0.003 / 0.006 / 0.008 / 0.012 | 0.000 / 0.001 / 0.002 / 0.003 |
| Zambia | 0.001 / 0.003 / 0.004 / 0.006 | 0.000 / 0.001 / 0.001 / 0.002 |
| Angola | 0.001 / 0.003 / 0.004 / 0.006 | 0.000 / 0.001 / 0.001 / 0.002 |
| **ANY_NEIGHBOUR** | **0.145 / 0.270 / 0.376 / 0.466** | **0.020 / 0.072 / 0.120 / 0.164** |

**How the DRC trajectory enters each neighbour's number.** Every hazard is proportional to the simulated national weekly
cases on that path, so the flat central path leaves the four-week cumulative hazard at its current-level value, and the
`reacceleration` tail (0.21–0.38 of paths) is where most of the importation mass sits; the `peak_decline` tail lowers it.
Uganda is driven by Nord-Kivu + Ituri (Beni 113, Mabalako 27, Oicha 26; Mutwanga / Kasindi at the crossing, 5.4 % of national
incidence this week after 6.4 %; Ariwara 3, Aru 1, Mahagi and Tchomia 0), Rwanda by southern Nord-Kivu (Kibirizi 1 and
silent, Lubero 4, Kayna and Alimbongo silent, the Graben's displaced) and Sud-Kivu (silent), South Sudan by Haut-Uélé
(Watsa 8, Pawa 10, Wamba 7, Isiro 0) and northern Ituri (Ariwara 3, Aru 1), CAR and RoC by Nord-Ubangi's two zones (0 in
the week, one pending positive), Bas-Uélé and Sud-Ubangi (silent). Uganda's numbers decompose as: base hazard 0.097/week
(0.10 at +1 → 0.32 at +4 on the central path) ⊕ 30 Oct escapees import 0.0015 → 0.0025 ⊕ their local 0.001 → 0.0025.

**What moved versus last run.** Uganda's `imported_case` eases (0.105 → **0.097** at +1; 0.358 → **0.338** at +4): the lower
proximity multiplier (belt 6.4 % → 5.4 %), the lower base rate (more cases, no new event) and the faded exposure outweigh
the 5 % higher level. `ANY_NEIGHBOUR` imported_case at +4 is 0.466 (last run 0.478); South Sudan 0.058 → **0.063**
(multiplier 1.1 → 1.2 for Watsa and Ariwara; the escapee exposure fading); CAR 0.053 → 0.054; Rwanda 0.039 → 0.040 (the
larger Nord-Kivu share); every other neighbour is within ±0.001 of last run. **Drivers not assessed**: whether the two
Kasindi escapees or Haut-Uélé's four have been found (no report by the cutoff); the Bujumbura body's and the Yei alert's
results; the Nord-Ubangi Radi-one result's confirmation; whether Kibirizi's case has links across the Bunagana / Rutshuru
axis; where the Graben's displaced go (Kayna / Kirumba are 40 km from Kibirizi); Uganda-side alert or contact counts (none
published; the ministry posted nothing on Ebola 24 Nov – 1 Dec); IOM flow monitoring for the week of 23–29 Nov (SitRep 29
not out); any CAR, Rwandan, Congolese, Zambian or Angolan late-November surveillance count (none found); whether the
Morobo screening centre reopened.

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
| epiforecasts confirmed / modelled infections | 0.55 (was 0.54) | 0.50 | 1 Dec build (data cut 24 Nov): `p_drc_national` 30 % 0.503–0.606, 60 % 0.453–0.674, 90 % 0.372–0.806 (the line was retrievable again; last week it was read from the cumulative-infection ratio); cumulative infections 30 % 22,903–27,065 against 12,021 confirmed (ratio 0.44–0.52, which includes the ~5 % still pending at the cut) |
| epiforecasts onset-triangle ascertainment | 0.40 (unchanged) | 0.50 | "median modelled ascertainment" 30 % 0.363–0.430, 60 % 0.326–0.471, 90 % 0.272–0.548 (1 Dec build) |
| MoH "confirmed = one third of all cases" | 0.35 | 0.60 | AP, 13 Oct; no newer statement; MSF (25–28 Nov): "probablement sous-estimée"; ECDC (26 Nov): "likely … larger than currently reported" |
| chain visibility | 0.32 (was 0.33) | 0.60 | AP (30 Nov): new cases "among people who were not being monitored as contacts"; Reuters / Africa CDC: ~15 % of new cases from contact lists (six-month report: 11 % ever); national follow-up 74.4–85.1 % in the week, 77.8 % at the anchor, Nord-Kivu 67.8–77.0 % (71.5 %); the Djugu displacement (~50,000) scattered the Nizi / Iga-Barrière / Mongbwalu contacts; Kibirizi's contacts unlisted; 63 % of the week's stated deaths swab-positive community deaths with post-mortem positivity 32–34 % in Nord-Kivu |
| alert cascade | 0.43 (was 0.44) | 0.50 | INSP SE41: 61.2 % of validated alerts tested × ~0.75 share of true cases that raise an alert; week 48: Nizi and Lita labs suspended 25–27 Nov, Haut-Uélé 3 of 13 labs all week, 65–73 Ituri results pending, PoC Iga-Barrière / Avakubi / Butuhe down, Bafwasende and Lwemba suspended, Bas-Uélé 52 % non-conformant samples and 0 EDS on death alerts, Nord-Ubangi samples pending / in transit with Wapinda's beds at 108 % and no lab, Watsa's resistance to rings, two un-swabbed corpses in Haut-Uélé, private facilities admitting suspects in Kasindi and Beni, the Ngongolio attack; counter-signals: samples 369–750/day (3,669 in the week), alerts 3,500–5,000/day, positivity drifting down 13.6 → 11.4 %, Ituri labs back to 15/15, free care in 14 Ituri zones from 28 Nov, the Nord-Kivu funeral ban |
| CFR coherence | 0.60 (unchanged) | 0.50 | observed confirmed CFR 49.2 %, delay-corrected 44.5–51.0 % (90 %), structural 30 % 0.49–0.54 (90 % 0.41–0.63), vs the HCW cohort 28 % (Uganda-run units 15–18 %) and historical BDBV 30–50 %; given death reporting ~0.73, a true CFR of 35–45 % implies rr_c ≈ 0.6–0.7 |

**Deaths** (`UR_SIGNALS_DEATHS`):

| signal | implied rr | logit sd | rests on |
|---|---|---|---|
| epiforecasts `death_ascertainment` | 0.89 (unchanged) | 0.45 | 30 % 0.878–0.916, 60 % 0.853–0.931, 90 % 0.795–0.953 (1 Dec build, data cut 24 Nov, fitted on the un-harmonised series) |
| community-death capture | 0.59 (was 0.60) | 0.50 | 157 of the week's 250 stated deaths (63 %) swab-positive community deaths; Ituri EDS failures 17 of 74 (23 %, 25 Nov) and 18 of 81 (22 %, 27 Nov) with 14 deferred on two days; Nord-Kivu body-bag refusals at Musienene / Mutwanga / Kalunguta, one body un-swabbed and unsecured (29 Nov), two at Mutwanga / Vuhovi (23 Nov), EDS teams needing escorts at Beni's Bundji cemetery; Haut-Uélé two corpses "non swabés ni sécurisés" and swab refusals; Bas-Uélé 0 EDS on 5 death alerts over two days; Mandima's ledger 445 deaths vs INSP 350; the Nord-Kivu ledger +182; counter: the funeral ban with EDS-only burials, Nord-Kivu 89–92 EDS a day on 94–122 alerts; an unswabbed or un-alerted community death is never counted (DRC reports zero probable deaths) |
| excess-grave satellite analysis | 0.55 (unchanged) | 0.60 | Reuters (23 Nov, restated 29 Nov): Bunia 1,077 excess deaths vs 707 official by early November (> 50 % above), ~7× in June, ~2× in September; Mongbwalu's main cemetery 25 % above the official toll by August; WHO: "evidence that a proportion of cases and deaths were never detected"; Muyembe: the early gap "logical". Excess all-cause deaths include indirect and non-Ebola deaths and Bunia is the worst-hit town, so the implied confirmed-death capture (~0.5–0.7 in Bunia) is read as 0.55 nationally with a wide sd; no new analysis this week |
| CFR coherence | 0.68 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ≈ 0.45 and true CFR 35–45 % |

Signals that could **not** be assessed: any serosurvey; health-service utilisation after June; the share of suspected cases
never tested after the SE41 window; deaths still pending among recent cases (handled by the lag mix in Numbers, not here);
the composition of the Nord-Kivu provincial surplus (+97 / +182) and of Mandima's 95-death gap (probable deaths counted
locally, confirmed deaths awaiting national entry, or double counts) and of the 493 unallocated Ituri CTE deaths; how much
of Bunia's excess mortality is indirect; the fate of the dispersed Djugu contacts and the > 1,000 lost after Cantine-Aloya;
Durba's test status beyond the 20 tabulated; Wapinda's > 400 claimed suspects and its pending positive.

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.296 | 0.384 | **0.452** | 0.522 | 0.620 |
| cases | underreporting_rate | 0.380 | 0.478 | **0.548** | 0.616 | 0.704 |
| cases | underreporting_factor | 1.61 | 1.91 | **2.21** | 2.60 | 3.38 |
| deaths | reporting_rate | 0.570 | 0.668 | **0.730** | 0.784 | 0.847 |
| deaths | underreporting_rate | 0.153 | 0.216 | **0.270** | 0.332 | 0.430 |
| deaths | underreporting_factor | 1.18 | 1.28 | **1.37** | 1.50 | 1.75 |

Posterior logit mean/sd: cases −0.192 / 0.411; deaths +0.996 / 0.438 (computed from the signal tables above by
`reporting_rate_draws`).

**Reading and reconciliation.** The case rate moves 0.455 → **0.452**: the model's `p_drc_national` is read one notch higher
(0.55) now that the line is retrievable, while the chain-visibility and alert-cascade signals pull down one notch each for
the Djugu displacement, the suspended labs and PoCs and the > 85 % off-list share — the two moves cancel. Death reporting
moves 0.732 → **0.730**: the community-death signal eases to 0.59 for the 22–23 % EDS failure rates and the un-swabbed
corpses, against the model's 0.89 and the funeral ban. Implied true burden at the anchor: 12,366 / 0.452 ≈ **27,400
infections** (just above the model's 30 % CrI 22,903–27,065 at the 24 Nov cut, which is five days and ~350 confirmed cases
earlier) and 6,082 / 0.730 ≈ **8,330 deaths**, an **implied true CFR of 30.4 %** — at the low end of the historical BDBV
range (30 % in 2007, 50 % in 2012) and consistent with the health-worker cohort's 28 %. If the harmonisation or a
provincial reconciliation is real, further confirmed deaths exist and are pending; they belong to late reporting (§8,
§9.3), and on their arrival the *reported* death count rises without the true count changing — i.e. the death reporting
rate as nowcast here (ever reported ÷ true) already counts them as eventually reported; the Bunia graves that no one
swabbed are the part that never arrives.

---

## 8. Late reporting (recent-week backfill, cohort = week 48 by onset / by date of death)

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
  onset, 30 % 0.543–0.560, 90 % 0.518–0.584 (build 1 Dec, data cut 24 Nov; unchanged for the fourth week)**, WHO AFRO
  SitRep 27's DHIS2 extract (onset-to-report median 5 days, 90th percentile 14 days) and SE46's EpiEstim table, whose
  7-day delay correction multiplies the latest week's zone counts by ~3–5; the mixture below reproduces a 7-day share of
  ~0.53.
- Backlog component: with scenario probability `LR_CASE_BACKLOG_P = 0.14` (unchanged; varied ×`exp(N(0, 0.5))`) the delay is
  instead Gamma(2, mean `LR_CASE_BACKLOG_MEAN = 21` days): retrospective investigation of community clusters and data
  harmonisation — the Djugu belt's deferred confirmations (Nizi / Iga-Barrière / Mongbwalu, with PoC and labs down,
  tracing halted and ~50,000 displaced) are a week older and partly inside the week-48 cohort; Haut-Uélé's 3 of 13 labs and
  the 65–73 pending Ituri results replace last week's 89 pending Nord-Kivu results; Bafwasende and Lwemba remain
  suspended; Bas-Uélé's samples are 52 % non-conformant (re-sampling delays); Nord-Ubangi's samples sit in transit; the
  Isiro stoppage is unresolved; against it Ituri's labs are back to 15/15 and the Butembo / Katwa staff are back at work.
  Late confirmations enter the INSP series as *new* cases on the entry date, so they never revise the truncated week — the
  right-truncation is invisible on the report-date basis and must be read on the onset basis, which is what this block does.

Delay for **deaths** (death → confirmed-death report): fast Gamma mean `LR_DEATH_DELAY_MEAN = 3.3` (×`exp(N(0, 0.20))`),
shape 1.6; backlog p = **0.14** (unchanged), mean 21 days. In-care deaths of confirmed cases (37 % of deaths this week) are
reported the next day; community deaths are confirmed by post-mortem swab in 1–4 days, with the EDS tables' deferred
burials (Ituri 14 deferred on 26 and 27 Nov with 22–23 % failures, Nord-Kivu 28 alerts carried over on 27 Nov, body-bag
refusals, Haut-Uélé's two un-swabbed corpses, Ituri's 73 death-sample results "à préciser") as the visible queue. The
backlog share is held because the queue is of last week's length, Mandima's ledger runs 95 above INSP, the Nord-Kivu
ledger +182, and the 493 CTE deaths are still "en cours de ventilation"; those are deaths of earlier cohorts, but the
channel that produced them is open to the week-48 cohort too. The Reuters grave analysis says part of the gap is never
recovered — that part is §7's, not this block's. Deaths remain **faster** than cases (7-day share 0.86): a death is an event
with a swab, an onset is a date recalled at investigation.

Signals not assessed: INSP's onset-basis curve carries no cumulative *n*, so the level of the onset triangle cannot be
measured from the primary source; the 14/21/28-day shares are not published by the model (only the 7-day share), so the
tail shape is this run's; how long the Djugu disruption and the Isiro stoppage last inside the window (a settlement in +1
shifts confirmations back into +1); whether the 65–73 pending Ituri results are week-48 onsets; whether the Mongbwalu
handover changes the CTE's reporting line.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.685 | 0.740 | **0.775** | 0.805 | 0.848 |
| cases | late_report_fraction | +1 | 0.402 | 0.448 | **0.475** | 0.500 | 0.532 |
| cases | late_report_fraction | +2 | 0.115 | 0.153 | **0.180** | 0.208 | 0.245 |
| cases | late_report_fraction | +3 | 0.025 | 0.042 | **0.057** | 0.075 | 0.103 |
| cases | late_report_fraction | +4 | 0.008 | 0.015 | **0.023** | 0.032 | 0.050 |
| cases | still_unreported_fraction | +1 | 0.182 | 0.245 | **0.295** | 0.348 | 0.427 |
| cases | still_unreported_fraction | +2 | 0.052 | 0.085 | **0.110** | 0.145 | 0.208 |
| cases | still_unreported_fraction | +3 | 0.022 | 0.037 | **0.052** | 0.075 | 0.115 |
| cases | still_unreported_fraction | +4 | 0.010 | 0.020 | **0.030** | 0.042 | 0.070 |
| deaths | unreported_this_week | 0 | 0.400 | 0.470 | **0.522** | 0.573 | 0.650 |
| deaths | late_report_fraction | +1 | 0.295 | 0.345 | **0.380** | 0.410 | 0.453 |
| deaths | late_report_fraction | +2 | 0.025 | 0.043 | **0.060** | 0.080 | 0.115 |
| deaths | late_report_fraction | +3 | 0.010 | 0.018 | **0.027** | 0.040 | 0.062 |
| deaths | late_report_fraction | +4 | 0.005 | 0.010 | **0.017** | 0.025 | 0.043 |
| deaths | still_unreported_fraction | +1 | 0.062 | 0.100 | **0.135** | 0.180 | 0.267 |
| deaths | still_unreported_fraction | +2 | 0.030 | 0.052 | **0.073** | 0.103 | 0.165 |
| deaths | still_unreported_fraction | +3 | 0.017 | 0.030 | **0.045** | 0.065 | 0.108 |
| deaths | still_unreported_fraction | +4 | 0.010 | 0.017 | **0.027** | 0.040 | 0.068 |

**Reading.** Just over three-quarters of the week-48 onset cohort's eventual confirmed reports had not been made by Sunday
29 Nov — because with a mean onset-to-confirmation delay of ~7 days an onset on the Thursday of the week has roughly a
one-in-four chance of being confirmed by Sunday and an onset on the Sunday almost none. Just under half the cohort arrives
during the +1 week, another 18 % in +2; 3.0 % arrives after four weeks (the backlog component). Deaths are far less
truncated (52 % unreported at week end, 13.5 % after one more week). The values are within ±0.003 of last run's at every
quantile (the parameters are unchanged; the seed differs). The right-truncation magnitude is large in fraction terms but
modest in *count* terms for the report-date series the Numbers block forecasts, because the report-date series is by
construction complete (see §9.4).

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points
Same 40,000 paths. The regime probabilities in §5 are the shares of paths whose *new* reported cases (deaths) at the end of
+k fall in each regime zone; the median is never classified alone. Check: at +1 the median case path (470) has
r = log(470 / 472.2) = −0.005, inside the ±0.15 band, and `continued_trend` (0.56) is indeed the largest component; the
near-even 0.23 / 0.21 tail split is the zero attractor with a full simulated week (no day known) and the count-space skew;
at +4 the median (472) has r = 0.000, still inside the band, but `continued_trend` is only 0.16 because the band holds the
median and little else once the random walk has compounded — the two tails (0.38 / 0.38) are the distribution's spread,
not a directional call. For deaths the mixture median at +1 (247) has r = +0.001, inside the band, while the organic
median (244) has r = −0.011; the `peak_decline` component (0.25) is the organic lower tail (0.26) rounded, the
`reacceleration` component (0.25) the organic upper tail (0.23) plus the 0.03 revision mass, and the `plateau` component
at +2…+4 (0.06–0.12) is the revision's excursion netting back — all are what the Numbers distribution says about the
reported series, which is what the regimes are defined on.

### 9.2 Numbers ↔ Underreporting
The Numbers block forecasts *reported* counts under **stable ascertainment** over the four weeks for cases: no trend is
imposed on the reporting rate and none is in the data (sample volume ~524/day with positivity 11–14 % and no trend, alert
volume ~3,500–5,000/day, contact follow-up 74–85 % in the week; the detection-raising and detection-suppressing events of
§2.5 are of the size of the shock mixture, 0.20, not of a trend, and the two that could become trends — the Djugu
displacement and the Nord-Kivu funeral ban — point in opposite directions). For deaths, ascertainment is stable on the
organic path, and the one *change in reporting over the window* that is known — a pending reconciliation step — is
carried explicitly by the revision mixture rather than by a trend. The organic death-to-case ratio in Numbers (0.522) is
the *reported* ratio, consistent with the ascertainment pair: true CFR × rr_d / rr_c = 0.304 × 0.730 / 0.452 = 0.491 — the
reported cumulative ratio (49.2 %) is reproduced from the underreporting pair (the two blocks were built to agree on this
identity); the weekly path ratio sits three points above it because the four-week window holds three 0.53 weeks. If a
reconciliation lands, the reported cumulative CFR steps to ~50–51 % with no change in the true CFR: it is a change in
death *capture* (late allocation of confirmed in-care deaths or of swabbed community deaths held in a provincial ledger),
exactly the community-death / CTE channel in §7 and §8, not in lethality.

### 9.3 Late reporting ↔ Underreporting
The two partition the cohort's missing reports: §7 covers reports that never arrive (54.8 % of true cases, 27.0 % of true
deaths at the median), §8 the delay among the 45.2 % / 73.0 % that do. Implied share of the week-48 cohort's **true** cases
reported by +k, `reporting_rate × (1 − still_unreported_+k)` at the medians (printed by the script): **0.32 / 0.40 / 0.43 /
0.44** (cases); **0.63 / 0.68 / 0.70 / 0.71** (deaths). Plausible: by a month after the week the reported count of that week's
onsets is essentially its permanent value, a little under half of the true onsets; the deaths of that week are ~seven in ten
counted within a week. The 493 "en cours de ventilation" deaths, the +314 if real, and whichever part of the Nord-Kivu
(+182) and Mandima (+95) surpluses is confirmed deaths awaiting national entry are the same partition applied to earlier
cohorts: confirmed deaths that exist in CTE or provincial registers, i.e. inside the "ever reported" 73 %, whose national
entry is delayed — late reporting, not underreporting; Bunia's unswabbed graves are the complement.

### 9.4 Late reporting ↔ Numbers
The Numbers block is on the report-date basis, on which INSP's cumulative is complete every day (silent subtractions of
12 and 21 Oct, a silent +3 on 28 Oct, a +314 that lived for one report, a never-published 2 Nov and a +2 / −2 Lubunga pair
are all inside the shock and revision mixtures). Backfill of week-48 onsets shows up in Numbers as *new* reports in the +1
and +2 weeks: at the medians, 0.475 × (eventual week-48 onset reports) arrives in +1, i.e. roughly half of the 470 forecast
for +1 is late confirmation of week-48 onsets — which is why the +1 week's reported count is largely determined by onsets
that have already happened, and why the absence of an observed Monday this run costs real information (the +1 band is
×0.71–1.39 instead of ×0.75–1.34). The 48 of Sunday 29 Nov is read in this light: it came with the week's second-lowest
sample count (419) on a Sunday, after a 87 / 78 Thursday–Friday pair, and the week still summed to 480 — a weekend dip,
not a turn; the level blend (0.7 / 0.3), the zero attractor and the symmetric shock carry that; the backlog assumption
(14 % of cases and deaths confirmed > 2 weeks after the event) is the same one that motivates the reporting-shock mixture
in Numbers (`P_SHOCK = 0.20`), and the death-backlog channel is the same one that produced the +314 and the Lubunga pair.
The Djugu disruption inside +1 is carried in both blocks the same way: as deferred, not lost, confirmations (backlog p) and
as a symmetric shock on the +1 count (P_SHOCK).

### 9.5 Spillover ↔ the rest
Same anchor (29 Nov), same paths, same hotspot read: Nord-Kivu 52 % / Ituri 41 % / Haut-Uélé 6 % of the last two weeks'
incidence, all inside the plateau with the engine rotated to Beni–Mabalako–Bunia–Mandima–Watsa and the border belt at 54 %
of the week; Mutwanga / Kasindi at the crossing (5.4 % of national incidence after 6.4 %, two escapees unaccounted for,
Kasindi 95–96 cumulative, Bulongo's CTE treating) is what the eased proximity multiplier carries into Uganda's hazard;
Watsa's Doko cluster, Ariwara's +3 and Haut-Uélé's escapees raise South Sudan; Nord-Ubangi's pending positive holds CAR;
Kibirizi's single case and the Graben's displaced hold Rwanda's share; Kayna, Alimbongo and Goma silent. The flat central
path leaves every neighbour's four-week hazard at its current-level value; the `reacceleration` tail of §5 is where the
importation mass concentrates. Uganda's local_transmission (0.10 at +4) sits below its imported_case (0.34) by the factor
ONWARD_P × lag structure plus the realised exposures, and ANY local (0.16) < ANY imported (0.47). The death-revision mixture
does not enter Spillover (hazards scale with cases).

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** 16 rows; header exact; all 19 quantile columns non-decreasing within every row; non-negative integers;
  cumulative ≥ anchor at every quantile and non-decreasing across horizons; `+1` cumulative = anchor + `+1` new at every
  quantile (12,366 + 335 = 12,701 … 12,366 + 653 = 13,019; 6,082 + 171 = 6,253 … 6,082 + 379 = 6,461).
- **Turning points** 40 rows; `continued_trend + any_substantial_change = 1` and
  `any_substantial_change = plateau + peak_decline + reacceleration` exactly at every metric × horizon; regimes derived from
  the Numbers paths; non-monotone across horizons where the paths say so.
- **Spillover** 80 rows; non-decreasing in k; `local ≤ imported` everywhere; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at every
  event × horizon on the rounded values (e.g. imported +4: max 0.338 ≤ 0.466 ≤ 0.559).
- **Underreporting** 6 rows; each quantity's quantiles ordered; `underreporting_rate` = 1 − flipped `reporting_rate` and
  `underreporting_factor` = 1 / flipped `reporting_rate` within rounding; `reporting_rate` ∈ (0, 1].
- **Late reporting** 18 rows; fractions ∈ [0, 1]; `still_unreported` non-increasing in k and ≤ `unreported_this_week` at
  every quantile; identities exact on every scenario, median gaps +0.010 / +0.011.
- Shared frame: `forecast_date` 2026-12-02, `anchor_date` 2026-11-29, `days_from_anchor` 7/14/21/28, horizon dates
  identical across the four horizon-bearing CSVs; `current_week_ending` 2026-11-29; `country` = `DRC`,
  `source_countries` = `DRC`. `python3 scripts/validate_forecasts.py` (the repository's validator for the runs to
  2026-09-22) still passes for those nine runs. Re-running the script reproduces the five committed CSVs byte for byte
  (md5 checked after the final comment edits).

---

## 11. Limitations

1. **The death series carries a reconciliation risk of uncertain size and status**, now at 3 → 10 % with a size range of
   ~190–510: if INSP re-applies the 314 in +1 the realised new deaths (~560) sit above this run's hi90; if a Nord-Kivu-type
   +182 lands it sits near the hi90; if nothing lands the death medians are ~3 high at +1 and the upper bounds too wide.
2. **No day of the +1 week is observed.** Last run's observed Monday turned out to be the week's median day and the week
   finished 7 % above the forecast; this run has no such anchor inside the window, so the +1 band is a full-week band and
   the +1 median rests entirely on the level blend.
3. **The zero attractor** now rests on a rule (three steps to earn a lean) applied against two rises, Nord-Kivu's second
   consecutive increase and a response that weakened inside the window; if Nord-Kivu's rise and the Djugu / Graben
   displacement compound, the central path is ~5 % low by +2 and ~10 % by +4; if Ituri's ease spreads to Beni, it is high
   by the same amounts — both inside the 50 % band at +2 and at its edge by +4.
4. **The +1 window carries the Djugu aftermath** (tracing and PoCs down in a belt that reports ~30 cases a week, the WHO
   team out of Mongbwalu, the Mongbwalu CTE in transition) and the Ngongolio incident, whose net sign on *reported* counts
   is not known; `P_SHOCK = 0.20` is symmetric by design.
5. **Nord-Kivu is at 53 % of the week with contacts at 71.5 %**, Beni's CFR at 64 %, Katwa's Rt above 1 for three weeks and
   a quarter of patients under five: the province where a step change upward would not be an artefact.
6. **No serosurvey.** Every underreporting signal is surveillance-derived and shares blind spots; `UR_EXTRA_SD` is the
   acknowledgement, not a measurement. The grave-count signal is the only non-surveillance evidence and is used with a wide
   sd because excess mortality is not Ebola mortality.
7. **The onset triangle's level is not measurable** from INSP; the late-reporting shape beyond 7 days is this run's.
8. **Spillover rests on a base rate** from one prior outbreak and 1.9 weighted export events whose weights have not moved
   for lack of new evidence; the proximity multipliers are judgmental (Uganda's eases to 1.3 on a belt share of 5.4 %);
   Uganda has published no alert or contact counts, so its clean sheet is attested by its ministries, ECDC, US CDC and WHO
   rather than evidenced; the Yei alert, the Radi-one positive and the escapees are unknowns. Kenya and Nigeria are outside
   the neighbour set and both chains are closed.
9. **The international-agency sweep was incomplete** (the sub-agent assigned to it was stopped by a safeguard before
   reporting); WHO AFRO SitRep 28 and UKHSA week 47 were not located, so WHO's 21-day provincial comparison and
   community-death share for weeks 46–48 are not in this run's evidence.
10. **Structural**: the late-reporting block and the underreporting block are linked only through the reconciliation in
    §9.3; the "recoverable" cohort is defined as eventually-reported, so `still_unreported_+4` is a pure delay tail (3.0 %).

---

## 12. Summary

Anchor Sunday 29 Nov 2026: **12,366 confirmed cases / 6,082 confirmed deaths** (INSP N-0199, uploaded 30 Nov, verified from
the PDF; 21–29 Nov reproduced day by day by the epiforecasts observation file sourced from INRB-UMIE, 24 Nov by ECDC and
WHO, 27 Nov by Reuters / AP / UN News, 29 Nov by US CDC). Week 48 printed 480 / 250, the eleventh week of a volatile
plateau (383–508) and its highest week since October, in a complete and clean data week (every SitRep published, every
delta reconciling nationally, per province and per zone, no new zone, no revision; no day of the +1 week observed because
N-0200 was not out). Nord-Kivu rose for a second week (255; Beni 113, Mabalako 27) and out-reported Ituri (185) for the
first time, while Haut-Uélé's Watsa and Tshopo's Kisangani woke; fighting north of Bunia displaced ~50,000, PoCs and labs
in the Djugu belt were down, the WHO team stayed out of Mongbwalu and MSF handed its CTE to the Ministry, the Nord-Kivu
governor banned wakes, a Beni health centre was attacked, and the Nord-Kivu provincial ledger ran +97 / +182 above the
national table; the +314 Ituri death harmonisation was not re-applied in thirty reports, so its re-entry risk is cut to
3–10 %. The published model's Rt (0.90–1.05 on data to 24 Nov, Katwa and Oicha the zones most likely growing, a flat 493
forecast for the week to 1 Dec) and WHO's "continued transmission" leave the central path flat with no lean (the attractor
stays at 0 by the series' own three-step rule): +1 median 470 new cases (90 % 335–653), four-week cumulative median 14,271
(13,551–15,544); deaths 247 at +1 (organic 244 plus a 3 % chance of a reconciliation step; 90 % 171–379) and 7,103
cumulative at +4 (6,735–7,745). The turning-point block, read off the same 40,000 paths, gives the case plateau 0.56 at +1
with an even 0.23 / 0.21 tail split, and by +4 a three-way split (0.16 persists, 0.38 breaks down, 0.38 breaks up); for
deaths 0.50 / 0.25 / 0.25 at +1. Spillover lowers Uganda's proximity multiplier on a border-belt share that fell to 5.4 %,
raises South Sudan's for Watsa and Ariwara, keeps CAR's for a pending Nord-Ubangi positive and fades the escapee
exposures: ANY_NEIGHBOUR imported case 0.15 → 0.47 across the four weeks, Uganda 0.10 → 0.34, South Sudan 0.06 and CAR 0.05
at +4, every other neighbour ≤ 0.04; no neighbour reported a confirmed or suspected case (Kenya's JKIA traveller tested
negative). Case reporting is nowcast at 0.45 and death reporting at 0.73 (implied true CFR 30.4 %), and 78 % of week 48's
eventually-reported cases (52 % of deaths) were still unreported at the anchor, almost all arriving within two weeks. The
five deliverables share one anchor, one path set and one ascertainment pair, and every identity between them is checked
in code.
