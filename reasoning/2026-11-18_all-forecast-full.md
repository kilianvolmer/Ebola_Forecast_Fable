# BDBV 2026 DRC outbreak — full forecast, run 2026-11-18

**`forecast_date` 2026-11-18 (Wednesday, ISO week 47) · `anchor_date` 2026-11-15 (Sunday, end of epi week 46) ·
`current_week_ending` 2026-11-15 · horizons +1…+4 = 2026-11-22, 11-29, 12-06, 12-13 (`days_from_anchor` 7, 14, 21, 28) ·
`country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central African
Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Seventeenth weekly run of this series (previous runs are indexed in `forecasts/all/METHODS.md`). All five CSVs are produced
by **`reasoning/code/forecast_2026-11-18.py`** (numpy only, fixed seed 20261118, 40,000 Monte-Carlo paths);
`python3 reasoning/code/forecast_2026-11-18.py --check` rebuilds them byte for byte and runs the structural self-checks.
Every number in the CSVs is traceable to a `DATA` row or a named parameter in the `P = dict(...)` block of that script; this
document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-11-18_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-11-18_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-11-18_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-11-18_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-11-18_full.csv` | 18 |

---

## 0. Headline

**Ninth week of the plateau, third small decline, a clean week of data.** Weekly-new confirmed cases: 475 (wk38) → 383 → 487
→ 463 → 486 → 508 → 472 → 458 → **442** (wk46); confirmed deaths 222 → 192 → 224 → 233 → 221 → 285 → 239 → 228 → **239**. The
anchor Sunday is an observed SitRep: **11,432 confirmed cases / 5,593 confirmed deaths at 15 Nov** (INSP N-0185, uploaded
17 Nov 12:02 UTC; reproduced by US CDC on 17 Nov and by the INRB-UMIE repository). Every SitRep of the week was published
(N-0179…N-0186; N-0172 of 2 Nov is still the only gap in the series), the seven stated 24-hour counts (52, 72, 83, 57, 62,
60, 56 cases; 33, 46, 38, 34, 27, 36, 25 deaths) sum exactly to the Sunday-to-Sunday difference, and every daily step
reconciles nationally, per province and per health zone. The one seam is tiny: N-0185 booked two Lubunga (Tshopo) deaths
flagged "En cours d'harmonisation" and N-0186 withdrew them without comment, so Monday 16 Nov (N-0186) is **+72 cases /
+37 deaths on the cumulative basis** (39 stated) and enters the +1 week as an observed day (`OBSERVED_IN_WINDOW`). The +314
Ituri death harmonisation was not re-applied in sixteen reports; the 493 "à ventiler" deaths are now footnoted "en cours
de ventilation" and unchanged.

**The map shifted again.** Beni 103 → 71, Mutwanga 35 → 14, Mandima 79 → 65, Mambasa 30 → 24 and Nord-Kivu as a whole 202
→ 169, while Bunia 35 → 51, Mangala 21 → 31, Oicha 13 → 25, Katwa 7 → 12 and Haut-Uélé 24 → 35 rose — Haut-Uélé with a new
zone, **Watsa** (first cases 11 Nov; a health-worker cluster at the Polyclinique Bavière in Durba, the Kibali gold town, with
14 positives reported locally against 9 in the national table; the response team was stoned out of Nganya on 17 Nov).
Ituri 51 % / Nord-Kivu 38 % / Haut-Uélé 8 % / Tshopo 2 % of the week; 68 of 178 zones. The Butembo / Katwa / Musienene CTE
and PCI staff strike announced for 12 Nov did start, went to a minimum service 13–15 Nov and resumed as a full "grève sèche"
on 16 Nov, unsettled at the cutoff and never mentioned in a SitRep (the three zones kept reporting 12 / 4 / 5 cases). WHO
counts > 1,000 contacts lost and three confirmed cases unaccounted for after the Cantine-Aloya attacks (a second attack hit
the same locality on 11 Nov, Mabalako again on 12 Nov); Africa CDC (15 Nov) calls the outbreak "still not under control" with
> 80 % of new cases outside contact lists; the joint WHO / Africa CDC / UN statement of 15 Nov says rapid transmission has
been "halted" in Mongbwalu, Nyankunde, Nizi, Rwampara and Butembo and Bunia's new cases "halved". Deaths 239 (ratio 0.53;
59 % of the stated deaths swab-positive community deaths).

**The previous run (2026-11-11) scored on the median**: +1 median 443 new cases against **442** realised (ratio 0.998; 50 %
band 393–499), deaths 228 against 239 (1.048; 50 % 200–263); cumulative 11,433 vs 11,432 and 5,582 vs 5,593; both
turning-point calls realised (`continued_trend`, given 0.59 for cases and 0.53 for deaths); the revision did not land
(given 0.07); no neighbour reported a confirmed case (ANY_NEIGHBOUR imported 0.18 at +1). §3 scores it and §4.1 states what
changes: the trend window grows with the plateau (`TREND_WEEKS` 8 → 9), the long-run attractor moves from 0 to **−0.01/week**
for the third consecutive decline and a published Rt now centred just below 1 (30 % CrI 0.90–1.02 on data to 14 Nov), the
observed Monday (72 / 37) enters +1, `P_SHOCK` stays 0.18 for the Butembo stoppage and the Durba cluster, the death-revision
mixture is cut again (0.07 → **0.05** at +1; 0.21 → 0.14 at +4) but its size is widened to cover a Mandima- or Nord-Kivu-type
reconciliation, Spillover lowers Uganda's proximity multiplier on a border-belt share that fell 7.9 % → 3.4 %, raises South
Sudan's for Watsa, retires the Nigeria chain, fades the Kasindi and Budaka exposures and adds a Burundi exposure (a
Bujumbura death whose body was intercepted at Kavimvira), Underreporting nudges three signals down, Late reporting raises
the backlog shares 0.12 → 0.13.

**Central path**: +1 median **448** new cases (90 % 337–598; Monday's 72 is observed, the remaining six days simulated),
then 443, 441, 438; deaths **236** at +1 (organic median 233, the mixture adding the 5 % revision mass; 90 % 173–423),
four-week cumulative median **13,218** cases (12,559–14,383) and **6,568** deaths (6,224–7,163). Turning points (plateau
regime, ±15 % band): continued plateau 0.63 at +1 falling to 0.18 at +4, `peak_decline` 0.18 → 0.39, `reacceleration` 0.19 →
0.36; for deaths 0.56 / 0.21 / 0.23 at +1. Spillover: `ANY_NEIGHBOUR` imported case 0.16 → 0.49 across +1…+4, Uganda 0.11 →
0.36, CAR 0.07 and South Sudan 0.06 at +4, every other neighbour ≤ 0.03. Case reporting is nowcast at **0.46** (90 %
0.31–0.63), death reporting at **0.77** (0.62–0.88); 77 % of week 46's eventually-reported cases (52 % of deaths) were still
unreported at the anchor, almost all arriving within two weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (retrieved 2026-11-18 00:05–01:00 UTC, i.e. at or before the information cutoff).

### 1.1 Primary: INSP daily situation reports (national MoH / Institut National de Santé Publique)

| SitRep | reporting date | uploaded (UTC, WordPress media API `date_gmt`) | URL |
|---|---|---|---|
| N-0178 (previous anchor) | 2026-11-08 | 2026-11-10 07:53 | https://insp.cd/wp-content/uploads/2026/11/SitRep_MVE_RDC_N178_08-11-2026_corrige.pdf |
| N-0179 | 2026-11-09 | 2026-11-10 21:50 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N179_09-11-2026_corrige.pdf |
| N-0180 | 2026-11-10 | 2026-11-12 05:33 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N180_10-11-2026_corrige-1.pdf |
| N-0181 | 2026-11-11 | 2026-11-12 22:56 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N181_11-11-2026_corrige_2.pdf |
| N-0182 | 2026-11-12 | 2026-11-14 14:16 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N182_12-11-2026_corrige.pdf |
| N-0183 | 2026-11-13 | 2026-11-15 22:04 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N183_13-11-2026_corrige-VF.pdf |
| N-0184 | 2026-11-14 | 2026-11-15 22:11 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N184_14-11-2026_VF.pdf |
| **N-0185** | **2026-11-15** | **2026-11-17 12:02** | https://insp.cd/wp-content/uploads/2026/11/SitRep_N185_15-11-2026_VF-2.pdf (`_VF.pdf` and `_VF-1.pdf` byte-identical) |
| N-0186 | 2026-11-16 | 2026-11-17 19:12 | https://insp.cd/wp-content/uploads/2026/11/SitRep_N186_16-11-2026_VF-1.pdf (newest asset on insp.cd at the cutoff) |
| N-0187 | 2026-11-17 | **not uploaded** at the cutoff (five guessed file names 404; media search "N187" empty) | — |
| INSP weekly table SE44 (CNC meeting 11 Nov; week 1–7 Nov) | 2026-11-07 | 2026-11-17 12:18 | https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE44_2026.pdf |
| INSP weekly tables SE45 / SE46 | — | **not published** (404) | — |

The media API (`https://insp.cd/wp-json/wp/v2/media?per_page=40&orderby=date&order=desc&media_type=application`, queried
18 Nov 00:08 UTC) and the posts API list N-0186 as the newest item; posts exist for every SitRep
(e.g. https://insp.cd/sitrep-n185-mve-bdbv-15-11-2026/). Publication lag this week was 1.4–2.5 days after the reporting
date, with N-0183/N-0184 and N-0185/N-0186 each released as pairs. Each PDF was downloaded and text-extracted (`pdftotext
-layout`); the headline box, Tableau 1 (province), Tableau 2 (province × health zone), Tableau 3 (alerts), the laboratory,
contact, EDS, case-management, PoE and vaccination sections were read, and every daily delta reconciles with the SitRep's own
stated 24-hour count nationally, per province and per zone (§2.1). Headline box = Tableau 1 total = Tableau 2 total on every day.

Earlier days in the `DATA` block (30 Aug – 8 Nov, N-0108…N-0178) are carried from the previous runs' primary-sourced
tables. 9–16 Nov are reproduced identically by the INRB-UMIE `BDBV2026-Data` national series (build 17 Nov, "add sitRep
186"; N-0172 missing from that repository too); 9, 10, 11 and 14 Nov by ECDC's 11, 12, 13 and 16 Nov updates; 15 Nov by US
CDC (17 Nov); 9 Nov by UKHSA week 45 (12 Nov) and by Reuters / AP (10–11 Nov).

### 1.2 Cross-validation, modelling inputs and context

| source | published | data cut | URL |
|---|---|---|---|
| **ECDC epidemiological updates** of 11, 12, 13 and 16 Nov (11,042 / 5,387 at 9 Nov; 11,114 / 5,433 at 10 Nov; 11,197 / 5,471 at 11 Nov; **11,376 / 5,568 at 14 Nov**, a three-SitRep bundle "+179 cases and 97 deaths" with Ituri 93, Nord-Kivu 58, Haut-Uélé 19, Tshopo 9; provincial table at 14 Nov identical to N-0184 (Ituri 7,858 / 3,715, NK 2,860 / 1,590, HU 523 / 223 with Watsa newly affected 11 Nov, Tshopo 107 / 33); 68 of 178 zones; "Data reported by DRC … under continuous review and harmonisation" (the +314 sentence has not returned); "it is likely that the outbreak in DRC is larger than currently reported"; Kenya's last patient discharged 11 Nov and all contacts cleared; Nigeria's patient discharged in Switzerland 11 Nov, all 62 contacts cleared 13 Nov, one contact still quarantined in Switzerland; Uganda unchanged; no new country; no update on 14, 15, 17 or 18 Nov) | 2026-11-11 · 11-12 · 11-13 · 11-16 | 11-09 · 11-10 · 11-11 · 11-14 | https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026/2026-11-11 · …/2026-11-12 · …/2026-11-13 · …/2026-11-16 · https://www.ecdc.europa.eu/en/public-health-events/2026-eip-00026 |
| **US CDC situation summary** (DRC **11,432 / 5,593 at 15 Nov**, 0 probable; multi-country 11,463 / 5,597; Uganda 20 + 1 probable / 2 + 1, "no reported active cases"; Kenya 9 / 2; Nigeria 1; France 1; suspected cases "temporarily excluded … pending ongoing investigations and data standardization") · CDC CFA scenario assessment unchanged since 2 Nov (Scenario C; 10,498 / 5,107 at 31 Oct) | 2026-11-17 · 11-02 | 11-15 · 10-31 | https://www.cdc.gov/ebola/situation-summary/index.html · https://www.cdc.gov/cfa-qualitative-assessments/php/data-research/eboladrc2026-scenarioassessment.html |
| **WHO**: no Disease Outbreak News on this outbreak after DON 625 (6 Nov; DON 626 of 13 Nov is MERS / Qatar, DON 627 of 17 Nov chikungunya / Switzerland) · DG member-state briefing 11 Nov ("almost 11 000 … more than 5300 deaths", ~3,000 recovered; **> 1,000 contacts lost and 3 confirmed cases unaccounted for after Cantine-Aloya**, 66 dead incl. 3 health workers; "transmission is slowing in some areas … still expanding in other areas") · **DG opening remarks, third IHR Emergency Committee, 17 Nov** ("> 11 000 cases and 5400 deaths, in 67 health zones across eight provinces"; cases "more than doubled" in three months; "400 to 500 new cases … every week"; "two-thirds of confirmed deaths … outside of treatment centres"; contact follow-up "below target"; 7 in 10 under-fives died; two BDBV candidate vaccines to join the trial; Kenya's 42-day countdown started; "The risk beyond the DRC's borders is not theoretical"; EC statement not published by the cutoff) · media briefing 17 Nov ("> 11 300 cases and 5500 deaths", Bunia new cases "halved") · WHO AFRO External SitRep 25 (data to 7 Nov) remains the newest on IRIS (No. 26 not published) | 2026-11-11 · 11-17 · 11-17 · 11-10 | ~11-09 · ~11-15 · ~11-16 · 11-07 | https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-member-state-briefing-on-ebola-outbreak-in-the-democratic-republic-of-the-congo---11-november-2026 · https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-third-ihr-emergency-committee-meeting-on-bundibugyo-virus-disease-epidemic-in-the-democratic-republic-of-the-congo---17-november-2026 · https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-media-briefing---17-november-2026 · https://news.un.org/en/story/2026/11/1168827 · https://iris.who.int/handle/10665/388073 |
| **epiforecasts *BVDOutbreakSize* real-time joint model, results build of 17 Nov** (summary "last updated 17 Nov, data as of 14 Nov"; `observations.toml` as_of 2026-11-14, still skips the 30 Oct harmonised deaths; newest tag results-3522; **Rt 30 % 0.90–1.02, 60 % 0.82–1.11, 90 % 0.69–1.28; growth −0.008 to +0.002/day (30 %; 90 % −0.025 to +0.019)**; cumulative infections 30 % 20,992–25,196, 90 % 16,144–34,406 (1.4–3.0× confirmed); p_drc_national 30 % 0.512–0.624, 90 % 0.369–0.815; onset ascertainment 30 % 0.364–0.439 (onset fit now converges, R-hat 1.046); death_ascertainment 30 % 0.876–0.912, 90 % 0.791–0.953; 7-day reporting share 30 % 0.542–0.559, 90 % 0.518–0.584; delay-corrected confirmed CFR 47.7 % (44.3–51.3), naive 48.9 %, structural 52.6 % (40.6–64.7); **one-week forecast for 15–21 Nov: 491 cases (90 % 347–686; 30 % 453–529) and 232 deaths (179–294)**; Rt on 21 Nov 0.98 (0.68–1.37); provinces P(R > 1): Ituri 38 % (R 0.64–1.34), Nord-Kivu 33 % (0.61–1.27), Haut-Uélé 62 %, Tshopo 49 %, Nord-Ubangi 72 %, "2 of 8 provinces more likely than not growing"; zones: Beni 21 % (forecast ~76, 35–146), Mandima 19 % (46, 16–100), Bunia 29 % (48, 18–103), Mangala 62 %, Oicha 41 %, Mutwanga 39 %, Nizi 40 %, Kalunguta 37 %, Mambasa 30 %; joint fit not converged (R-hat 1.11); evaluation: the frozen 7 Nov fit's 8–14 Nov forecast (90 % 394–1,047, 30 % 585–773) covered the 456 observed on the high side, bias +0.54; pooled case bias +0.42, relative skill 5.08 vs a persistence baseline, 90 % coverage 0.87; the 10 Nov build's 577 (416–786) for 7–13 Nov saw 438 (inside), its Beni 128 (66–232) saw 57 (miss low)) | 2026-11-17 | 2026-11-14 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/summary.html (also `estimates/national.html`, `estimates/province.html`, `forecasts/national.html`, `evaluation/forecast/national.html`); https://raw.githubusercontent.com/epiforecasts/BVDOutbreakSize/main/data/observations.toml; https://github.com/epiforecasts/BVDOutbreakSize/releases (403 through the proxy; tag via `git ls-remote`) |
| **INRB-UMIE BDBV2026-Data** (national series to 16 Nov: 11,042 / 5,387 (9 Nov) … 11,432 / 5,593 (15 Nov), 11,504 / 5,630 (16 Nov); SitRep 172 missing; 30 Oct deaths 5,058; health-zone file at 16 Nov: Beni 905 / 586, Bunia 2,105 / 759, Mandima 639 / 321, Mutwanga 125 / 35, Oicha 141 / 59, Mabalako 134 / 45, Katwa 698 / 433, Butembo 356 / 213, Rwampara 1,235 / 463, Nizi 883 / 328, Mambasa 160 / 85, Kalunguta 123 / 61, Mangala 460 / 180, Aru 26 / 7, Tchomia 86 / 27, Yakoma 4 / 0, Wapinda 6 / 1; zone deaths sum to 5,137 against 5,630 — the 493 unallocated, footnoted in every SitRep 180–186) | build 2026-11-17 ("add sitRep 186", PR #237) | 2026-11-16 | https://github.com/INRB-UMIE/BDBV2026-Data |
| UKHSA Outbreaks under monitoring, week 45 (11,042 / 5,387 at 9 Nov; +510 / +261 vs week 44 on its Monday-to-Monday basis; Nord-Kivu 7-day average 31 > Ituri 29 at 7 Nov; UK risk low) — week 46 not published (404) | 2026-11-12 | 2026-11-09 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-45-week-ending-8-november-2026 |
| **Africa CDC / WHO / UN joint six-month statement** (15 Nov: "> 11 000 cases and 5400 deaths", 400–500 cases/week, 67 zones, contact follow-up below target, two-thirds community deaths, rapid transmission "halted" in Mongbwalu, Nyankunde, Nizi, Rwampara and Butembo, Bunia "halved", ~2,000 beds in 104 centres, ~3,000 recovered, > 80 attacks on health care, second attack on Cantine-Aloya 11 Nov) · **DG Kaseya to Reuters / Al Jazeera, 15 Nov** ("> 11,200 infections and 5,500 deaths"; "over 80 % of new cases emerge outside contact lists"; "> 65 % of deaths in the community"; "still not under control"; USD 1.3 bn of 2.9 bn released) · Mankoula briefing 12 Nov (4 armed attacks, 11 facilities hit, > 1,000 contacts lost, 3 confirmed cases unaccounted for; 11,145 / 5,437 multi-country) · RFI / allAfrica 16 Nov: CAR and South Sudan "major concern", Rwanda / Burundi at risk if spread reaches Goma / Bukavu | 2026-11-15 · 11-15 · 11-13 · 11-16 | ~11-14 · ~11-14 · 11-10 · — | https://africacdc.org/news-item/six-months-on-accessing-hard-to-reach-communities-key-to-halting-ebola-outbreak/ · https://www.aljazeera.com/news/2026/11/15/africa-cdc-says-ebola-outbreak-in-dr-congo-still-not-under-control · https://www.contagionlive.com/view/ebola-outbreak-reaches-11-145-cases-5437-deaths · https://allafrica.com/stories/202611170097.html |
| Wires / UN / NGO: Reuters and AP 10–11 Nov (11,042 / 5,387); Euronews 11 Nov; AP six-month piece 15 Nov; UNICEF 13 Nov (data to 4 Nov: 2,959 child cases (28 %), 1,737 child deaths (35 %), 72 % of confirmed under-fives died); OCHA weekly overview week 45 (data to 8 Nov); **MSF 12 Nov** (in Beni "près des trois quarts des patients … auraient contracté la maladie dans une structure médicale"; in Ituri only 9 % of its patients were listed contacts; ~⅔ of recent deaths in the community; staff "ni formé ni rémunéré, et parfois contraint de faire grève"); no Bloomberg item; no peer-reviewed or preprint estimate of Rt, CFR, ascertainment, delays or forecasts for this outbreak 11–18 Nov (medRxiv API scan of all 398 records posted 11–18 Nov; the only hit is an LSHTM methods preprint on historical outbreaks; Eurosurveillance, MMWR, Lancet, NEJM, Nature searches return only pre-November items) | 2026-11-11 · 11-15 · 11-13 · 11-12 · 11-12 | — | https://www.aljazeera.com/news/2026/11/11/ebola-cases-in-dr-congo-pass-11000-with-5387-deaths · https://fr.euronews.com/2026/11/11/epidemie-debola-la-plus-meurtriere-au-congo-11-042-cas-et-5-387-morts · https://www.ajc.com/news/2026/11/ebola-outbreak-remains-out-of-control-in-congo-6-months-into-response/ · https://www.unocha.org/attachments/3ff1828f-08f8-473b-8e89-7da8c835e79f/OCHA_DRC_EVD_Weekly%20MVE%20Outbreak_semaine%2045.pdf · https://www.msf.fr/communiques-presse/ebola-en-rdc-msf-alerte-sur-l-inquietant-decalage-entre-les-moyens-financiers-deployes-et-les-lacunes-de-la-reponse · https://www.medrxiv.org/content/10.64898/2026.11.10.26367756v1 |
| **INSP weekly table SE44** (CNC of 11 Nov, uploaded 17 Nov): week 1–7 Nov = 453 cases / 220 deaths vs 503 / 262 the week before ("cas rapportés −9,9 %"); by province Ituri 202 / 111, Nord-Kivu 218 / 96, Haut-Uélé 26 / 9, Tshopo 4 / 4, Nord-Ubangi 3 / 0 ("Baisse de transmission à confirmer"); 15 zones silent ≥ 21 days; line-list deaths 19 Oct – 8 Nov 434 vs 564 the prior 21 days (−23 %, "saisie récente incomplète"), community 399 vs 510, < 5 y 25.5 % of confirmed deaths (95.5 % in the community), Beni 127 community deaths (32 %); **no EpiEstim table, no projections, no 21-day case comparison this time** | 2026-11-17 | 2026-11-07 | https://insp.cd/wp-content/uploads/2026/11/Repartition_hebdomadaire_des_cas_deces_letalite_SE44_2026.pdf |
| **WHO–MoH press conference, Bunia, 12 Nov (Ahuka / Bélizaire)**: "> 11,000 cases, > 5,000 deaths", ~3,000 recovered, 400–500/week, active foci on the Wamba–Bolébolé axis toward Bafwasende, southern Ituri and northern Nord-Kivu (Mambasa, Beni); lack of IPC in private facilities "explique un peu ces forts taux de décès communautaire"; a claim that Tshopo has "> 42 jours sans cas" (contradicted by Tshopo's +10 cases in the week — read as zone-level, Kisangani) · WHO AFRO 12 Nov: 81 attacks on health care verified · **actualite.cd 17 Nov**: transmission "interrompue" in several first epicentres; Radio Okapi 16 Nov: Bunia ISTM CTE 7 positives, Rwampara 3, Nia-Nia 3, Mongbwalu 0 confirmed / 4 suspects, Mambasa 14 · Minister Kamba (11 Nov): "les grèves des prestataires ralentissent la riposte", direct state payment promised (actualite.cd 14 Nov); no Council-of-Ministers readout 11–18 Nov | 2026-11-13 · 11-14 · 11-17 · 11-16 · 11-14 | — | https://actualite.cd/2026/11/13/ebola-en-rdc-malgre-le-renforcement-de-la-riposte-la-transmission-reste-active-dans · https://actualite.cd/2026/11/14/ebola-en-rdc-loms-fait-etat-de-81-attaques-contre-les-structures-sanitaires-depuis-le · https://actualite.cd/2026/11/17/ebola-en-rdc-la-transmission-interrompue-dans-de-nombreux-premiers-epicentres-bunia · https://www.radiookapi.net/2026/11/16/actualite/sante/ebola-en-ituri-baisse-des-cas-positifs-mais-les-risques-de-propagation · https://actualite.cd/2026/11/14/ebola-msf-deplore-les-conditions-de-travail-des-prestataires-engages-dans-la-riposte-en |
| **Butembo / Katwa / Musienene strike**: started 12 Nov ("seuls les médecins travailleront avec les psychologues", Radio Moto 12 Nov); minimum service 13–15 Nov at ITAV, Kitatumba, Matanda, Katwa, Musienene pending the provincial health coordinator (Reporter.cd 13 Nov); **"reprise de la grève sèche" 16 Nov** — "aucun de nous ne sera visible dans ces structures" (Mediacongo 17 Nov); continuing 17 Nov (Radio Moto); Nord-Kivu coordinator Dr Mwanzembe: patients in the CTEs not cared for, transit-centre supervisors among the strikers (Mediacongo 13 Nov); no arrears reported paid · Komanda–Yedi (Irumu) IOM-hired control-point staff paralysed since 12 Nov; IOM says Bunia / Aru / Mahagi / Nia-Nia staff "déjà en train d'être payés" (Radio Okapi 13 Nov) · Bafwasende health structures closed ~2 weeks (Congoquotidien 14 Nov) | 2026-11-12 · 11-13 · 11-17 · 11-17 · 11-13 · 11-13 · 11-14 | — | https://www.mediacongo.net/article-actualite-169549_lutte_contre_ebola_reprise_de_la_greve_seche_des_prestataires_des_cte_et_services_pci_a_butembo_katwa_et_musienene.html · https://www.reporter.cd/ebola-a-butembo-les-grevistes-suspendent-partiellement-leur-mouvement-jusqua-lundi/ · https://www.radiomoto.net/2026/11/17/nord-kivu-des-agents-des-cte-de-butembo-katwa-et-musienene-poursuivent-leur-greve-seche/ · https://www.radiookapi.net/2026/11/13/actualite/sante/ebola-en-ituri-les-prestataires-de-controle-et-prevention-en-greve-sur · https://www.congoquotidien.com/2026/11/14/ebola-bafwasende-soins-interrompus/ |
| **Security**: WHO DG 11 Nov on Cantine-Aloya (above); second attack on the same locality the morning of 11 Nov (joint statement); ADF attack at Kamahume (Mabalako) 12 Nov, 4 killed; households fleeing Baswagha-Madiwe toward Maboya / Beni / Butembo from 14 Nov (Radio Okapi 16 Nov); no report that any Kelekele patient or Oicha fugitive was found, no resumption of Mabalako's activities · **Durba / Watsa (Haut-Uélé)**: "14 positifs", all staff of the Polyclinique Bavière, treated on site; Bavière and CH Mgr Julien Andavo closed by arrêté "mais elle est pleine"; Durba CTE not operational at 15 Nov; Barrick / Kibali memo (12 Nov) confirms two deaths linked to the two facilities; on ~17 Nov a response and Red Cross decontamination team was stoned out of Nganya and its vehicle sabotaged (actualite.cd 17 Nov) · Lwemba (Mandima) facilities suspended consultations, laboratory and maternity from 16 Nov after death threats (Radio Moto 17 Nov) | 2026-11-16 · 11-17 · 11-12 · 11-17 | — | http://www.radiookapi.net/2026/11/16/actualite/securite/beni-des-menages-fuient-des-localites-de-baswagha-madiwe-apres-les · https://actualite.cd/2026/11/17/haut-uele-nganya-durba-la-riposte-contre-ebola-attaquee-coups-de-pierres-et-de-machettes · https://journaldesnations.net/kibali-barrick-alerte-son-personnel-la-notification-de-deux-cas-confirmes-debola-dans-les-communautes-environnantes/ · https://radiomoto.net/2026/11/17/ituri-des-fosa-suspendent-les-soins-suite-aux-menaces-de-mort-a-lwemba |
| **Provincial / zone ledgers above the national table**: Nord-Kivu provincial coordination 2,791 / 1,691 / 612 active at 7 Nov (Journal des Nations 13 Nov) vs INSP 2,720 / 1,488 at 8 Nov (≈ +70 cases / +200 deaths); **Mandima civil society (15 Nov): 627 cases / 445 deaths (CFR 70.9 %)** vs INSP 635 / 317; 34 living suspects on 15 Nov, 8 transferred to the Biakato Mines temporary CTE; resistance in Lwemba, Malutu, Alima, Somé (Mediacongo) · Mambasa 127 / 57 at 11 Nov, ~20 new/week for three weeks, 28-bed CTE overwhelmed, patients waiting in non-specialised centres; provincial authorities (16 Nov): Mambasa down to 14 positives · Beni / Mutwanga: Kasindi commune "60 cas confirmés positifs depuis le 14 septembre" (national coordination visit 16 Nov, Radio Moto 17 Nov); Bulongo 6 confirmed / 1 death (Radio Okapi 17 Nov); Beni CTE discharged 8 on 16 Nov; third Beni CTE / Bulongo CTE / Lubiriha transit centre: no opening reported · Tshopo: Kisangani CTE's "100e cas de la Tshopo" (a 12-day-old infant, died 17 Nov), a teacher's death 16 Nov · Dr Élysée Nako died at the Isiro CTE 16 Nov | 2026-11-13 · 11-16 · 11-12 · 11-16 · 11-17 · 11-17 · 11-17 · 11-17 | — | https://journaldesnations.net/butembo-greve-dans-plusieurs-structures-de-prise-en-charge-debola-les-agents-denoncent-des-inegalites-salariales-et-des-arrieres-de-paiement/ · https://www.mediacongo.net/article-actualite-169529_ebola_a_mandima_445_deces_la_societe_civile_alerte_sur_les_failles_de_la_riposte.html · https://www.radiookapi.net/2026/11/12/actualite/sante/recrudescence-des-cas-debola-mambasa-les-capacites-de-prise-en-charge · https://www.radiomoto.net/2026/11/17/rdc-la-coordination-nationale-de-la-riposte-contre-ebola-evalue-ses-activites-a-kasindi/ · https://www.radiookapi.net/2026/11/17/actualite/sante/beni-les-autorites-de-bulongo-sensibilisent-les-responsables-religieux-et · https://actualite.cd/2026/11/17/tshopo-tragique-fin-du-combat-dun-nourrisson-contre-ebola-au-cte-de-kisangani · https://actualite.cd/2026/11/17/rdc-le-corps-medical-perd-un-autre-medecin-emportee-par-ebola-isiro |
| **Uganda**: no confirmed, probable or suspected case 11–18 Nov in ECDC (12, 13, 16 Nov), US CDC (17 Nov) or the WHO DG's remarks; Minister Ayume (13 Nov): "no current suspected cases", the DRC border stays closed ("reopening could bring another outbreak"; risk "within 20–30 km inside DRC"); Nebbi RDC (14 Nov): border "will remain closed"; ten Congolese arrested 6 Nov in Echuya forest (Kisoro) after bypassing Bunagana screening (Monitor 8 Nov); Uganda–Rwanda joint simulation at Katuna / Gatuna 10–12 Nov; UNICEF Uganda 17 Nov on Kasese's 54 km porous border; no reopening of Mpondwe-Lhubiriha, Bunagana, Goli or Vurra; **no follow-up on the two Kasindi escapees of 30 Oct or the Budaka absconder** | 2026-11-13 · 11-14 · 11-08 · 11-13 · 11-17 | — | https://www.monitor.co.ug/uganda/news/national/ebola-threat-keeps-dr-congo-subjects-away-as-alur-kingdom-marks-16th-coronation-5670544 · https://www.monitor.co.ug/uganda/news/national/10-congolese-arrested-for-illegal-entry-in-kisoro-5663182 · https://www.monitor.co.ug/uganda/news/national/uganda-rwanda-drill-together-to-stop-ebola-at-katuna-border-5669498 · https://allafrica.com/stories/202611130521.html · https://www.unicef.org/uganda/stories/ugandas-border-communities-are-building-their-first-line-defence-against-ebola-virus |
| **South Sudan**: no confirmed case (MFA 12 Nov; Radio Tamazuj 13 Nov: 76 alerts to 30 Oct, 33 PCR-negative, the rest discarded); six embassies (DE, JP, NL, NO, UK, US) joint concern statement 12 Nov; **WHO AFRO 12 Nov: importation risk 99 %, readiness 72.5 %**, the October simulation showed the country "cannot yet contain it safely"; a Yei alert "awaiting lab confirmation in early November" with no published result | 2026-11-13 · 11-12 · 11-13 | — | https://www.radiotamazuj.org/en/news/article/south-sudan-rejects-ebola-concerns-raised-by-diplomatic-missions · https://afro.who.int/countries/south-sudan/news/first-case-who-helps-south-sudan-prepare-ebola-bundibugyo-virus-disease |
| **CAR**: no case or alert; the Ministry calls the threat "de plus en plus croissante" with Yakoma's cases facing Ouango-Gambo and the front nearing Haut-Mbomou (Oubangui Médias 11 Nov) · **Burundi**: no case or alert in press; INSP N-0182 (Sud-Kivu PoE): the body of a man who died in Bujumbura on 5 Nov was routed to Goma via Uvira (Kavimvira) on 10 Nov and intercepted — no test result found · **Republic of the Congo**: 12 Nov briefing of 30 national experts, gaps in IPC / case management / burials (WHO AFRO 13 Nov) · **Rwanda**: ECDC: screening reinforced at land PoE and Kigali airport; Gatuna joint drill · **Tanzania, Zambia, Angola**: nothing dated 11–18 Nov (last items October / July / August) · **Kenya**: last patient discharged and last 11 contacts released 11 Nov, countdown to 23 Dec · **Nigeria**: all 62 contacts cleared 13 Nov, no secondary case, Level-3 alert kept; one contact still quarantined in Switzerland (ECDC 16 Nov) · UK medevac doctor: no update after 5 Nov | 2026-11-11 · 11-14 · 11-13 · 11-16 · 11-11 · 11-13 | — | https://oubanguimedias.com/2026/11/11/ebola-rca-la-menace-se-fait-de-plus-en-plus-croissante-selon-le-ministere-de-la-sante/ · https://afro.who.int/fr/countries/congo/news/maladie-virus-ebola-le-congo-renforce-sa-preparation-dans-les-zones-prioritaires · https://www.aljazeera.com/news/2026/11/11/kenya-discharges-last-ebola-patient · https://www.africanews.com/amp/2026/11/13/nigeria-ebola-patient-contacts-complete-21-day-monitoring-without-signs-of-infection/ |
| Previous run's sources carried forward (MoH "confirmed = a third of all cases", AP 13 Oct; INSP SE41 61.2 % of validated alerts tested; MMWR 75(35) alert testing 72 %; Kivu 2018–20 export precedent; Uganda outbreak-end statement 27 Aug; the Kasindi escapees of 30 Oct; the Budaka absconder; the Wapinda escapee; WHO DON 625; INSP SE43) | — | — | listed in `reasoning/2026-11-11_all-forecast-full.md` §1 |

Searched and **not found** at the cutoff: INSP SitRep N-0187 and the SE45 / SE46 weekly tables; any INSP, Ministry or
Council-of-Ministers explanation, re-application or withdrawal of the +314 Ituri deaths or of the 493 "à ventiler"; ECDC
updates of 14, 15, 17 and 18 Nov; any WHO DON after 625 on this outbreak; WHO AFRO SitRep 26; the third IHR EC statement and
temporary recommendations; an RRA v5; a CDC CFA update after 2 Nov; UKHSA week 46; an epiforecasts build on SitRep 185 or
later; any peer-reviewed or preprint estimate of Rt, CFR, ascertainment or delays for this outbreak 11–18 Nov; a Council of
Ministers readout of 13 Nov; any Nord-Kivu provincial bulletin figure for 11–17 Nov; any Ituri provincial cumulative
statement; a settlement of the Butembo / Katwa / Musienene strike or any arrears paid; the fate of the ~180 Kelekele
patients and contacts, Oicha's six fugitives, the two Kasindi escapees, the Wapinda escapee, the Budaka absconder or the
Bujumbura body's test result; the South Sudan Yei alert result; confirmation that the Bulongo CTE, the Lubiriha transit
centre or a third Beni CTE opened; an Ervebo restock for Nord-Kivu or TUMAINI enrolment numbers; any confirmed, probable or
published suspected BDBV case in any of the nine neighbours 11–18 Nov; any new country with a case.

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| date | SitRep | cum cases | cum deaths | 24 h cases (by province) | 24 h deaths (community swab+ / CTE) | samples / positives | contacts seen | Δ check |
|---|---|---|---|---|---|---|---|---|
| Sun 8 Nov | N-0178 | 10,990 | 5,354 | 70 (It 40, NK 23, HU 5, Tsh 2) | 31 = 22 + 9 | 614 / 70 (11.4 %) | 79.2 % | previous anchor |
| Mon 9 Nov | N-0179 | 11,042 | 5,387 | 52 (It 30, NK 17, HU 5) | 33 = 19 + 14 | 557 / 52 (9.3 %) | 79.7 % (NK 76.9) | ✓ national, province, zone; Ituri Tableau 3: 179 validated, 109 investigated |
| Tue 10 Nov | N-0180 | 11,114 | 5,433 | 72 (It 44, NK 24, HU 3, NU 1) | 46 = 30 + 16 | 603 / 72 (11.9 %) | 85.5 % | ✓; Wapinda 5 → 6; NK 604 hospitalised, 252 confirmed outside CTE/CT |
| Wed 11 Nov | N-0181 | 11,197 | 5,471 | 83 (NK 41, It 37, HU 5) | 38 = 28 + 10 | 647 / 83 (12.8 %) | 80.9 % | ✓; **new zone Watsa** (2, both community deaths) → 68 zones; Mangala 15, Beni 14 |
| Thu 12 Nov | N-0182 | 11,254 | 5,505 | 57 (NK 26, It 25, HU 4, Tsh 2) | 34 = 19 + 15 | 602 / 57 (9.5 %) | 82.6 % | ✓; alerts notified only 2,390 (NK 655); Mudzi Bala PoC incident |
| Fri 13 Nov | N-0183 | 11,316 | 5,532 | 62 (It 40, HU 13, NK **7**, Tsh 2) | 27 = 14 + 13 | 485 / 62 (12.8 %) | 83.8 % | ✓; NK 150 samples (250–311 other days), Watsa +7; a detection dip |
| Sat 14 Nov | N-0184 | 11,376 | 5,568 | 60 (It 28, NK 25, Tsh 5, HU 2) | 36 = 14 + 22 | 634 / 60 (9.5 %) | 83.1 % | ✓; CTE deaths > community deaths for the only day; Ituri contacts printed 5,298 |
| **Sun 15 Nov** | **N-0185** | **11,432** | **5,593** | **56 (NK 29, It 23, HU 3, Tsh 1)** | 25 = 18 + 7 | 435 / 56 (12.9 %) | 85.1 % (NK 76.7, It 93.1) | ✓ — **anchor**; Lubunga "1 / 2** deaths, **En cours d'harmonisation"; Pawa CTE 5 escapes; Tchomia strike; Ituri 21 swab failures (24.7 %) |
| Mon 16 Nov | N-0186 | 11,504 | 5,630 | 72 (NK 36, It 30, HU 6) | 39 stated = 20 + 19; **cumulative +37** | 488 / 72 (14.8 %) | 81.6 % | cases ✓; deaths: Tshopo 35 → 33 (Lubunga 2 → 0, footnote dropped) — observed day inside +1 (72 / 37) |
| Tue 17 Nov | N-0187 | not published | | | | | | |

"Δ check" = the change in the cumulative equals the SitRep's stated 24-hour count, nationally and per province and zone
(script `arith.py` of the collection step; zone deltas sum to 442 for the week). Week 46 = 11,432 − 10,990 = **442** /
5,593 − 5,354 = **239**, the difference of two *observed* Sundays and exactly the sum of the seven stated daily counts. On
the seven days, 142 of the 239 stated deaths (**59 %**) were swab-positive community deaths and ~32 % of the stated cases
were post-mortem confirmations (31 % in week 45). Samples 3,963 (435–647/day, mean 566), positivity 9.3–12.9 %. The
day-of-week profile over weeks 41–46 (printed by the script) is Mon 0.153, Tue 0.136, Wed 0.149, Thu 0.133, Fri 0.140, Sat
0.122, Sun 0.167 for cases: Monday carries ~15 % of a week, so the observed 72 of 16 Nov reads as an above-level Monday (the
level it implies on the profile is ~471; the previous Mondays: 85, 78, 62, 74*, 52).

**The harmonisation.** Ituri cumulative deaths by SitRep: 3,613 (8 Nov) → 3,628 → 3,655 → 3,667 → 3,684 → 3,697 → 3,715 →
3,725 (15 Nov) → 3,738 (16 Nov); increments 15, 27, 12, 17, 13, 18, 10, 13 — each equal to the stated Ituri 24-hour deaths. The
"À ventiler" row prints **493 in every Tableau 2 from N-0178 to N-0186**, now footnoted "*décès confirmés survenus dans les
différents CTE de la province qui sont en cours de ventilation"; zone deaths + 493 = province deaths each day. National CFR
48.8–48.9 %. The words "harmonisation" / "correction" appear only in the Lubunga footnote and in a PoE paragraph on
travellers screened ("+900 … erreur de saisie"). INSP's weekly SE44 slide (CNC of 11 Nov) is on the reverted series.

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
| **2026-11-15 (wk46)** | **442** | **239** | **0.965** | **11,432** | **5,593** |

Weeks 30–37 are the corrected series from the previous runs' corrections registers; weeks 38–45 from the daily tables of the
earlier runs; week 46 is computed from the daily table above. The sd of the weekly log step over weeks 31–46 is **0.117**;
the last four steps are +0.04, −0.07, −0.03, −0.04. The published model's zone forecasts for the week to 13 Nov against the
realised 7–13 Nov: Beni 128 [66; 232] vs 57 (miss low), Mandima 57 [21; 123] vs 78, Bunia 46 [17; 106] vs 48 — the zone-level
projections keep missing in both directions, which remains the argument for forecasting the national aggregate.

### 2.3 Provincial structure

| province | cum 15 Nov (cases / deaths) | wk43 | wk44 | wk45 | **wk46** (daily 9–15 Nov) | wk46 deaths | CFR |
|---|---|---|---|---|---|---|---|
| Ituri | 7,881 / 3,725 (28/36 HZ) | 251 | 220 | 223 | **227** (30, 44, 37, 25, 40, 28, 23) | 112 | 47.3 % |
| Nord-Kivu | 2,889 / 1,601 (17/34) | 225 | 209 | 202 | **169** (17, 24, 41, 26, 7, 25, 29) | 113 | 55.4 % |
| Haut-Uélé | 526 / 225 (8/13) | 21 | 31 | 24 | **35** (5, 3, 5, 4, 13, 2, 3) | 11 | 42.8 % |
| Tshopo | 108 / 35 (7/23) | 10 | 9 | 6 | 10 (0, 0, 0, 2, 2, 5, 1) | 3 | 32.4 % (33 deaths from 16 Nov) |
| Bas-Uélé | 13 / 4 (4/11) | 0 | 0 | 0 | 0 | 0 | 30.8 % |
| Sud-Kivu | 3 / 1 | 0 | 0 | 0 | 0 | 0 | no case since 29 May |
| Sud-Ubangi | 2 / 1 | 0 | 0 | 0 | 0 | 0 | > 42 days |
| Nord-Ubangi | 10 / 1 (2/11) | 1 | 3 | 3 | **1** (Wapinda, 10 Nov) | 0 | CTE at 160 % occupancy (40 / 25 beds) |

68 of 178 health zones affected (Watsa added 11 Nov; "Aucune nouvelle zone" every other day). Week-46 zone deltas on the
cumulative basis (wk45 in brackets): **Beni 71** (103), **Mandima 65** (79), **Bunia 51** (35), **Mangala 31** (21), **Oicha 25**
(13), Mambasa 24 (30), Nizi 14 (12; a six-case household cluster at Matumadi), **Mutwanga 14** (35), Rwampara 13 (16), Katwa
12 (7), Lita 12 (8), Pawa 12 (10), Kalunguta 11 (12), **Watsa 9 (0, new)**, Mongbwalu 7 (10), Mabalako 7 (11), Vuhovi 7 (3),
Masereka 7 (5), Wamba 5 (4), Musienene 5 (2), Kabondo 5 (4), Butembo 4 (7), Isiro 4 (8), Boma-Mangbetu 3, Kyondo 3,
Makiso-Kisangani 3, Komanda 2 (0), Fataki 2, Kilo 2, Biena 2, Rungu 2, Nia-Nia 1 (2), Nyankunde 1, Lubero 1 (2), **Aru 1 (0)**,
Bafwasende 1 (0), Wapinda 1 (2), Tshopo 1, Kambala 1; **Tchomia 0 (0), Mahagi 0 (1), Ariwara 0, Yakoma 0 (1), Dakwa 0, Dungu 0,
Goma 0, Kayna 0, Alimbongo 0**, and every Bas-Uélé, Sud-Kivu and Sud-Ubangi zone 0. On 16 Nov alone Beni +11, Oicha +10,
Mutwanga +10, Mangala +10 (ten re-sample positives among the living). Beni + Mandima + Bunia = 42 % of the week (47 %); the
Nord-Kivu–Ituri border belt (Beni, Oicha, Mabalako, Mutwanga, Mandima, Mambasa, Komanda, Lita) = 220 = **50 %** (62 %). The
last two weeks' provincial mix (the descriptive hotspot read used in §6) is Ituri 50 %, Nord-Kivu 41 %, Haut-Uélé 7 %,
Tshopo 2 %, Nord-Ubangi < 1 %. The Nord-Kivu provincial coordination's ledger (2,791 / 1,691 at 7 Nov) runs ~70 cases and
~200 deaths above the INSP table (2,720 / 1,488 at 8 Nov); Mandima's civil-society ledger (627 / 445 at 15 Nov) runs 8 cases
*below* and **128 deaths above** INSP's 635 / 317 — the national series is the one forecast.

### 2.4 Operational indicators, week 46 (INSP N-0179…N-0186)

- **Laboratory**: 3,963 samples over the seven days (435–647/day), positivity 9.3–12.9 % nationally; Ituri 230–308
  samples/day, 8.3–25.6 % (25.6 % on 13 Nov); Nord-Kivu 250–311/day except **150 on 13 Nov** (4 % positivity on new samples,
  the 7-case day) and 165 on 16 Nov; Haut-Uélé 19–54/day with 3 of 13 labs reporting on 15–16 Nov; Tshopo MVE-buffer rupture
  and diesel pre-rupture (11 Nov); Ituri blood rupture (9 Nov); Nord-Ubangi's lab started on site (15 Nov); 15/15 Ituri labs
  working.
- **Alerts**: 2,390–4,726 notified/day (2,390 on 12 Nov with Nord-Kivu at 655; 2,755 on 15 Nov), 349–612 validated
  suspects, 162–306 transferred to CT/CTE; 70 Ituri suspects not investigated on 9 Nov, then 1, 3, 0; Haut-Uélé "ND" on 11,
  12 and 15 Nov.
- **Contacts**: 79.7 % (9 Nov) → 85.5 → 80.9 → 82.6 → 83.8 → 83.1 → **85.1 % (15 Nov; 30,243 of 35,559)** → 81.6 % (16 Nov);
  Nord-Kivu 76.7–82.8 % (**76.7 % at the anchor**, 15,892 under follow-up), Ituri 80.4–93.1 %, Haut-Uélé 81–92 %, Tshopo
  56–88 %, Nord-Ubangi 98–100 %, Bas-Uélé 0 contacts; WHO DG (11 Nov): > 1,000 contacts lost and 3 confirmed cases
  unaccounted for after Cantine-Aloya; Africa CDC (15 Nov): > 80 % of new cases outside contact lists; MSF (12 Nov): 9 % of
  its Ituri patients were listed contacts.
- **Community deaths**: swab-positive community deaths 19, 30, 28, 19, 14, 14, 18 (9–15 Nov) = 142 of 239 (59 %); 20 of 39 on
  16 Nov. Ituri EDS 59–81 % done per day with **18–25 % swab failures** (21 of 85 on 15 Nov), Bunia 13 of 28 postponed (9 Nov);
  Nord-Kivu 15–29 EDS postponed every day, two bodies buried unsecured at Musienene (15 Nov); **Tshopo 0 EDS on 9, 11, 12 and
  13 Nov** ("le pilier se dégrade"), 2 of 11 on 15 Nov; Bas-Uélé 0 EDS all week ("gap complet d'équipes EDS"); Sud-Ubangi one
  attempt failed. INSP SE44: line-list deaths "saisie récente incomplète".
- **Beds**: Nord-Kivu 482–604 hospitalised with **153–252 confirmed patients outside CTE/CT every day**; CTE occupancy 41 %
  (13 Nov), 35 % (14 Nov), **79 % (343 / 434; suspects 97 %) at the anchor**, 72 % on 16 Nov; Ituri 364–419 patients, occupancy
  36–40 %, 33–44 critical, low capacity at Nyankunde, Mambasa, Kilo, Lolwa, Mangala, Mandima and Biakato every day, 13–20
  Mandima patients unfed daily; Haut-Uélé 51–65 patients (36–40 %); Tshopo 5 → 18 (CTE Météo 50 %); Nord-Ubangi 160 % (40 / 25
  beds, 15 Nov). National "in isolation / CTE" 651 → 981 → 1,676 → 1,538 → 1,055 → 1,681 → 1,681 → 1,743 (not on one
  definition). Recoveries 2,990 → 3,142 (152 in the week).
- **Security / access**: PoC Avakubi (Nia-Nia) and PoC Butuhe (Nord-Kivu) closed all week; "menaces contre les prestataires
  sur l'axe Butembo et l'axe Bolébolé"; Tshopo "insécurité et menaces persistantes contre les équipes"; Mudzi Bala PoC
  (Bunia) crowd incidents 12 and 16 Nov; Mabitane health centre (Lolwa) burned and calls to burn the Bafwasende HGR
  (rumours "Ebola n'existe pas"); Kalunguta insecurity; escorts needed for EDS at Bundji, Masiani, Lusovovu (Beni).
  Escapes: 1 at Lolwa (12 Nov), the Rungu escapee re-placed (14 Nov), **5 from the Pawa CTE (15 Nov)**, 3 suspects refusing
  transfer to the Isiro CTE. Outside the SitReps: the second Cantine-Aloya attack (11 Nov), Kamahume / Mabalako (12 Nov),
  households fleeing Baswagha-Madiwe (from 14 Nov), the Durba / Nganya stoning (17 Nov), Lwemba's suspended care (16 Nov).
  No SitRep mentions the Cantine / Kelekele dispersal, the Beni CTE attack or the Butembo strike.
- **Workforce**: Kasenyi CTE strike every day 9–13 Nov, Tchomia strike (15 Nov), PoC strikes at Viadana, Base Yedi, Pont
  Shari, Bavamazuwa 2; N-0179: "salaires de septembre impayés (Ituri, Haut-Uélé), 3 mois de retard au Nord-Kivu"; N-0186:
  "retards généralisés de paiement des prestataires (Ituri, Nord-Kivu, Haut-Uélé et Bas-Uélé)"; Haut-Uélé routine EPI stopped
  by a public-agent strike (16 Nov); community actors unpaid at Musienene / Butembo; the **Butembo / Katwa / Musienene
  "grève sèche"** (12 Nov; full from 16 Nov) is absent from every SitRep while the three zones keep reporting and
  discharging. Health-worker infections: Haut-Uélé 59 cumulative; Nord-Kivu 25 infected / 9 investigated (16 Nov); Dr
  Élysée Nako died at Isiro (16 Nov).
- **Vaccination / trials**: Ituri Ervebo 3,368 (9 Nov) → 4,326 (16 Nov); **Nord-Kivu 3,352 vaccinated with 247 doses left of
  3,600 on 14–15 Nov ("besoin urgent de 10 000 doses")**, 3,637 by 16 Nov after 900 doses arrived at Butembo for the BRAVO
  study; Haut-Uélé 2,485 of 4,100 doses; Bas-Uélé 2,379 of a 13,202 target (121 doses expired); Tshopo 13,310 (89 %); Beni's
  rings "7/18 ouverts, déficits à Katwa, Beni, Kalunguta, Mabalako"; two BDBV-specific candidate vaccines due to join the
  trial (WHO DG, 17 Nov). **Nothing here bends the forecast**: ring sizes are small and efficacy against BDBV is unknown.

### 2.5 Response context, 9–18 Nov (what could move *reported* counts in the window)

- **Detection-suppressing** (argue for an artefact share in any dip and for lumpy catch-up later): the Butembo / Katwa /
  Musienene full stoppage from 16 Nov (sampling at the transit centres and admissions in the outbreak's second Nord-Kivu
  cluster); Lwemba's facilities suspended from 16 Nov; the Durba / Watsa team stoned out of Nganya; the Komanda–Yedi control
  points paralysed since 12 Nov; the Kasenyi and Tchomia strikes; Tshopo's EDS pillar at 0 on four days and Bas-Uélé's at 0
  all week; Ituri's 18–25 % swab failures; the Nord-Kivu 150-sample day; alerts at 2,390 on 12 Nov; Mabalako's activities
  still suspended; Pawa's five escapees; the Nord-Kivu vaccine stock at 247 doses. These hold `P_SHOCK` at 0.18.
- **Detection-raising**: the Durba / Watsa cluster (14 positives reported locally, 9 in the table); Mangala's re-sample
  positives (+10 on 16 Nov); the Nord-Kivu provincial ledger (~+70 cases / +200 deaths) and Mandima's ledger (+128 deaths)
  — any reconciliation is a step up; the > 1,000 lost contacts and 3 unaccounted confirmed cases of Cantine-Aloya
  surfacing as community deaths; the Ituri harmonisation if re-applied (deaths only; carried separately, §4.1 step 4b);
  paired SitRep releases. None imposes an ascertainment trend (§9.2).
- **Transmission-raising**: Beni's ~¾ nosocomial share (MSF) and 153–252 confirmed patients outside standardised
  structures; the Durba health-worker cluster in a gold-mining town with a hostile reception; Mandima's 34 living suspects
  with 8 transferred; Mambasa's 28-bed CTE overwhelmed; households fleeing Baswagha-Madiwe toward Beni / Butembo; the
  Butembo strike removing care; > 80 % of cases outside contact lists; Nord-Kivu follow-up at 76.7 %.
- **Transmission-lowering / neutral**: Beni 103 → 71, Mutwanga 35 → 14, Mandima 79 → 65, Mambasa 30 → 24; "halted" in
  Mongbwalu, Nyankunde, Nizi, Rwampara and Butembo and Bunia "halved" (joint statement; Radio Okapi: Bunia CTE 7 positives);
  Katwa and Butembo at 12 and 4; 15 zones silent ≥ 21 days; the published model's Rt 0.90–1.02 with Ituri P(R > 1) 38 % and
  Nord-Kivu 33 %; Uganda's and Rwanda's measures (no effect on DRC counts).

---

## 3. Corrections register and evaluation of the previous run (2026-11-11)

**No publication gap, one two-death seam.** Every SitRep N-0179…N-0186 exists. The previous anchor (10,990 / 5,354) is
confirmed unchanged by the N-0179 arithmetic (10,990 + 52 = 11,042) and by ECDC (11 Nov). Every published daily delta
179 → 185 reconciles nationally, per province and per zone. N-0185 booked two Lubunga (Tshopo) deaths "En cours
d'harmonisation" (a confirmed patient transferred from Lubunga died minutes after admission at the Kisangani CTE) and N-0186
withdrew them silently (Tshopo 35 → 33), so 16 Nov is +37 on the cumulative basis against 39 stated. The anchor is kept at
the printed 5,593 — the series the forecasts are scored on — and the withdrawal is absorbed by the observed Monday
(`DATA_NOTE_LUBUNGA`). The +314 harmonisation was not re-applied (§2.1).

**Scoring the 2026-11-11 forecast against week 46 (realised 442 / 239; anchor 11,432 / 5,593):**

| | forecast median | realised | ratio | 50 % band | 80 % band | 90 % band |
|---|---|---|---|---|---|---|
| +1 new cases | 443 | 442 | **0.998** | 393–499 (inside) | 365–558 | 329–598 (inside) |
| +1 new deaths | 228 | 239 | **1.048** | 200–263 (inside) | 187–317 | 165–505 (inside) |
| +1 cumulative cases | 11,433 | 11,432 | — | 11,383–11,489 (inside) | | 11,319–11,588 (inside) |
| +1 cumulative deaths | 5,582 | 5,593 | — | 5,554–5,617 (inside) | | 5,519–5,859 (inside) |
| turning point, cases +1 | continued 0.59 / peak 0.27 / reacc 0.14 | r = log(442 / 462.2) = −0.045 → `continued_trend` (plateau persists) | | | | |
| turning point, deaths +1 | continued 0.53 / peak 0.25 / reacc 0.22 | r = log(239 / 231.3) = +0.033 → `continued_trend` | | | | |
| death revision | P(landed by +1) 0.07 | did not land | | | | |
| spillover +1 | ANY imported 0.178, Uganda 0.132 | no neighbour reported a confirmed case by the cutoff | | | | |

The case call — a volatile plateau around ~460 with a near-zero drift and an observed low Monday — was realised for the
sixth week running and this time on the median (the no-change null's error was 16, the forecast's 1). The death call was
realised slightly low (the organic median 224 would have scored 1.07); the 5 % revision mass at ~540 did not land. The
published model's one-week-ahead for 7–13 Nov (577, 416–786) saw 438 (inside, low side); its frozen 7 Nov fit's 8–14 Nov
forecast (30 % 585–773) saw 456, bias +0.54; its new build (data to 14 Nov) forecasts 491 (347–686) for 15–21 Nov, 10 % above
this run's +1 median.

**What changes as a result** (§4.1): (i) the plateau regime and the level blend are kept; (ii) the growth-prior window grows
with the plateau (`TREND_WEEKS` 8 → 9: 475 … 442 → +0.005/week), the shrunk prior being +0.002; (iii) the long-run attractor
moves 0 → **−0.01/week** (`G_LONGRUN`): three sub-noise declines in a row, a published Rt now centred below 1 with only two of
eight provinces more likely growing than not, and the agencies' "halted / halved" reading of the old Ituri epicentres — set
against the Durba cluster, Bunia's and Mangala's rebounds, the strike removing care and a Monday at 72; (iv) the observed
Monday (72 / 37) enters the +1 week as data; (v) `P_SHOCK` stays 0.18; (vi) the **death-revision mixture is cut to 0.05 /
0.09 / 0.12 / 0.14** after sixteen reports on the old series, with its size sd widened (0.15 → 0.30) because a Mandima-type
(+128) or Nord-Kivu-type (+200) reconciliation is now as plausible a landing as the 314; (vii) Spillover lowers Uganda's
proximity multiplier 1.4 → 1.3 (belt share 7.9 % → 3.4 %), raises South Sudan's 1.0 → 1.2 and its destination share 0.08 →
0.09 for Watsa, lowers CAR's multiplier 1.4 → 1.3, retires the Nigeria chain, fades the Kasindi escapees (0.02 → 0.01) and
the Budaka absconder (0.01 → 0.005), and adds a Burundi exposure (0.005) for the Bujumbura death intercepted at Kavimvira
(the exposure machinery is generalised from Uganda-only to any neighbour); (viii) Underreporting nudges p_drc (0.58 → 0.57),
chain visibility (0.35 → 0.34), the alert cascade (0.46 → 0.45), death ascertainment (0.90 → 0.89) and community-death
capture (0.64 → 0.62) down; (ix) Late reporting raises the backlog shares 0.12 → 0.13 for the Butembo stoppage inside +1
and the Durba cluster.

### Track record at +1, weekly-new cases, now sixteen runs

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
| **wk46** | **442** | **443** | **1.00** |

Geometric-mean realised/forecast **0.971**, log-sd **0.172** (was 0.969 / 0.177; printed by the script from `TRACK_RECORD`).
The 90 % bands have contained 15/16 at +1 and the 50 % bands 12/16. The empirical log-sd implies a 90 % half-width of
1.645 × 0.172 = 0.28 in log space; this run's model-based +1 band is ×0.75–1.33 of the median (log half-width ≈ 0.29; one of
the seven days is observed), matched to the empirical error. Directionally, the no-change null has beaten eight of sixteen
calls; the six flat forecasts of the series (runs 10-07 to 11-11) are its six most accurate.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = 0.7 × 442 + 0.3 × 458 = **446.8** (`LEVEL_WEIGHTS = (0.7, 0.3)`); `level_deaths` = 0.7 × 239 +
   0.3 × 228 = 235.7. Judgment call: "now" is a blend rather than the latest week because the series' one-step noise (12 %)
   is larger than its drift; this week has no stoppage or unpublished day, so the blend and the latest week are close. The
   last three weeks' mean (457) sits above the blend, the last-eight-day run-rate (64.3/day = 450/week) on it, and Monday's
   72 implies ~471. The same weights apply to deaths.
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × OLS slope of log(weekly cases) over the last TREND_WEEKS = 9
   weeks` = 0.5 × (+0.0046) = **+0.002**. The script prints the slope for every window: 3-week −0.033, 4-week −0.045, 5-week
   −0.029, 6-week −0.014, 7-week −0.012, 8-week +0.010, **9-week +0.005**; the two-week end-point slope is −0.033. The rule
   written into the script: the trend window is the current regime, never shorter than the regime's lowest point plus its
   rebound — the regime began when the series left the 570–590 level in week 38, so the window is nine weeks and contains
   the week-39 trough, which is why the long window reads +0.5 %/week while every window of six weeks or less reads −1 to
   −4.5 %/week.
   - `SHRINK_TREND = 0.5`: the no-change null has beaten eight of sixteen directional calls.
   - `G0_SD = 0.13`: the sd of the weekly log step over weeks 31–46 is 0.117; the OLS slope averages nine weeks.
   - `PHI = 0.70`, **`G_LONGRUN = −0.01`** (was 0.0 since the 09-30 run). What earns a non-zero attractor now: (a) three
     consecutive declines (508 → 472 → 458 → 442), the last two without a stoppage artefact, cumulatively −13 % — just
     outside one sd of a three-step random walk (0.20); (b) the published model's Rt on data to 14 Nov is 0.90–1.02 (30 %),
     0.69–1.28 (90 %), growth −0.008 to +0.002/day, down from 1.00–1.13 a week earlier, with Ituri P(R > 1) 38 %, Nord-Kivu
     33 %, Beni 21 %, Mandima 19 %, Bunia 29 % and only Haut-Uélé (62 %) and Nord-Ubangi (72 %) more likely growing than
     not; (c) the joint WHO / Africa CDC / UN reading that rapid transmission has been "halted" in Mongbwalu, Nyankunde,
     Nizi, Rwampara and Butembo and that Bunia's new cases have "halved" (Bunia printed 51 after 35, though), INSP's SE44
     (−9.9 % week on week; line-list deaths −23 % over 21 days), Beni 103 → 71, Mutwanga 35 → 14, Mandima 79 → 65. What keeps
     it small: Haut-Uélé 24 → 35 with the Durba health-worker cluster, Mangala 21 → 31, Oicha 13 → 25, Bunia 35 → 51, Katwa
     7 → 12, Monday 16 Nov at 72 with Oicha / Mutwanga / Mangala +10 each, > 80 % of new cases outside contact lists, > 1,000
     contacts lost, the Butembo strike removing care rather than only detection, Nord-Kivu beds at 72–79 % with 153–252
     confirmed patients outside CTE/CT, and the model's own case stream still biased high (+0.42 pooled; its 491 for 15–21
     Nov is 10 % above this run's +1 median). −0.01/week with PHI 0.7 moves the central path −2 % by +4 — the direction of
     the long run is earned at the margin, not more.
   - `G_INNOV_SD = 0.10`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic median path is g = −0.001, −0.004, −0.006, −0.007 → cumulative factors 0.999, 0.995, 0.989, 0.982 →
   446, 444, 442, 439 expected cases on a full week; the simulated medians (448, 443, 441, 438) sit *above* it at +1 because
   the observed Monday (72) is an above-profile day (step 3) and ~0.5 % below it thereafter because the negative-binomial
   and shock mixtures are right-skewed around the mean.
3. **Observation noise and the observed Monday.** Reported weekly counts are negative-binomial around the path mean with
   `NB_SIZE_CASES = 80` (CV ≈ 0.11 at 450/week; daily counts ranged 52–83 this week and 41–76 last week) and a
   **reporting-shock mixture**: with probability `P_SHOCK = 0.18` (unchanged) a week's reported count is multiplied by
   `exp(N(0, SHOCK_SD = 0.22))` — the 22 Jul WHO batch, the 22 Aug incomplete day, the 26 Sep Mandima dump, the unpublished
   3 Oct and 2 Nov days, the 40 / 97 pair of 17–18 Oct, the −1 seam of 12 Oct, the −10 Beni revision of 21 Oct, the 88 / 96
   pair of 24–25 Oct, the +3 silent Yakoma entry of 28 Oct, the 30–31 Oct death harmonisation / reversion, the 41 of 7 Nov,
   the Nord-Kivu 7 of 13 Nov and the Lubunga +2 / −2 of 15–16 Nov are the precedents, and the +1/+2 windows carry the named
   one-off events of §2.5 (the Butembo / Katwa / Musienene stoppage, Lwemba, Durba / Nganya, Komanda–Yedi, Kasenyi,
   Tchomia, Tshopo's and Bas-Uélé's EDS, Mabalako on the suppressing side; the Durba cluster, Mangala's re-samples, the
   provincial and Mandima ledgers, the lost contacts surfacing on the other). The shock is symmetric: the suppressing and
   raising events are of similar size and neither is certain. **The +1 week is partly observed**: Monday 16 Nov printed 72
   cases / 37 deaths on the cumulative basis (N-0186), so on every path `new_+1 = 72 + NB(λ_+1 × 0.847, 80 × 0.847)` where
   0.847 is the Tue–Sun share of a week from the day-of-week profile of weeks 41–46 (`dow_profile`, Monday share 0.153);
   deaths likewise with the death profile (Monday 0.149, remaining 0.851). This is why the +1 median (448) sits slightly
   above the level: 72 is an above-profile Monday (the level implies ~68), and the six remaining days are simulated at the
   level. The +1 band (×0.75–1.33) is as narrow as last week's because one seventh of the week is data.
4. **Deaths.** (a) Organic: reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`,
   negative-binomial with `NB_SIZE_DEATHS = 50`, where `dcr` is logit-normal around `DCR_MEAN = 0.523` (the last four weeks'
   deaths divided by the same lagged mix: 0.570, 0.493, 0.493, **0.534**) with `DCR_SD_LOGIT = 0.15` and no drift
   (`DCR_DRIFT_PER_WEEK = 0`). `DCR_LAG_WEIGHT = 0.35` because roughly a third of a week's confirmed deaths are deaths in care
   of cases confirmed earlier (community deaths, 59 % of the total this week, are confirmed and counted as cases on the
   same day). No drift: the ratio (0.53) is inside the range of the last four; Nord-Kivu (CFR 55.4 %) at 38 % of cases and
   the community share at 59 % pull it a little down, the CTE-death count (97, 22 on 14 Nov) up. The organic +1 death
   median is **233** (37 observed on the Monday plus the simulated remainder).
   (b) **Revision mixture** (`DEATH_REVISION_P_CUM = (0.05, 0.09, 0.12, 0.14)`, `DEATH_REVISION_SIZE = 314`,
   `DEATH_REVISION_SIZE_SD_LOG = 0.30`): on each path a reconciliation step enters the INSP cumulative death series in at
   most one horizon week, with cumulative probability 0.05 by the end of +1, 0.09 by +2, 0.12 by +3, 0.14 by +4 (a hazard
   0.05, 0.04, 0.03, 0.02), landing in that week's reported new deaths; its size is 314 × exp(N(0, 0.30)), i.e. a central 90 %
   range of ~190–510 that covers the Mandima-type (+128) and Nord-Kivu-type (+200) provincial gaps as well as the Ituri
   314. Cases are untouched. What changed since last run's 0.07 → 0.21: the +1 hazard of 0.07 did not realise; sixteen
   reports (1–16 Nov) are on the old series with the 493 untouched and now footnoted "en cours de ventilation"; INSP's SE44
   product is on the reverted series; ECDC's note is unchanged. What keeps it above zero: the footnote says the exercise is
   live, the Lubunga +2 / −2 shows deaths being booked and withdrawn at small scale, and two provincial ledgers of comparable
   size are open. The script prints the realised share: the revision landed on 0.143 of paths (0.052 / 0.093 / 0.123 /
   0.143 by +1…+4).
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution, i.e. the bounds of
the central q % interval; `median` is the 0.5 quantile. Counts are rounded to integers after quantile extraction and the
ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 | 337 | 399 | **448** | 502 | 598 |
| cases | new | +2 | 273 | 363 | **443** | 538 | 716 |
| cases | new | +3 | 232 | 339 | **441** | 569 | 829 |
| cases | new | +4 | 199 | 318 | **438** | 600 | 955 |
| cases | cumulative | +1 | 11,769 | 11,831 | **11,880** | 11,934 | 12,030 |
| cases | cumulative | +2 | 12,076 | 12,213 | **12,327** | 12,460 | 12,696 |
| cases | cumulative | +3 | 12,336 | 12,570 | **12,774** | 13,020 | 13,475 |
| cases | cumulative | +4 | 12,559 | 12,904 | **13,218** | 13,610 | 14,383 |
| deaths | new | +1 | 173 | 208 | **236** | 270 | 423 |
| deaths | new | +2 | 145 | 192 | **234** | 287 | 430 |
| deaths | new | +3 | 123 | 179 | **233** | 303 | 469 |
| deaths | new | +4 | 106 | 168 | **230** | 317 | 516 |
| deaths | cumulative | +1 | 5,766 | 5,801 | **5,829** | 5,863 | 6,016 |
| deaths | cumulative | +2 | 5,941 | 6,010 | **6,071** | 6,152 | 6,386 |
| deaths | cumulative | +3 | 6,092 | 6,211 | **6,320** | 6,465 | 6,744 |
| deaths | cumulative | +4 | 6,224 | 6,402 | **6,568** | 6,780 | 7,163 |

(The CSV carries all nineteen quantile columns; the five shown are the ones a reader checks first. The organic death
quantiles, printed by the script, are 173 / 233 / 316 at +1 and 105 / 228 / 484 at +4 for q05 / q50 / q95.)

**Why this path.** Nine weeks of oscillation between 383 and 508 around a mean of ~464, the last three steps −7 %, −3 % and
−4 % after three +4.5 % steps, all within one noise sd of each other; a clean data week with no stoppage day; positivity
9–13 % on ~566 samples/day; a published Rt of 0.90–1.02 with two of eight provinces more likely growing; the agencies'
"halted / halved" reading of Mongbwalu, Nyankunde, Nizi, Rwampara, Butembo and Bunia against Bunia's own 35 → 51, Mangala's
21 → 31, Oicha's 13 → 25 and a new health-worker cluster at Durba; Beni off its record but with ¾ of its patients infected in
health facilities and 153–252 confirmed patients outside standardised structures; "still not under control" (Africa CDC)
against "transmission interrompue dans de nombreux premiers épicentres" (actualite.cd) — which this run treats as a plateau
with a slight downward lean whose engine keeps rotating (Beni–Mandima–Mutwanga last week; Bunia–Mangala–Oicha–Watsa this
week). The four-week increment median is **1,786** cases (90 % 1,127–2,951) against the flat-at-447 null of 1,791 (with the
observed Monday) and the previous run's 1,851.

**Interval width across horizons.** The 90 % band on new cases is ×0.75–1.33 of the median at +1 and ×0.45–2.18 at +4:
the growth-rate random walk compounds (the sd of the cumulative log-growth grows roughly as √k × 0.10 on top of the g₀
uncertainty of 0.13), while the observation-noise share of the width is roughly constant; the +1 band is narrow because one
day of the week is observed. For cumulative counts the *relative* width narrows with the anchor in the denominator
(11,769–12,030 at +1 is ±1.1 %; 12,559–14,383 at +4 is ±6.9 %) even as the absolute width grows, because the anchor is
observed. **Deaths are wider and right-heavy, but less so than last week**: the organic band is ×0.74–1.36 at +1 (smaller NB
size, ratio uncertainty), and the revision mixture puts a second, now broader mode ~190–510 above it carrying 5 % of the mass
at +1 (the hi80 → hi90 step 315 → 423 in the CSV is where the mixture's upper mode begins) and 14 % by +4 (where, spread
over four landing weeks and a wider size, it widens the band rather than splitting it: 106–516 for +4 new deaths,
6,224–7,163 cumulative). The case bands are near-symmetric in log space; no skew is imposed beyond the mixtures' own.

**Reported death-to-case relationship.** On the organic path the implied cumulative CFR stays at 48.9–49.0 % (the weekly
ratio 0.523 against the cumulative 48.9 %); with the revision mass the +4 cumulative medians give 6,568 / 13,218 = **49.7 %**,
i.e. the median path carries about a quarter of a 314-sized step's 1.4-point CFR effect. The ratio path is held flat inside
the observed range 0.49–0.57 of the last four weeks.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases**: 475 → 383 → 487 → 463 → 486 → 508 → 472 → 458 → 442; log steps −0.22, +0.24, −0.05, +0.05, +0.04, −0.07,
  −0.03, −0.04; nine-week OLS slope **+0.005/week** (eight-week +0.010, seven-week −0.012, six-week −0.014, five-week −0.029,
  four-week −0.045, three-week −0.033); the published model's Rt at 14 Nov is 0.90–1.02 (30 % CrI; 90 % 0.69–1.28), growth
  −0.008 to +0.002/day (30 %), Ituri P(R > 1) 38 %, Nord-Kivu 33 %, Haut-Uélé 62 %; INSP SE44: −9.9 % week on week; WHO DG:
  "400 to 500 new cases every week". The doubling time on the nine-week slope is ~150 weeks, the halving time on the
  three-week slope ~21 weeks — neither is a trend that three sub-noise steps establish, and the −13 % over three weeks sits
  just outside one sd of a three-step random walk (0.20). Positivity 9–13 % on ~566 samples/day, alerts 2,400–4,700/day,
  validated suspects 350–610/day. **Current regime: plateau** — volatile, 383–640 for sixteen weeks; the last three steps are
  small and negative, each within a noise sd; the −0.01 attractor in Numbers is the arithmetic expression of the lean.
  Nord-Kivu's engine has moved from Beni + Mutwanga + Kalunguta to Beni + Oicha + Katwa; Ituri's from Mandima + Mambasa to
  Bunia + Mangala; Haut-Uélé has a new focus at Watsa.
- **New deaths**: 222 → 192 → 224 → 233 → 221 → 285 → 239 → 228 → 239; log steps −0.15, +0.15, +0.04, −0.05, +0.25, −0.18,
  −0.05, +0.05; nine-week OLS slope +0.019/week (the week-43 spike reverted and the series settled at ~0.5 of cases); the
  death series lags cases by roughly a week and is noisier (daily 25–46 this week); the ratio 0.53. **Current regime:
  plateau** — with a pending reconciliation step in the *reported* series now at 5–14 % (§4.1 step 4b) that, if it lands, is
  read by the classifier as a reacceleration of reported deaths in that week and as an excursion thereafter.

`TP_CURRENT_REGIME = "plateau"` for both metrics.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 simulated paths of the *new* reported series (never the cumulative) and
assigns the path at each horizon to exactly one regime by the **net log change at the end of +k relative to now**,
`r_k = log(new_+k / level_now)` with `level_now` = 446.8 (cases) / 235.7 (deaths):

| regime | rule (plateau regime) | reading |
|---|---|---|
| `reacceleration` | `r_k > +TP_PLATEAU_BAND` (= +0.15, i.e. > 519 cases / > 274 deaths) | net upward: the week ends materially above today's level |
| `peak_decline` | `r_k < −0.15` (< 385 cases / < 203 deaths) | net downward: the plateau breaks into a decline |
| `plateau` | `|r_k| ≤ 0.15` **and** an intermediate week left ±`TP_EXCURSION_BAND` (= ±0.30, i.e. < 331 or > 603 cases; < 175 or > 318 deaths) | up-then-down / down-then-up: a substantial excursion that nets to zero |
| `continued_trend` | `|r_k| ≤ 0.15` with no such excursion | the plateau simply persists |

`any_substantial_change = reacceleration + plateau + peak_decline`; `continued_trend = 1 − any_substantial_change`.
Components are rounded to two decimals first and the aggregates are formed from the rounded components, so the identities
hold exactly in the CSV. `TP_PLATEAU_BAND = 0.15` is tied, as in every previous run, to the reported series' own one-step
noise (sd of the weekly log step 0.117); `TP_EXCURSION_BAND = 0.30` is two noise sds. At +1 there is no intermediate week, so
`plateau` is 0 by construction and every inside-band path is `continued_trend`. Probabilities are point-in-time (the
classification is re-done at each horizon), so they need not be monotone in k.

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.63 | 0.37 | 0.00 | 0.18 | 0.19 |
| cases | +2 | 0.38 | 0.62 | 0.02 | 0.31 | 0.29 |
| cases | +3 | 0.26 | 0.74 | 0.05 | 0.36 | 0.33 |
| cases | +4 | 0.18 | 0.82 | 0.07 | 0.39 | 0.36 |
| deaths | +1 | 0.56 | 0.44 | 0.00 | 0.21 | 0.23 |
| deaths | +2 | 0.34 | 0.66 | 0.05 | 0.31 | 0.30 |
| deaths | +3 | 0.20 | 0.80 | 0.10 | 0.36 | 0.34 |
| deaths | +4 | 0.13 | 0.87 | 0.12 | 0.39 | 0.36 |

**Reading.** At +1 the median case path (448) sits on the level (446.8; r = +0.003), inside the ±15 % band (385–519), which
holds 0.63 of the paths; the tails are near-symmetric, **0.18 down against 0.19 up**, because Monday's 72 is observed on the
high side of the profile: with one seventh of the week known to be slightly high, the downward and upward exits balance
(last week 0.27 / 0.14 with an observed low Monday). From +2 the observed day no longer binds and the −0.01 attractor shows:
the downward tail leads the upward one by 0.02–0.03 at every horizon (0.31 / 0.29, 0.36 / 0.33, 0.39 / 0.36), the small
surplus being the attractor net of the right skew of the mixtures; by +4 the compounding random walk has carried 0.75 of the
paths out of the band in one direction or the other, `plateau` (excursion-and-return) reaches 0.07, and `continued_trend`
falls to 0.18 — the arithmetic statement that a nine-week-old plateau in a series with 12 % weekly noise is not expected to
still look like one four weeks on. One more week of this series is read as even between breaking down (the Butembo
stoppage, Lwemba, Durba's hostile reception, Beni and Mutwanga off their records, the old Ituri epicentres halted) and
breaking up (the Durba cluster entering the table, Bunia / Mangala / Oicha compounding, Monday's 72, the lost contacts
surfacing, the provincial backlogs entering), and from +2 as leaning slightly down.
**Deaths** at +1: 0.56 / 0.21 / 0.23 — the organic distribution alone (median 233 against a level of 235.7, r = −0.01; 37
observed on the Monday) gives 0.21 `peak_decline` and ~0.18 `reacceleration`; the revision mixture moves 0.05 of the paths
at +1 into `reacceleration` (a +314 step takes a 233 week to ~550, r = +0.85), net 0.23 / 0.21 / 0.56. At +2…+4 the paths on
which the revision has landed and passed are classified `plateau` (an excursion beyond ±0.30 that nets back inside the band)
— the death `plateau` component (0.05–0.12) exceeds the case one (0.02–0.07) for this reason — while the paths on which it
lands in that week join `reacceleration` (0.30 → 0.36 against the cases' 0.29 → 0.36); `continued_trend` for deaths is 0.13 at
+4. The regimes are defined on the reported series, so this is the correct reading of a reporting artefact the series may
still be carrying; the organic death dynamics are the same plateau as the cases.

**Against last run**: `any_substantial_change` for cases moves 0.41/0.64/0.75/0.83 → **0.37/0.62/0.74/0.82** (the observed
high Monday narrows +1 further; the rest unchanged within rounding, with the tails now leaning down instead of balanced);
for deaths 0.47/0.69/0.82/0.89 → **0.44/0.66/0.80/0.87**, the difference being the revision mixture cut from 0.07 → 0.21 to
0.05 → 0.14.

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every Numbers path, a weekly importation hazard per neighbour and integrates it:

- **Base rate** `base = (SPILL_PRIOR_EVENTS + SPILL_OBS_EVENTS) / (SPILL_PRIOR_CASES + SPILL_OBS_CASES)` = (2 + 1.9) /
  (3,470 + 9,130) = **3.10 × 10⁻⁴ export events per DRC confirmed case** (was 3.21 × 10⁻⁴) — a Gamma-Poisson posterior mean.
  Prior: the Kivu 2018–20 outbreak produced two export events to Uganda in 3,470 cases. Likelihood: this outbreak has produced
  **1.9 weighted events** (unchanged: the Kenyan index 1.0, the Nigerian case 0.5, the Mutwanga patient who died in Uganda 0.4;
  nothing new on any of them this week) over the ~9,130 confirmed cases since Uganda's last import (16 Jul; cumulative ~2,300
  then → 11,432 now). No new export event occurred 9–18 Nov: ECDC (11, 12, 13, 16 Nov) and US CDC (17 Nov) list the same
  countries; the WHO DG (17 Nov) named none; Kenya released its last contacts on 11 Nov and Nigeria its last 62 on 13 Nov;
  South Sudan's Morobo case was yellow fever and its Yei alert has no published result; Burundi's three suspects were
  negative; Uganda's minister (13 Nov): "no current suspected cases". Uganda's own May–July episode (15 imported + 5 locally
  acquired confirmed cases, outbreak over 27 Aug) is *not* counted in the likelihood because it was concurrent with the DRC
  declaration; it is what defines Uganda's destination share and onward-transmission probability.
- **Current weekly hazard** `H_i,now = base × level_cases × SPILL_DEST_SHARE_i × SPILL_PROXIMITY_i`, so Uganda's is
  3.10e-4 × 446.8 × 0.55 × 1.3 = **0.099/week** (a 33 % four-week cumulative probability on a flat DRC path before the
  realised exposures; last run 0.114/week). On each path the hazard scales with the simulated national weekly cases (`new_c /
  level_cases`); the provincial mix is held at its current value (the descriptive border shares from `BORDER_PROVINCES` are
  Uganda 0.64, Rwanda 0.14, South Sudan 0.10, Tanzania 0.03, Zambia 0.02, Burundi 0.02, Angola 0.02, CAR 0.01, RoC 0.002).
- **Border-belt proximity multiplier** (`SPILL_PROXIMITY`; 1.0 unless named). The hazard is proportional to *national*
  weekly cases, so a change in *where* the cases are relative to a border is invisible to it; this factor carries what changed
  inside the national count. The script computes the border belt's share of national incidence from `BORDER_BELT_WEEKLY`:
  Uganda's belt (Mutwanga, Aru, Mahagi, Ariwara, Tchomia) fell from **7.9 % of national incidence in week 45 to 3.4 % in week
  46** (Mutwanga 35 → 14, Aru 0 → 1, Mahagi 1 → 0; Ariwara, Tchomia 0); South Sudan's (Aru, Dungu, Watsa) rose 0 → **2.3 %**
  (Watsa 9, Aru 1); CAR's (Wapinda, Dakwa, Yakoma, Bosobolo) fell 0.7 % → 0.2 % (Wapinda 1, Yakoma 0). The multipliers are
  **Uganda 1.3 (was 1.4), South Sudan 1.2 (was 1.0), CAR 1.3 (was 1.4)**. Uganda falls with its belt but not to 1.0: Mutwanga
  printed +10 on 16 Nov, Kasindi commune alone carries 60 confirmed since 14 September (national coordination visit, 16 Nov),
  Bulongo 6 / 1, and the two Kasindi escapees of 30 Oct are still unaccounted for; against it the border "will remain
  closed", Katuna's joint drill and Ugandan screening at Bunagana (ten Congolese arrested for bypassing it). South Sudan
  rises because Watsa is a new zone with a health-worker cluster at Durba, ~150 km from the Aba / Faradje crossings, and
  Haut-Uélé rose 24 → 35. CAR eases with a one-case week in Nord-Ubangi but stays above 1 for the overfull Wapinda CTE and
  the ministry's "menace de plus en plus croissante".
- **Destination shares** (`SPILL_DEST_SHARE`, sum to 1 over the nine neighbours plus "other"):

| destination | share (was) | rests on |
|---|---|---|
| Uganda | 0.55 (0.55) | the only neighbour with realised precedent (2019 ×2; 2026 ×15 imports) and the staging country of both October exports; Kasindi 60 confirmed since 14 Sep, Mutwanga 125 cumulative with +10 on 16 Nov, Bulongo 6, two escapees unaccounted for, Kasese's 54 km porous border (UNICEF, 17 Nov) with 13 informal crossings; shaded by the closed border (Ayume 13 Nov, Nebbi 14 Nov), Bunagana arrests, the Katuna drill, and the fact that both October exports were *confirmed* outside the neighbour set; Aru 1, Mahagi and Tchomia 0 |
| other | 0.10 (0.11) | Kenya-type and Nigeria-type air exports and medevacs; both chains closed this week |
| South Sudan | 0.09 (0.08) | Watsa / Durba new cluster, Haut-Uélé 24 → 35, Aru 1; WHO AFRO: importation risk 99 %, readiness 72.5 %; six embassies' joint concern (12 Nov); Africa CDC "major concern"; a Yei alert without a published result; 76 alerts to 30 Oct all negative or discarded |
| Central African Republic | 0.09 (0.09) | Nord-Ubangi 9 → 10 (Wapinda 6, Yakoma 4), CTE at 160 % occupancy, the Wapinda escapee at large; CAR's ministry: threat "de plus en plus croissante", Yakoma facing Ouango-Gambo; Africa CDC "major concern"; Yakoma 0 in the week |
| Rwanda | 0.06 (0.06) | Goma–Gisenyi very high volume but restricted (screening at land PoE and Kigali airport; Katuna / Gatuna joint drill 10–12 Nov); Goma no case since 10 Oct; Kayna, Alimbongo 0, Lubero 1; Sud-Kivu silent |
| Republic of the Congo | 0.04 (0.04) | Ubangi river corridor from Nord-Ubangi and Sud-Ubangi (> 42 days); 12 Nov expert briefing found gaps |
| Burundi | 0.03 (0.03) | Sud-Kivu silent since 29 May; three suspects negative; six clandestine lake entry points; the Bujumbura death's body intercepted at Kavimvira (carried as an exposure) |
| Tanzania | 0.02 (0.02) | Priority 2; nothing after 30 Oct |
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
- **Realised exposures** (`EXPOSURES`, generalised this run from Uganda-only to a dict keyed by neighbour; independent of
  the DRC path; a neighbour-confirmed secondary case counts for `imported_case` — any origin — as well as `local_transmission`):
  - **Nigeria chain / possible Ugandan acquisition**: **retired** (0.01 → 0): Nigeria's 62 contacts all cleared 13 Nov, the
    patient discharged in Switzerland 11 Nov, six weeks of Ugandan silence.
  - **Kasindi escapees of 30 Oct**: a third week without any report of recapture or crossing: import 0.02 → **0.01** (0.50,
    0.85, 1.00, 1.00); local 0.015 → **0.01** (0.35, 0.70, 0.95, 1.00).
  - **Budaka absconder**: no follow-up in two weeks: 0.01 → **0.005** (0.70, 1.00, 1.00, 1.00).
  - **Burundi (new)**: INSP N-0182 (Sud-Kivu PoE): the body of a man who died in Bujumbura on 5 Nov was routed to Goma via
    Uvira (Kavimvira) on 10 Nov and intercepted; no test result found: P(a confirmed case attributed to Burundi) **0.005**,
    front-loaded (0.80, 1.00, 1.00, 1.00).

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.111 / 0.206 / 0.288 / 0.358 | 0.015 / 0.051 / 0.083 / 0.110 |
| Central African Republic | 0.016 / 0.033 / 0.049 / 0.066 | 0.003 / 0.010 / 0.017 / 0.025 |
| South Sudan | 0.015 / 0.030 / 0.045 / 0.061 | 0.002 / 0.009 / 0.016 / 0.023 |
| Rwanda | 0.008 / 0.017 / 0.025 / 0.034 | 0.001 / 0.003 / 0.005 / 0.007 |
| Burundi | 0.008 / 0.013 / 0.018 / 0.022 | 0.001 / 0.002 / 0.004 / 0.006 |
| Republic of the Congo | 0.006 / 0.011 / 0.017 / 0.023 | 0.001 / 0.003 / 0.005 / 0.008 |
| Tanzania | 0.003 / 0.006 / 0.009 / 0.012 | 0.000 / 0.001 / 0.002 / 0.003 |
| Zambia | 0.001 / 0.003 / 0.004 / 0.006 | 0.000 / 0.001 / 0.001 / 0.002 |
| Angola | 0.001 / 0.003 / 0.004 / 0.006 | 0.000 / 0.001 / 0.001 / 0.002 |
| **ANY_NEIGHBOUR** | **0.162 / 0.293 / 0.400 / 0.487** | **0.023 / 0.079 / 0.129 / 0.174** |

**How the DRC trajectory enters each neighbour's number.** Every hazard is proportional to the simulated national weekly
cases on that path, so the slightly declining central path (−2 % by +4) leaves the four-week cumulative hazard a little
below its current-level value, the observed high Monday raises the +1 hazard by the same 0.3 % it raises the +1 case
median, and the `reacceleration` tail (0.19–0.36 of paths) is where most of the importation mass sits; the `peak_decline`
tail lowers it. Uganda is driven by Nord-Kivu + Ituri (Beni, Oicha, Mabalako; Mutwanga / Kasindi at the crossing, 3.4 % of
national incidence this week after 7.9 %; Aru 1, Mahagi and Tchomia 0), Rwanda by southern Nord-Kivu (Kayna and Alimbongo
silent, Lubero 1) and Sud-Kivu (silent), South Sudan by Haut-Uélé (Watsa 9, Pawa 12, Wamba 5, Isiro 4) and northern Ituri
(Aru 1), CAR and RoC by Nord-Ubangi's two zones (1 case in the week), Bas-Uélé and Sud-Ubangi (silent). Uganda's numbers
decompose as: base hazard 0.099/week (0.099 at +1 → 0.32 at +4 on the central path with the observed Monday) ⊕ 30 Oct
escapees import 0.005 → 0.01 ⊕ their local 0.0035 → 0.01 ⊕ Budaka 0.0035 → 0.005.

**What moved versus last run.** Uganda's `imported_case` falls (0.132 → **0.111** at +1; 0.418 → **0.358** at +4): the lower
base rate (more cases, no new event), the lower level, the −2 % lean and the lower proximity multiplier (belt share 7.9 % →
3.4 %) take ~13 % off the base hazard, and the retired Nigeria chain and faded Kasindi / Budaka exposures take ~0.02 off the
four-week total. `ANY_NEIGHBOUR` imported_case at +4 is 0.487 (last run 0.535); South Sudan 0.049 → **0.061** (share 0.08 →
0.09 and multiplier 1.0 → 1.2 for Watsa); CAR 0.076 → **0.066** (multiplier 1.4 → 1.3, lower level); Burundi 0.019 → 0.022 (the
Kavimvira exposure); every other neighbour is within ±0.003 of last run. **Drivers not assessed**: whether the two Kasindi
escapees, the Wapinda escapee or the Budaka absconder have been found (no report by the cutoff); the Bujumbura body's test
result; the Yei alert's result; whether the Durba cluster has links across the Aba / Faradje border (Kibali's workforce is
regional); whether the Baswagha-Madiwe displacement reached Kasindi or Ntoroko; Uganda-side alert or contact counts (none
published); IOM flow monitoring for the three borders in November; any CAR, Rwandan, Congolese, Zambian or Angolan
November surveillance count (none found); whether Bulongo and Lubiriha actually opened.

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
| epiforecasts `p_drc_national` (confirmed-pipeline ascertainment) | 0.57 (was 0.58) | 0.50 | 30 % CrI 0.512–0.624, 90 % 0.369–0.815; cumulative infections 16,144–34,406 (90 %), 30 % 20,992–25,196 against 11,376 confirmed (build 17 Nov, data cut 14 Nov) |
| epiforecasts onset-triangle ascertainment | 0.40 (unchanged) | 0.50 (was 0.55) | "median modelled onset ascertainment" 30 % 0.364–0.439 (same build; the onset fit now converges, R-hat 1.046, so the sd is tightened) |
| MoH "confirmed = one third of all cases" | 0.35 | 0.60 | AP, 13 Oct; no newer statement |
| chain visibility | 0.34 (was 0.35) | 0.60 | Africa CDC DG (15 Nov): "over 80 % of new cases emerge outside contact lists" (benchmark ≥ 95 %); MSF (12 Nov): 9 % of its Ituri patients were listed contacts, ¾ of Beni's patients infected in a facility; WHO DG: > 1,000 contacts lost, 3 confirmed cases unaccounted for; follow-up recovered to 85.1 % nationally but Nord-Kivu 76.7 %, Tshopo 56–88 %, Bas-Uélé 0 contacts; 59 % of the week's stated deaths swab-positive community deaths and ~32 % of stated cases post-mortem confirmations |
| alert cascade | 0.45 (was 0.46) | 0.50 | INSP SE41: 61.2 % of validated alerts tested × ~0.75 share of true cases that raise an alert; week 46: the Butembo / Katwa / Musienene stoppage (full from 16 Nov), Lwemba suspended from 16 Nov, the Durba cluster (14 locally reported, 9 in the table; team stoned out), Mandima's 34 living suspects with 8 transferred, 70 Ituri suspects not investigated on 9 Nov, alerts 2,390 on 12 Nov, the Nord-Kivu 150-sample day, Tshopo EDS 0 on four days, Bas-Uélé 0, Mabalako suspended, Komanda–Yedi paralysed; counter-signals: ~566 samples/day, contacts 85.1 %, 15/15 Ituri labs working, Nord-Ubangi's lab on site |
| CFR coherence | 0.60 (unchanged) | 0.50 | observed confirmed CFR 48.9 %, delay-corrected 47.7 % (44.3–51.3), structural 52.6 % (40.6–64.7), vs the HCW cohort 28 % (Uganda-run units 15–18 %) and historical BDBV 30–50 %; given death reporting ~0.8, a true CFR of 35–45 % implies rr_c ≈ 0.6–0.75 |

**Deaths** (`UR_SIGNALS_DEATHS`):

| signal | implied rr | logit sd | rests on |
|---|---|---|---|
| epiforecasts `death_ascertainment` | 0.89 (was 0.90) | 0.45 | 30 % 0.876–0.912, 90 % 0.791–0.953 (build 17 Nov, data cut 14 Nov, fitted on the un-harmonised series) |
| community-death capture | 0.62 (was 0.64) | 0.50 | WHO DG / joint statement: two-thirds of confirmed deaths outside treatment centres; 142 of the week's 239 stated deaths swab-positive community deaths; Ituri EDS 59–81 % done with 18–25 % swab failures (21 of 85 on 15 Nov); Nord-Kivu 15–29 EDS postponed daily, two unsecured burials at Musienene; **Tshopo 0 EDS on four days**, Bas-Uélé 0 all week; **Mandima's civil-society ledger 445 deaths vs INSP 317** (CFR 70.9 % vs 49.9 %); the Nord-Kivu provincial ledger 1,691 (7 Nov) vs INSP 1,488 (8 Nov); INSP SE44: line-list deaths "saisie récente incomplète"; UNICEF: 72 % of confirmed under-fives died; an unswabbed or un-alerted community death is never counted (DRC reports zero probable deaths) |
| CFR coherence | 0.68 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ≈ 0.5 and true CFR 35–45 % |

Signals that could **not** be assessed: any serosurvey; health-service utilisation after June; the share of suspected cases
never tested after the SE41 window; deaths still pending among recent cases (handled by the lag mix in Numbers, not here);
the composition of the Nord-Kivu provincial surplus and of Mandima's 128-death gap (probable deaths counted locally,
confirmed deaths awaiting national entry, or double counts) and of the 493 unallocated Ituri CTE deaths; the fate of the
~180 dispersed Kelekele patients and the > 1,000 lost contacts; the Durba cluster's test status beyond the 9 tabulated;
Nord-Ubangi's laboratory line.

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.305 | 0.396 | **0.464** | 0.532 | 0.630 |
| cases | underreporting_rate | 0.370 | 0.468 | **0.536** | 0.604 | 0.695 |
| cases | underreporting_factor | 1.59 | 1.88 | **2.16** | 2.53 | 3.28 |
| deaths | reporting_rate | 0.617 | 0.715 | **0.773** | 0.823 | 0.878 |
| deaths | underreporting_rate | 0.122 | 0.177 | **0.227** | 0.285 | 0.383 |
| deaths | underreporting_factor | 1.14 | 1.22 | **1.29** | 1.40 | 1.62 |

Posterior logit mean/sd: cases −0.150 / 0.411; deaths +1.227 / 0.456 (computed from the signal tables above by
`reporting_rate_draws`).

**Reading and reconciliation.** The case rate moves 0.469 → **0.464**: the model's confirmed-pipeline ascertainment edged
down on fresh data (0.58 → 0.57) and the chain-visibility and alert-cascade signals pull down for the > 80 % outside contact
lists, the lost contacts, the Butembo stoppage and the Durba cluster. Death reporting moves 0.786 → **0.773**: the model's
death ascertainment edged down (0.90 → 0.89) and the community-death channel pulls down for Tshopo's four EDS-less days,
Ituri's swab failures and the Mandima ledger's 128-death gap. Implied true burden at the anchor: 11,432 / 0.464 ≈ **24,600
infections** (inside the model's 30 % CrI 20,992–25,196 at the 14 Nov cut) and 5,593 / 0.773 ≈ **7,240 deaths**, an **implied
true CFR of 29.4 %** — at the low end of the historical BDBV range (30 % in 2007, 50 % in 2012) and consistent with the
health-worker cohort's 28 %. If the harmonisation or a provincial reconciliation is real, further confirmed deaths exist and
are pending; they belong to late reporting (§8, §9.3), and on their arrival the *reported* death count rises without the true
count changing — i.e. the death reporting rate as nowcast here (ever reported ÷ true) already counts them as eventually
reported.

---

## 8. Late reporting (recent-week backfill, cohort = week 46 by onset / by date of death)

### 8.1 Method

`simulate_late` draws, for each of 40,000 scenarios, a delay distribution and simulates a cohort of 400 *eventually
reported* events whose occurrence dates are uniform over the seven days of the week; it then computes the share reported
by the week's end and by 7, 14, 21, 28 days after it. `unreported_this_week` = 1 − share reported by day 0;
`late_report_fraction_+k` = share arriving during week +k; `still_unreported_+k` = share not yet reported at the end of week
+k. On every scenario `unreported_this_week = Σ late_+k + still_+4` and `still_+k = unreported_this_week − Σ_{j≤k} late_+j`
hold exactly; the CSV quantiles are taken across scenarios, so the identities hold only approximately for the medians (the
script prints the gap: +0.008 for cases, +0.014 for deaths). Never-reported cases are excluded by construction — they belong
to §7.

Delay for **cases** (onset → confirmed report), all named parameters:

- Fast component: Gamma with mean `LR_CASE_DELAY_MEAN = 7.0` days (unchanged; scenario-varied by `exp(N(0, 0.15))`) and shape
  `LR_CASE_DELAY_SHAPE = 2.2`. Rests on the published model's estimate of the **share of eventual reports within 7 days of
  onset, 30 % 0.542–0.559, 90 % 0.518–0.584 (build 17 Nov, data cut 14 Nov; unchanged from last week)**; the mixture below
  reproduces a 7-day share of ~0.54.
- Backlog component: with scenario probability `LR_CASE_BACKLOG_P = 0.13` (was 0.12; varied ×`exp(N(0, 0.5))`) the delay is
  instead Gamma(2, mean `LR_CASE_BACKLOG_MEAN = 21` days): retrospective investigation of community clusters and data
  harmonisation — the Butembo / Katwa / Musienene stoppage is now inside the +1 week as a full "grève sèche" (confirmations
  of week-46 onsets in that cluster deferred, not lost), Lwemba's facilities suspended from 16 Nov, the Durba / Watsa
  cluster's 14 locally reported positives against 9 in the table (the rest enter late if at all), Mandima's 34 living
  suspects with 8 transferred, Pawa's five escapees, the three unaccounted confirmed cases of Cantine-Aloya, Mabalako's
  suspended activities, the Komanda–Yedi stoppage, the Nord-Kivu provincial ledger ~70 cases above the national table. Late
  confirmations enter the INSP series as *new* cases on the entry date, so they never revise the truncated week — the
  right-truncation is invisible on the report-date basis and must be read on the onset basis, which is what this block does.

Delay for **deaths** (death → confirmed-death report): fast Gamma mean `LR_DEATH_DELAY_MEAN = 3.3` (×`exp(N(0, 0.20))`),
shape 1.6; backlog p = **0.13** (was 0.12), mean 21 days. In-care deaths of confirmed cases (41 % of deaths this week) are
reported the next day; community deaths are confirmed by post-mortem swab in 1–4 days, with the EDS tables' postponed
burials (Nord-Kivu 15–29 every day, Ituri 14–23 postponed and 18–25 % swab failures, Tshopo 0 EDS on four days) as the
visible queue. The backlog share rises because the Lubunga +2 / −2 shows deaths being booked and withdrawn, Mandima's ledger
runs 128 above INSP, and the 493 CTE deaths are now explicitly "en cours de ventilation"; those are deaths of earlier
cohorts, but the channel that produced them is open to the week-46 cohort too. Deaths remain **faster** than cases (7-day
share 0.85): a death is an event with a swab, an onset is a date recalled at investigation.

Signals not assessed: INSP's onset-basis curve carries no cumulative *n*, so the level of the onset triangle cannot be
measured from the primary source; the 14/21/28-day shares are not published by the model (only the 7-day share), so the tail
shape is this run's; how long the Butembo stoppage lasts inside the window (a settlement in +1 shifts confirmations back
into +1); whether the Durba positives beyond the 9 are confirmed cases awaiting entry or untested suspects.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.682 | 0.738 | **0.772** | 0.802 | 0.845 |
| cases | late_report_fraction | +1 | 0.408 | 0.453 | **0.480** | 0.503 | 0.535 |
| cases | late_report_fraction | +2 | 0.113 | 0.152 | **0.180** | 0.208 | 0.245 |
| cases | late_report_fraction | +3 | 0.025 | 0.040 | **0.055** | 0.073 | 0.100 |
| cases | late_report_fraction | +4 | 0.007 | 0.015 | **0.022** | 0.032 | 0.048 |
| cases | still_unreported_fraction | +1 | 0.180 | 0.240 | **0.287** | 0.340 | 0.420 |
| cases | still_unreported_fraction | +2 | 0.050 | 0.080 | **0.105** | 0.137 | 0.198 |
| cases | still_unreported_fraction | +3 | 0.020 | 0.035 | **0.050** | 0.070 | 0.108 |
| cases | still_unreported_fraction | +4 | 0.010 | 0.017 | **0.027** | 0.040 | 0.065 |
| deaths | unreported_this_week | 0 | 0.397 | 0.465 | **0.518** | 0.568 | 0.643 |
| deaths | late_report_fraction | +1 | 0.297 | 0.347 | **0.380** | 0.412 | 0.455 |
| deaths | late_report_fraction | +2 | 0.025 | 0.042 | **0.057** | 0.078 | 0.112 |
| deaths | late_report_fraction | +3 | 0.008 | 0.017 | **0.025** | 0.037 | 0.060 |
| deaths | late_report_fraction | +4 | 0.005 | 0.010 | **0.017** | 0.025 | 0.040 |
| deaths | still_unreported_fraction | +1 | 0.060 | 0.095 | **0.127** | 0.170 | 0.252 |
| deaths | still_unreported_fraction | +2 | 0.027 | 0.047 | **0.068** | 0.095 | 0.155 |
| deaths | still_unreported_fraction | +3 | 0.015 | 0.030 | **0.042** | 0.060 | 0.100 |
| deaths | still_unreported_fraction | +4 | 0.007 | 0.017 | **0.025** | 0.037 | 0.062 |

**Reading.** Three-quarters of the week-46 onset cohort's eventual confirmed reports had not been made by Sunday 15 Nov —
because with a mean onset-to-confirmation delay of ~7 days an onset on the Thursday of the week has roughly a one-in-four
chance of being confirmed by Sunday and an onset on the Sunday almost none. Just under half the cohort arrives during the +1
week, another 18 % in +2; 2.7 % arrives after four weeks (the backlog component, up from 2.5 %). Deaths are far less truncated
(52 % unreported at week end, 13 % after one more week; the larger death backlog raises `unreported_this_week` 0.510 → 0.518
and the +4 tail 2.5 % → 2.5 %, within rounding). The right-truncation magnitude is large in fraction terms but modest in
*count* terms for the report-date series the Numbers block forecasts, because the report-date series is by construction
complete (see §9.4).

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points
Same 40,000 paths. The regime probabilities in §5 are the shares of paths whose *new* reported cases (deaths) at the end of
+k fall in each regime zone; the median is never classified alone. Check: at +1 the median case path (448) has
r = log(448 / 446.8) = +0.003, inside the ±0.15 band, and `continued_trend` (0.63) is indeed the largest component; the
near-even 0.18 / 0.19 tail split is the observed high Monday's doing (one seventh of the week is known to be slightly high,
which offsets the −0.01 attractor at +1); at +4 the median (438) has r = −0.020, still inside the band, but `continued_trend`
is only 0.18 because the band holds the median and little else once the random walk has compounded — the two tails (0.39 /
0.36) are the distribution's spread with the attractor's small downward lean, not a directional call. For deaths the mixture
median at +1 (236) has r = +0.001, inside the band, while the organic median (233) has r = −0.012; the `reacceleration`
component (0.23) is the organic upper tail (~0.18) plus the 0.05 revision mass, and the `plateau` component at +2…+4
(0.05–0.12) is the revision's excursion netting back — both are what the Numbers distribution says about the reported series,
which is what the regimes are defined on.

### 9.2 Numbers ↔ Underreporting
The Numbers block forecasts *reported* counts under **stable ascertainment** over the four weeks for cases: no trend is
imposed on the reporting rate and none is in the data (sample volume ~566/day with positivity 9–13 % and no trend, alert
volume 2,400–4,700/day, contact follow-up 80–85 % all week; the detection-raising and detection-suppressing events of §2.5
are of the size of the shock mixture, not of a trend, and the two that could become trends — the Butembo stoppage and the
Durba cluster entering the table — point in opposite directions). For deaths, ascertainment is stable on the organic path,
and the one *change in reporting over the window* that is known — a pending reconciliation step — is carried explicitly by
the revision mixture rather than by a trend. The organic death-to-case ratio in Numbers (0.523) is the *reported* ratio,
consistent with the ascertainment pair: true CFR × rr_d / rr_c = 0.294 × 0.773 / 0.464 = 0.490 — the reported cumulative
ratio (48.9 %) is reproduced from the underreporting pair (the two blocks were built to agree on this identity); the weekly
path ratio sits 3 points above it because the four-week window includes the 0.57 week. If a reconciliation lands, the
reported cumulative CFR steps to ~50–51 % with no change in the true CFR: it is a change in death *capture* (late allocation
of confirmed in-care deaths or of swabbed community deaths held in a provincial ledger), exactly the community-death / CTE
channel in §7 and §8, not in lethality.

### 9.3 Late reporting ↔ Underreporting
The two partition the cohort's missing reports: §7 covers reports that never arrive (54 % of true cases, 23 % of true
deaths at the median), §8 the delay among the 46 % / 77 % that do. Implied share of the week-46 cohort's **true** cases
reported by +k, `reporting_rate × (1 − still_unreported_+k)` at the medians (printed by the script): **0.33 / 0.42 / 0.44 /
0.45** (cases); **0.68 / 0.72 / 0.74 / 0.75** (deaths). Plausible: by a month after the week the reported count of that week's
onsets is essentially its permanent value, a little under half of the true onsets; the deaths of that week are ~three-quarters
counted within a week. The 493 "en cours de ventilation" deaths, the +314 if real, and whichever part of the Nord-Kivu and
Mandima surpluses is confirmed deaths awaiting national entry are the same partition applied to earlier cohorts: confirmed
deaths that exist in CTE or provincial registers, i.e. inside the "ever reported" 77 %, whose national entry is delayed —
late reporting, not underreporting.

### 9.4 Late reporting ↔ Numbers
The Numbers block is on the report-date basis, on which INSP's cumulative is complete every day (silent subtractions of
12 and 21 Oct, a silent +3 on 28 Oct, a +314 that lived for one report, a never-published 2 Nov and a +2 / −2 Lubunga pair
are all inside the shock and revision mixtures). Backfill of week-46 onsets shows up in Numbers as *new* reports in the +1
and +2 weeks: at the medians, 0.48 × (eventual week-46 onset reports) arrives in +1, i.e. roughly half of the 448 forecast
for +1 is late confirmation of week-46 onsets — which is why the +1 week's reported count is largely determined by onsets
that have already happened, and why the observed Monday (72) carries information about the whole week. The third decline
and the high Monday are read in this light: the week's confirmations were not interrupted, so the −3.5 % is closer to a
transmission signal than last week's −3 % was, and Monday's 72 is the first catch-up of Friday's 150-sample day in
Nord-Kivu — the level blend (0.7 / 0.3), the −0.01 attractor and the symmetric shock carry that; the backlog assumption
(13 % of cases and deaths confirmed > 2 weeks after the event) is the same one that motivates the reporting-shock mixture in
Numbers (`P_SHOCK = 0.18`), and the death-backlog channel is the same one that produced the +314 and the Lubunga pair.

### 9.5 Spillover ↔ the rest
Same anchor (15 Nov), same paths, same hotspot read: Ituri 50 % / Nord-Kivu 41 % / Haut-Uélé 7 % of the last two weeks'
incidence, all inside the plateau with the engine rotated to Bunia–Mangala–Oicha–Watsa and the border belt down to 50 % of
the week; Mutwanga / Kasindi at the crossing (3.4 % of national incidence after 7.9 %, two escapees unaccounted for, Kasindi
60 cumulative) is what the lowered-but-still-elevated proximity multiplier carries into Uganda's hazard; Watsa's new cluster
and Aru's single case raise South Sudan; Nord-Ubangi's one-case week lowers CAR; Lubero (1) is the nearest focus to the
Rwanda corridor, Kayna and Alimbongo silent; the Kavimvira body is Burundi's only item. The slightly declining central path
leaves every neighbour's four-week hazard a little below its current-level value; the observed high Monday raises every +1
hazard by 0.3 %; the `reacceleration` tail of §5 is where the importation mass concentrates. Uganda's local_transmission
(0.11 at +4) sits below its imported_case (0.36) by the factor ONWARD_P × lag structure plus the realised exposures, and ANY
local (0.17) < ANY imported (0.49). The death-revision mixture does not enter Spillover (hazards scale with cases).

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** 16 rows; header exact; all 19 quantile columns non-decreasing within every row; non-negative integers;
  cumulative ≥ anchor at every quantile and non-decreasing across horizons; `+1` cumulative = anchor + `+1` new at every
  quantile (11,432 + 337 = 11,769 … 11,432 + 598 = 12,030; 5,593 + 173 = 5,766 … 5,593 + 423 = 6,016).
- **Turning points** 40 rows; `continued_trend + any_substantial_change = 1` and
  `any_substantial_change = plateau + peak_decline + reacceleration` exactly at every metric × horizon; regimes derived from
  the Numbers paths; non-monotone across horizons where the paths say so.
- **Spillover** 80 rows; non-decreasing in k; `local ≤ imported` everywhere; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at every
  event × horizon on the rounded values (e.g. imported +4: max 0.358 ≤ 0.487 ≤ 0.588).
- **Underreporting** 6 rows; each quantity's quantiles ordered; `underreporting_rate` = 1 − flipped `reporting_rate` and
  `underreporting_factor` = 1 / flipped `reporting_rate` within rounding; `reporting_rate` ∈ (0, 1].
- **Late reporting** 18 rows; fractions ∈ [0, 1]; `still_unreported` non-increasing in k and ≤ `unreported_this_week` at
  every quantile; identities exact on every scenario, median gaps +0.008 / +0.014.
- Shared frame: `forecast_date` 2026-11-18, `anchor_date` 2026-11-15, `days_from_anchor` 7/14/21/28, horizon dates
  identical across the four horizon-bearing CSVs; `current_week_ending` 2026-11-15; `country` = `DRC`,
  `source_countries` = `DRC`. `python3 scripts/validate_forecasts.py` (the repository's validator for the runs to
  2026-09-22) still passes for those nine runs.

---

## 11. Limitations

1. **The death series carries a reconciliation risk of uncertain size and status**, now at 5 → 14 % with a size range of
   ~190–510: if INSP re-applies the 314 in +1 the realised new deaths (~550) sit above this run's hi90; if a Mandima-type
   +128 lands it sits near the hi80; if nothing lands the death medians are ~3 high at +1 and the upper bounds too wide.
2. **The first non-zero long-run attractor since September** (`G_LONGRUN = −0.01`) rests on three sub-noise declines, a model
   Rt straddling 1 from below and the agencies' reading of the old epicentres; if the Durba cluster, Bunia / Mangala / Oicha
   and the lost contacts compound, the central path is ~5 % low by +2 and ~10 % by +4; if the "halted" reading spreads to
   Beni and Mandima, it is high by the same amounts — both inside the 50 % band at +2 and at its edge by +4.
3. **The observed Monday (72) is the highest since 20 Oct** and partly a catch-up of a 150-sample Friday; the +1 median
   (448) leans on it for one seventh of the week. The NB noise on the remaining six days and the symmetric shock are the
   hedge.
4. **The +1 window carries a full stoppage in the Katwa–Butembo–Musienene cluster** (12 / 4 / 5 cases a week, so the direct
   count effect is small) and the Durba cluster entering the table (9 → 14+), whose net sign on *reported* counts is not
   known; `P_SHOCK = 0.18` is symmetric by design.
5. **Nord-Kivu is at 72–79 % bed occupancy** with 153–252 confirmed patients outside standardised structures, 247 vaccine
   doses left, contacts 76.7 % followed and > 1,000 contacts lost after the attacks; Beni's patients are three-quarters
   nosocomial (MSF): the province where a step change upward would not be an artefact.
6. **No serosurvey.** Every underreporting signal is surveillance-derived and shares blind spots; `UR_EXTRA_SD` is the
   acknowledgement, not a measurement. The published model's ascertainment is refreshed (data to 14 Nov) and its onset fit
   now converges, but its joint fit does not (R-hat 1.11).
7. **The onset triangle's level is not measurable** from INSP; the late-reporting shape beyond 7 days is this run's.
8. **Spillover rests on a base rate** from one prior outbreak and 1.9 weighted export events whose weights have not moved
   this week for lack of new evidence; the proximity multipliers are judgmental (Uganda's falls to 1.3 on a belt share of
   3.4 %, South Sudan's rises to 1.2 on Watsa); Uganda has published no alert or contact counts, so its clean sheet is
   attested by its ministers, ECDC and US CDC rather than evidenced; the Bujumbura body's result and the Yei alert are
   unknown. Kenya and Nigeria are outside the neighbour set and both chains closed this week.
9. **Structural**: the late-reporting block and the underreporting block are linked only through the reconciliation in
   §9.3; the "recoverable" cohort is defined as eventually-reported, so `still_unreported_+4` is a pure delay tail (2.7 %).

---

## 12. Summary

Anchor Sunday 15 Nov 2026: **11,432 confirmed cases / 5,593 confirmed deaths** (INSP N-0185, uploaded 17 Nov, verified from
the PDF and reproduced by US CDC on 17 Nov and by INRB-UMIE). Week 46 printed 442 / 239, the ninth week of a volatile
plateau (383–508) and its third small decline, in a clean data week (every SitRep published, every delta reconciling, one
two-death Lubunga seam absorbed by the observed Monday 16 Nov, +72 / +37, which enters the +1 week as data). Beni, Mutwanga,
Mandima and Mambasa eased while Bunia, Mangala, Oicha and Haut-Uélé rose — the latter with a new zone, Watsa, and a
health-worker cluster at Durba; the Butembo / Katwa / Musienene strike became a full stoppage on 16 Nov; WHO counts > 1,000
contacts lost after the Cantine-Aloya attacks; the +314 Ituri death harmonisation was not re-applied in sixteen reports, so
its re-entry risk is cut to 5–14 % with a widened size. The published model's Rt (0.90–1.02 on data to 14 Nov, two of eight
provinces more likely growing) and the agencies' "halted / halved" reading of the old epicentres sit against the Durba
cluster, Bunia's rebound and a Monday at 72, so the central path is flat with a slight downward lean (long-run attractor
−0.01/week): +1 median 448 new cases (90 % 337–598), four-week cumulative median 13,218 (12,559–14,383); deaths 236 at +1
(organic 233 plus a 5 % chance of a reconciliation step; 90 % 173–423) and 6,568 cumulative at +4 (6,224–7,163). The
turning-point block, read off the same 40,000 paths, gives the case plateau 0.63 at +1 with a near-even 0.18 / 0.19 tail
split (the observed high Monday offsetting the lean), and by +4 a three-way split (0.18 persists, 0.39 breaks down, 0.36
breaks up); for deaths 0.56 / 0.21 / 0.23 at +1. Spillover lowers Uganda's proximity multiplier on a border-belt share that
fell to 3.4 %, raises South Sudan's for Watsa, retires the Nigeria chain, fades the Kasindi and Budaka exposures and adds a
Burundi exposure: ANY_NEIGHBOUR imported case 0.16 → 0.49 across the four weeks, Uganda 0.11 → 0.36, CAR 0.07 and South Sudan
0.06 at +4, every other neighbour ≤ 0.03; no neighbour reported a confirmed case this week and Kenya's and Nigeria's chains
closed. Case reporting is nowcast at 0.46 and death reporting at 0.77 (implied true CFR 29.4 %), and 77 % of week 46's
eventually-reported cases (52 % of deaths) were still unreported at the anchor, almost all arriving within two weeks. The
five deliverables share one anchor, one path set and one ascertainment pair, and every identity between them is checked in
code.
