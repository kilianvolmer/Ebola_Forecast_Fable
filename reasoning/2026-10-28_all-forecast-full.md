# BDBV 2026 DRC outbreak — full forecast, run 2026-10-28

**`forecast_date` 2026-10-28 (Wednesday, ISO week 44) · `anchor_date` 2026-10-25 (Sunday, end of epi week 43) ·
`current_week_ending` 2026-10-25 · horizons +1…+4 = 2026-11-01, 11-08, 11-15, 11-22 (`days_from_anchor` 7, 14, 21, 28) ·
`country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central African
Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Fourteenth weekly run of this series (previous runs are indexed in `forecasts/all/METHODS.md`). All five CSVs are produced
by **`reasoning/code/forecast_2026-10-28.py`** (numpy only, fixed seed 20261028, 40,000 Monte-Carlo paths);
`python3 reasoning/code/forecast_2026-10-28.py --check` rebuilds them byte for byte and runs the structural self-checks.
Every number in the CSVs is traceable to a `DATA` row or a named parameter in the `P = dict(...)` block of that script; this
document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-10-28_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-10-28_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-10-28_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-10-28_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-10-28_full.csv` | 18 |

---

## 0. Headline

**The plateau is six weeks old and has acquired a mild upward drift; deaths jumped.** Weekly-new confirmed cases: 475 (wk38)
→ 383 (wk39) → 487 (wk40) → 463 (wk41) → 486 (wk42) → **508** (wk43); confirmed deaths 222 → 192 → 224 → 233 → 221 → **285**.
Week 43 (19–25 Oct) is fully published (INSP N-0158…N-0164) and the anchor Sunday is an observed SitRep: **10,060 confirmed
cases / 4,887 confirmed deaths at 25 Oct** (N-0164, uploaded 27 Oct 08:09 UTC; reproduced digit for digit by ECDC 27 Oct,
US CDC 27 Oct, INRB-UMIE build 27 Oct and the Ministry's report relayed by actualite.cd). The week was flat Tuesday–Friday
(67, 71, 51, 60) and heavy at both ends (85 on Monday; **88 / 96** on Saturday–Sunday, the Sunday being Nord-Kivu 58 — the
province's highest daily count of the plateau phase — at 30.7 % positivity with 27 of its 58 confirmed post mortem, Beni 35).
Three consecutive weekly rises (463 → 486 → 508, +4.5 % each) have flipped WHO AFRO's 21-day comparison from −18.4 % to
**+10.4 %** ("a modest upward trend, suggesting renewed intensification"), while the published real-time model, whose data cut
finally advanced (to 24 Oct), puts Rt at **1.04 (90 % 0.72–1.27)** with growth per day spanning zero. Nord-Kivu rose to 44 % of
the week (225; Beni 97, Mabalako 25, Oicha 22, Butembo 20, **Mutwanga 20 after 1**), Ituri fell to 49 % (251; Mandima 96,
Bunia 54, Rwampara 18, **Aru 13 after 1**, Tchomia 9 after 30 silent days), Haut-Uélé 4 %, Tshopo 2 %, Nord-Ubangi 1 case.
**Deaths: 285 (+29 %)**, 64 % of them community deaths, death/case ratio 0.57 (highest since week 33); 35.5 % of the week's
cases were confirmed post mortem (28 % the week before) — read as partly a community-death catch-up in Beni/Mangina. A silent
**−10 cases / −1 death Beni revision** on 21 Oct (N-0160) makes the cumulative-basis week (508 / 285) smaller than the sum of the
stated daily counts (518 / 286). Nord-Kivu treatment beds are at 88 % (suspect beds 98 %), the Beni CTE built for 20 holds 40,
and the Nord-Kivu provincial ledger runs 114 cases / 131 deaths above the national table.

**The previous run (2026-10-21) scored inside its 50 % band on cases and inside its 80 % band on deaths**: +1 median 480 new
cases (50 % 421–547) against 508 realised (ratio 1.06), deaths 229 (50 % 200–264; 80 % 176–297) against 285 (ratio 1.24);
cumulative 10,032 against 10,060 (inside 50 %) and 4,831 against 4,887 (inside 80 %); its turning-point call was realised for
cases (`continued_trend`, given 0.56) and missed for deaths (`reacceleration`, given 0.27); no neighbour reported a confirmed
case (ANY_NEIGHBOUR imported 0.25 at +1). §3 scores it and §4.1 states what changes: the trend window becomes the whole
six-week plateau (so the five-week slope of +0.056, which starts on the strike-depressed week 39, is not read as the trend),
the death noise widens (`NB_SIZE_DEATHS` 60 → 50, `DCR_SD_LOGIT` 0.12 → 0.15) after the 0.57 week, the shock probability is
held at 0.15 for the named events of the +1/+2 windows (Nord-Kivu unions' strike notice expiring ~29 Oct, Nia-Nia strike,
Bafwasende violence), and Spillover is re-weighted: the two October air exports now look like **one linked cluster** (the
Nigerian case's virus is one mutation from the Kenyan index's; she was in Uganda, not DRC, by every agency but Uganda's), the
Kampala-transit exposure is closed (60 Ugandan contacts discharged), the Kasindi escapee is further faded by the Ugandan
minister's "Kasese has no confirmed cases or deaths", and a **border-belt proximity multiplier** is introduced for Uganda, CAR
and South Sudan because Mutwanga (Kasindi, at the Mpondwe crossing) and Aru (West Nile border, with a health-centre cluster)
went from 1 case each to 20 and 13 in one week.

**Central path**: +1 median **504** new cases (90 % 362–695), then 507, 510, 510; deaths **253**, 254, 256, 257; four-week
cumulative median **12,110** cases (11,337–13,455) and **5,923** deaths (5,561–6,537). Turning points (plateau regime, ±15 %
band): continued plateau 0.57 at +1 falling to 0.18 at +4, `peak_decline` 0.21 → 0.36, `reacceleration` 0.22 → 0.39; for
deaths `peak_decline` leads at +1 (0.31 vs 0.18) because the 285 week sits above the ratio-implied level. Spillover:
`ANY_NEIGHBOUR` imported case 0.21 → 0.59 across +1…+4, Uganda 0.16 → 0.47, CAR 0.02 → 0.08, every other neighbour ≤ 0.07.
Case reporting is nowcast at **0.48** (90 % 0.32–0.64), death reporting at **0.79** (0.64–0.89); 76 % of week 43's
eventually-reported cases (49 % of deaths) were still unreported at the anchor, almost all arriving within two weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (retrieved 2026-10-28 00:05–01:30 UTC, i.e. at or before the information cutoff).

### 1.1 Primary: INSP daily situation reports (national MoH / Institut National de Santé Publique)

| SitRep | reporting date | uploaded (UTC, WordPress media API `date_gmt`) | URL |
|---|---|---|---|
| N-0157 (previous anchor) | 2026-10-18 | 2026-10-19 20:11 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_157_18_10_2026.pdf |
| N-0158 | 2026-10-19 | 2026-10-21 05:05 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_158_19_10_2026.pdf |
| N-0159 | 2026-10-20 | 2026-10-21 21:06 | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_159_20_10_2026.pdf |
| N-0160 | 2026-10-21 | 2026-10-24 08:30 (byte-identical `-1` copy 08:30:56) | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_160_21_10_2026.pdf |
| N-0161 | 2026-10-22 | 2026-10-24 10:55 | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_161_22_10_2026.pdf |
| N-0162 | 2026-10-23 | 2026-10-25 10:11 | https://insp.cd/wp-content/uploads/2026/10/SITREP_MVEBDB_163_23_10_2026.pdf (**filename says 163; the document is N°162 / 23 Oct**) |
| N-0163 | 2026-10-24 | 2026-10-26 06:34 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_163_24_10_2026.pdf |
| **N-0164** | **2026-10-25** | **2026-10-27 08:09** | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_164_25_10_2026.pdf (post https://insp.cd/sitrep-n164-mve-bdbv-25-10-2026/) |
| N-0165, N-0166 | 26–27 Oct | **not uploaded** at the cutoff | — |
| INSP weekly table SE41 (11–17 Oct; CNC meeting 21 Oct) | 2026-10-17 | 2026-10-24 18:13 | https://insp.cd/wp-content/uploads/2026/10/Repartition_hebdomadaire_des_cas_deces_letalite_SE41_2026.pdf |

N-0165 and N-0166 do not exist on insp.cd: the media API
(`https://insp.cd/wp-json/wp/v2/media?per_page=40&orderby=date&order=desc&media_type=application`, queried 28 Oct ~00:05 UTC)
and the posts API both list N-0164 as the newest item, and every filename variant (`SitRep`/`SITREP`, `-1`, `-2`, `_VF`) for
165/166 and for the SE42/SE43 tables returns 404. Publication lag this week was 1.5–3 days after the reporting date (N-0160
and N-0161 were held until Saturday 24 Oct). Each PDF was downloaded and text-extracted (`pdftotext -layout`); the headline
box, Tableau 1 (province), Tableau 2 (province × health zone), the alerts table and the laboratory, contact, case-management
and EDS sections were read directly, and every daily delta reconciles with the SitRep's own stated 24-hour count nationally,
per province and per zone with **one exception** (21 Oct, §2.1).

Earlier days in the `DATA` block (30 Aug – 18 Oct, N-0108…N-0157) are carried from the previous runs' primary-sourced tables
and are reproduced identically by the epiforecasts observations file (release v3.1.0, data cut SitRep 163 / 24 Oct) and, for
19, 21, 24 and 25 Oct, by the INRB-UMIE `BDBV2026-Data` national series (build 27 Oct 13:05 UTC; 20, 22 and 23 Oct absent there).

### 1.2 Cross-validation, modelling inputs and context

| source | published | data cut | URL |
|---|---|---|---|
| ECDC live outbreak page ("As of 26 October … 10 060 confirmed cases, including 4 887 related deaths (from data up until 25 October)"; Kenya 9 / 2, last case 20 Oct; Nigeria 1, evacuated to Switzerland; Uganda "has ended"; **no provincial table this week**) | 2026-10-27 16:30 | 2026-10-25 | https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda |
| ECDC threat assessment brief, importations to Kenya and Nigeria (9,704 / 4,687; "community transmission is still ongoing") | 2026-10-23 | 2026-10-20 | https://www.ecdc.europa.eu/en/node/42270 |
| US CDC situation summary (DRC 10,060 / 4,887, 0 probable; Uganda 20 conf + 1 prob, last case 21 Jun; Kenya 9 / 2 at 23 Oct; Nigeria 1 / 0; France 1 / 0; "suspected cases and deaths … temporarily excluded"; DRC-presence boarding ban plus attestation from 3 Nov) | 2026-10-27 | 2026-10-25 | https://www.cdc.gov/ebola/situation-summary/index.html |
| **WHO Disease Outbreak News 622** "Ebola disease caused by Bundibugyo virus — DRC, Kenya and Nigeria" (9,704 / 4,687 at 20 Oct; +976 / +482 since DON 619; 307 of 482 deaths (64 %) in the community; contacts 30,130, 79.7 % seen, Nord-Kivu 73.3 % "insufficient"; "Sustained, high-level transmission continues"; Kenya 9 / 1, 135 contacts; Nigeria 1, 44 contacts, source "under investigation", "fifth country affected"; risk: DRC very high, **land-border countries high**, regional low, global low, RRA "being revised") | 2026-10-23 | 2026-10-20 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON622 |
| **WHO AFRO Weekly External Situation Report 23** (9,637 / 4,646 at 19 Oct; 21-day comparison **+10.4 % cases (1,328 → 1,466), +7.5 % deaths**; Nord-Kivu +22.6 %, Ituri +3.7 %, Haut-Uélé −1.2 %; Mandima 87 → 216, Mambasa 12 → 45, Mabalako 22 → 47, Beni 158 → 194; weekly deaths 233 → 221, community share 67.4 % → 61.1 %; contact follow-up weekly 81.4 % → 79.0 %; 48.0 % of investigated suspects isolated < 24 h; alerts 23,290 (+26.1 %); NK 332 in treatment beds at 81.0 %, 177 (34.8 %) outside designated facilities, suspect beds 86.5 %; 8,497 Ervebo-vaccinated, Ituri campaign suspended for stock; readiness tiers 1A DRC + Kenya, 1B Uganda / CAR / South Sudan / RoC / Burundi / Rwanda, 2 Angola / Ethiopia / Tanzania / Zambia) — SitRep 24 not published | 2026-10-19 (IRIS) | 2026-10-19 | https://afro.who.int/countries/nigeria/publication/ebola-bundibugyo-virus-disease-outbreak-democratic-republic-congo-uganda-weekly-external-situation · PDF https://iris.who.int/bitstreams/b1d5141b-f884-4fef-ac8a-151afe71259d/download |
| WHO AFRO Weekly Bulletin on Outbreaks, week 41 (Kenya importation feature; DRC 8,978 / 4,336 on the dashboard) — weeks 42–43 not found | Oct 2026 | 2026-10-11 | https://iris.who.int/bitstreams/41f85b00-a89e-4d52-9c69-9e3b8f96a164/download |
| WHO emergencies situation page (latest RRA still v4, 20 Aug; still the second IHR EC meeting; latest DG remarks 7 Oct) | checked 2026-10-28 | — | https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026 |
| UKHSA Outbreaks under monitoring, week 42 (9,552 / 4,602 at 18 Oct; "Ituri has seen a general decrease … transmission has persisted in North Kivu and Haut-Uele. Incidence remains high and fluctuating nationally") — week 43 not out | 2026-10-22 | 2026-10-18 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-42-week-ending-16-october-2026 |
| Africa CDC: extraordinary ministers' meeting convened for 28 Oct ("Ebola is crossing borders") · joint statement with Kenya · Xinhua briefing report (9,637 / 4,646 at 19 Oct; "most geographically widespread Ebola outbreak in history") | 2026-10-21 · 10-27 · 10-22 | — | https://africacdc.org/news-item/africa-cdc-convenes-african-ministers-of-health-as-ebola-outbreak-spreads-across-three-regions/ · https://africacdc.org/news-item/africa-cdc-commends-kenyas-decisive-leadership-and-strengthens-joint-efforts-to-contain-ebola/ · https://english.news.cn/20261022/68de6c3fd6a74f1d86d99fbb0cf49d30/c.html |
| **epiforecasts *BVDOutbreakSize* real-time joint model, release v3.1.0** (site "Data as of 23 October 2026, last updated 27 October"; data README: "series run to SitRep 163 (24 October)"; Rt, growth, ascertainment, delays, one-week forecast, evaluation; eight province patches) | 2026-10-27 18:36 | 2026-10-24 | https://epiforecasts.io/BVDOutbreakSize/dev/estimates/national.html (also `estimates/summary.html`, `estimates/province.html`, `forecasts/national.html`, `evaluation/forecast/national.html`); https://github.com/epiforecasts/BVDOutbreakSize/releases/latest (assets not downloadable at the cutoff; `data/observations.toml` and `data/README.md` read from the repository clone) |
| INRB-UMIE BDBV2026-Data (national cumulative series to 25 Oct; health-zone file to 21 Oct) | build 2026-10-27 13:05 UTC ("Add sitRep 164") | 2026-10-25 | https://github.com/INRB-UMIE/BDBV2026-Data |
| actualite.cd "l'épidémie d'Ebola dépasse les 10 000 cas confirmés" (Ministry report to 25 Oct relayed verbatim: 10,060 / 4,887; 96 new; 46 deaths = 40 community + 6 CTE; 2,684 recovered; 16,205 / 19,853 contacts seen; two symptomatic women at the Biakato May checkpoint not transferred "faute d'ambulance") | 2026-10-27 | 2026-10-25 | https://actualite.cd/2026/10/27/rdc-lepidemie-debola-depasse-les-10-000-cas-confirmes-pres-de-4-900-morts |
| AP (via ClickOrlando) / Al Jazeera "tops 10,000" ("About 80 % of new cases come from outside monitored contacts" — Africa CDC benchmark ≥ 95 %; "at least half of recorded deaths occurred among people never admitted"; Tedros "far from over") | 2026-10-27 | 2026-10-25 | https://www.clickorlando.com/news/world/2026/10/27/congos-fast-moving-ebola-outbreak-tops-10000-confirmed-cases-as-authorities-race-to-slow-the-spread-across-africa/ · https://www.aljazeera.com/news/2026/10/27/ebola-cases-in-dr-congo-surpass-10000-in-fastest-growing-outbreak |
| Outbreak News Today (23 Oct and 25 Oct daily counts, community/CTE death split) | 2026-10-23 · 10-27 | 10-23 · 10-25 | https://outbreaknewstoday.substack.com/p/ebola-outbreak-update-as-of-october-3eb · https://outbreaknewstoday.substack.com/p/drcs-17th-ebola-outbreak-tops-10000 |
| Nord-Kivu provincial coordination: ACP bulletin 22 Oct (2,291 / 1,325; 28 new in 12 HZ; 188 suspects incl. 51 deaths, 124 sampled; 43 left against medical advice; 658 active) · mediacongo 25 Oct (**2,423 / 1,424**; 63 new, 27 deaths; **Beni CTE designed for 20 holding 40**; unsafe burial at Païda) · CGTN (63 new, 40 in Beni) | 2026-10-23 · 10-27 · 10-27 | 10-22 · 10-25 | https://acp.cd/province/ebola-au-nord-kivu-vingt-huit-nouveaux-cas-confirmes-au-22-octobre-2026/ · https://www.mediacongo.net/article-actualite-168750_nord_kivu_1_424_deces_lies_a_ebola_le_centre_de_traitement_de_beni_deborde.html · https://news.cgtn.com/news/2026-10-27/news-1RAA0b0N4NW/p.html |
| Mutwanga / Kasindi (MCZ Dr Kamaliro: **Mutwanga HZ 49 confirmed; Kasindi commune 20 confirmed / 12 deaths**; Lubiriha 11 / 6; "La Frontière" 9 / 6; Bulongo CTE still to be built) | 2026-10-26 | — | https://www.radiomoto.net/2026/10/26/beni-20-cas-confirmes-debola-dont-12-deces-deja-enregistres-a-kasindi/ |
| Aru / Ania reference health centre closed (~15 cases incl. ~10 health workers and relatives; index from Haut-Uélé) | 2026-10-26 · 10-27 | — | https://www.radiookapi.net/2026/10/26/actualite/sante/le-centre-de-sante-de-reference-dania-en-ituri-ferme-apres-de-nouvelles · https://www.congoquotidien.com/2026/10/27/ituri-centre-sante-ania-ferme-ebola/ |
| Nord-Ubangi: second confirmed patient escaped HGR Wapinda (still sought 26 Oct; province has no CTE) | 2026-10-26 | — | https://actualite.cd/2026/10/26/nord-ubangi-un-patient-confirme-debola-sevade-wapinda · https://www.congoquotidien.com/2026/10/26/evasion-patient-ebola-nord-ubangi/ |
| Bafwasende (Tshopo): nurse killed 24 Oct, 3 confirmed patients fled care; WHO condemnation | 2026-10-25 · 10-26 | 10-24 | https://actualite.cd/2026/10/25/ebola-dans-la-tshopo-un-infirmier-pris-pour-cible-et-tue-sur-fond-de-rumeur-bafwasende · https://www.aljazeera.com/news/2026/10/26/attackers-kill-nurse-injure-health-worker-responding-to-drc-ebola-case |
| Nia-Nia "grève sèche" from 23 Oct (surveillance, CREC, PCI suspended) · Rwampara / Kasenyi renewed 48-h ultimatum · Nord-Kivu unions' 14-day notice (from 15 Oct; no governor reply found) | 2026-10-24 · 10-24 · 10-18 | — | http://www.radiookapi.net/2026/10/24/actualite/sante/les-prestataires-de-la-riposte-contre-ebola-en-greve-nia-nia-pour · https://actualite.cd/2026/10/24/ebola-en-ituri-les-prestataires-de-rwampara-et-kasenyi-menacent-de-suspendre-leurs · https://www.radiookapi.net/2026/10/18/actualite/sante/les-syndicats-de-sante-de-beni-butembo-lubero-donnent-un-preavis-de-greve |
| Alimbongo (Lubero): 19 cases / 14 deaths, two centres closed, ex-AFC/M23 area · Katwa CTE (685 / 442) · Butembo water shortage · Beni 13 discharged | 2026-10-23 · 10-25 · 10-25 · 10-27 | — | https://www.radiookapi.net/2026/10/23/actualite/sante/ebola-lubero-deux-structures-sanitaires-restent-fermees-alimbongo-apres · https://actualite.cd/2026/10/25/ebola-butembo-neuf-personnes-gueries-en-une-semaine-au-cte-de-katwa · https://www.radiookapi.net/2026/10/25/actualite/societe/ebola-butembo-le-manque-deau-potable-complique-lapplication-des-mesures · https://www.mediacongo.net/article-actualite-168744_ebola_a_beni_treize_nouveaux_patients_declares_gueris.html |
| MSF: Elikiya CTE (Bunia) stops admissions, closes 31 Oct (572 confirmed patients treated; four other CTEs in Bunia) | 2026-10-21 | — | https://www.msf.org/fr/rdcongo/bunia-msf-adapte-sa-r%C3%A9ponse-%C3%A0-ebola-et-pr%C3%A9voit-la-fermeture-du-cte-d%E2%80%99elikiya |
| TUMAINI ring-vaccination trial: first participant 23 Oct, Bunia (CEPI) · WHO: four vaccinated at launch, two rings in place (UN News) | 2026-10-23 · 10-27 | — | https://cepi.net/first-participant-vaccinated-pivotal-phase-23-bundibugyo-vaccine-trial-drc · https://news.un.org/en/story/2026/10/1168676 |
| UN News "responders under pressure" (six in ten deaths outside health centres; Mangina "15 deaths per day" the previous week) | 2026-10-22 | 2026-10-18 | https://news.un.org/en/story/2026/10/1168647 |
| Reporter.cd / Radio Moto: Nord-Kivu 7-day entry ban from Ituri (19 Oct; no lifting or extension found) | 2026-10-18 / 19 | — | https://www.reporter.cd/nord-kivu-lentree-des-voyageurs-en-provenance-de-lituri-interdite-pendant-7-jours-pour-freiner-ebola/ |
| Ministry of Communications statement via AzerNews (9,816 / 4,757; "contact-tracing rate 89.1 %") | 2026-10-24 | ~2026-10-22 | https://www.azernews.az/region/266151.html |
| **Uganda**: 25 Oct measures (non-essential DRC travel barred, trucks and humanitarian only; self-paid 21-day quarantine for returning Ugandans; transit ban for anyone with DRC travel, charters included; locator forms; no-fly list for contacts) · Daily Monitor (Nigerian case stayed in Kansanga, Kampala; **West Nile relatives "who had been to Congo" visited her**; **Baryomunsi: Kasese District has "no confirmed cases or deaths, dismissing reports to the contrary"**) · Daily Monitor (Switzerland: "contracted the virus whilst travelling to Uganda") · The Independent (**60 Ugandan contacts of the Kenyan index completed 21 days and were discharged**; Olaro "travel through Uganda does not establish that infection occurred here") · Al Jazeera (CCTV showed no physical interaction at Entebbe) | 2026-10-26 · 10-26 · 10-23 · 10-27 · 10-25 | — | https://chimpreports.com/uganda-bars-non-essential-travellers-from-congo-orders-21-day-quarantine-for-returning-citizens/ · https://www.monitor.co.ug/uganda/news/national/new-details-emerge-on-swiss-diplomat-s-wife-in-nigeria-ebola-case-kampala-trip-5646226 · https://www.monitor.co.ug/uganda/news/national/ebola-patient-in-nigeria-believed-to-have-contracted-disease-in-uganda-switzerland-says-5642644 · https://www.independent.co.ug/ugandas-ebola-puzzle-crosses-borders/ · https://www.aljazeera.com/news/2026/10/25/uganda-orders-21-day-ebola-quarantine-for-citizens-returning-from-dr-congo |
| **Nigeria**: genomic link — Minister Pate: the virus differs from the Kenyan index's "by only one mutation" (Vanguard) · Health Policy Watch (both at Entebbe 3 Oct; Africa CDC: South Sudan, CAR, Burundi, Rwanda most at risk) · Premium Times (Africa CDC: "no verified information" of a DRC visit) · NCDC contacts 53 (ICIR) → 54 (Channels); Rivers State suspect negative · medevac to Geneva 26 Oct (SCMP / Reuters; "Ugandan-born"; travel documents show no DRC visit) | 2026-10-24 · 10-22 · 10-23 · 10-25 / 10-26 · 10-26 | — | https://www.vanguardngr.com/2026/10/ebola-genomics-links-nigerias-case-to-kenya-index-case-pate/ · https://healthpolicy-watch.news/did-nigeria-and-kenya-ebola-patients-cross-paths-in-uganda-airport/ · https://www.premiumtimesng.com/health/health-news/919551-africa-cdc-probes-possible-link-between-ebola-cases-in-nigeria-kenya.html · https://www.icirnigeria.org/ebola-ncdc-identifies-more-contacts-of-abuja-patient-rivers-case-tests-negative/ · https://www.scmp.com/news/world/africa/article/3372215/ebola-patient-evacuated-nigeria-switzerland |
| **Kenya**: 20 contacts released 26 Oct, 98 remain (release in four phases from 3 Nov); second death 23 Oct (a 65-year-old relative of the index); all eight secondary cases already quarantined at onset; Nyandarua suspect negative | 2026-10-26 · 10-26 · 10-23 | — | https://www.afro.who.int/countries/kenya/news/twenty-contacts-kenyas-first-ebola-case-released-quarantine · https://www.standardmedia.co.ke/health/health-science/article/2001560902/first-20-ebola-contacts-return-home-as-98-remain-in-quarantine · https://citizen.digital/article/ministry-of-health-announces-second-ebola-death-in-kenya-n392642 |
| South Sudan full-scale SIMEX 19–24 Oct (readiness **72.5 %**; **71 alerts, 23 met the case definition, all negative**; holding areas in 15 border counties; Nimule deferred for budget) | 2026-10-26 · ~10-18 | — | https://www.afro.who.int/countries/south-sudan/news/south-sudan-conducts-full-scale-simulation-exercise-test-bundibugyo-virus-disease-bvd-readiness · https://www.radiotamazuj.org/en/news/article/south-sudan-to-simulate-suspected-virus-case-to-test-emergency-response |
| Tanzania (CMO 21 Oct: "no Ebola disease in Tanzania"; Travel Advisory 18 stays) · Republic of the Congo (Brazzaville Beach / Maya-Maya screening; electronic system due) · Uganda outbreak-end statement (15 imported + 5 local, over 27 Aug) · France case (24 Jun) | 2026-10-22 · Oct · 08-27 · 06-24 | — | https://thechanzo.com/2026/10/22/tanzanias-ebola-alert-stays-in-place-as-kenyas-case-total-rises-to-nine/ · https://actualites-brazza.com/lutte-contre-ebola-congo-brazzaville-riposte-sanitaire/ · https://www.afro.who.int/countries/uganda/news/uganda-ends-ebola-outbreak-following-completion-42-day-countdown · https://www.itv.com/news/2026-06-24/france-confirms-first-ebola-case-in-doctor-returning-from-dr-congo |
| Previous run's sources (MoH "confirmed = a third of all cases", AP 13 Oct; Africa CDC "> 70 % of new cases not previously listed as contacts", 6–11 Oct; MMWR 75(35) alert testing 72 %; Kivu 2018–20 export precedent) | 2026-10-13 · 10-06 / 10-11 · 09-10 | — | listed in `reasoning/2026-10-21_all-forecast-full.md` §1 |

Searched and **not found** at the cutoff: INSP SitReps N-0165, N-0166 and the SE42/SE43 weekly tables; any 26 or 27 Oct
cumulative figure anywhere; WHO AFRO SitRep 24 and weekly bulletins 42–43; any WHO DON after 622; WHO RRA v5 or a third IHR EC
meeting; ECDC CDTR week 43; UKHSA week 43; any Africa CDC situational report after 2 Oct or the outcome of the 28 Oct
ministers' meeting; any OCHA / UNICEF / IOM product for weeks 42–43; the epiforecasts release assets as files; any Ministry
press point with epidemiological figures 19–28 Oct beyond the daily report relayed by actualite.cd; any update on the 72
barred partners; confirmation of a work stoppage at Rwampara or Kasenyi; any Nord-Kivu governor reply to the unions' notice;
any notice lifting or extending the Nord-Kivu entry ban from Ituri; any Ugandan case count, alert-test count or explicit
statement on the Kasindi patient (only the general Kasese denial); any CAR, Rwandan or Burundian October update; any
confirmed, probable or published suspected BDBV case in any of the nine neighbours 19–28 Oct; a tenth Kenyan case or a
Nigerian secondary case; confirmation that the Bulongo CTE or the Brazzaville electronic screening system is operational.

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| date | SitRep | cum cases | cum deaths | 24 h cases (by province) | 24 h deaths (community + CTE) | post-mortem confirmations | samples / positives | Δ check |
|---|---|---|---|---|---|---|---|---|
| Sun 18 Oct | N-0157 | 9,552 | 4,602 | 97 (NK 48, It 42, HU 7) | 41 = 30 + 11 | 30 | 500 / 97 (19.4 %) | previous anchor |
| Mon 19 Oct | N-0158 | 9,637 | 4,646 | 85 (It 43, NK 33, HU 6, Tshopo 2, **Nord-Ubangi 1**) | 44 = 29 + 15 | 29 | 514 / 85 (16.5 %) | ✓ national and all provinces |
| Tue 20 Oct | N-0159 | 9,704 | 4,687 | 67 (It 37, NK 29, Tshopo 1) | 41 = 23 + 18 | 23 | 462 / 67 (14.5 %) | ✓ |
| Wed 21 Oct | N-0160 | 9,765 | 4,727 | 71 (It 40, NK 27, HU 4) stated | 41 = 23 + 18 stated | 23 | 580 / 71 (12.3 %; NK 9.7 %) | **−10 cases / −1 death**: 9,704 + 71 = 9,775 but 9,765 printed; **Beni 553 → 552 while stating 9 new cases, Beni deaths 365 → 372 while stating 8**; Nord-Kivu +17 / +11 against stated 27 / 12. Ituri, HU and every other zone reconcile. Silent — no note in the text |
| Thu 22 Oct | N-0161 | 9,816 | 4,757 | 51 (It 27, NK 20, HU 4) | 30 = 12 + 18 | 12 | 545 / 51 (**9.4 %**; NK 7.2 %) | ✓ (lowest day and positivity since 17 Oct) |
| Fri 23 Oct | N-0162 | 9,876 | 4,803 | 60 (NK 29, It 28, HU 2, Tshopo 1) | 46 = 31 + 15 | 31 (NK 17 of 29) | 450 / 60 (13.3 %; the provincial lab lines sum to 435) | ✓ |
| Sat 24 Oct | N-0163 | 9,964 | 4,841 | 88 (It 44, NK 39, HU 5) | 38 = 26 + 12 | 26 | 512 / 88 (17.2 %) | ✓ (Mandima 20 in one day) |
| **Sun 25 Oct** | **N-0164** | **10,060** | **4,887** | **96 (NK 58, It 32, Tshopo 6)** | 46 = 40 + 6 | 40 (NK 27, It 13) | 479 / 96 (**20.1 %**; **NK 189 / 58 = 30.7 %**) | ✓ — **anchor** (Beni 35 of which 20 community deaths, Oicha 8, Kabondo 5; Ituri alert/contact data and Bafwasende not transmitted) |
| Mon 26 – Tue 27 Oct | N-0165/166 | not published | | | | | | |

"Δ check" = the change in the cumulative equals the SitRep's stated 24-hour count, nationally and per province and zone.
The exception is 21 Oct, where Beni's cumulative falls by one while nine new cases are stated (−10) and its deaths rise by
seven while eight are stated (−1): the stated counts sum to **518 / 286** for week 43 but the cumulative rises by **508 / 285**;
the run works on the **cumulative basis** because the forecasts are scored against the cumulative series
(`DATA_NOTE_BENI_REVISION` in the script). No "réconciliation", "validation", "mise à jour", "correction", "nettoyage" or
"rétro" appears in SitReps 158–164 (grep of the seven extracts; the only "corriger" is a −5 alert count at Nia-Nia). Headline
box and Tableaux 1–2 agree on every day (no 9,065-type seam this week). On the seven days, 184 of the 518 stated cases
(**35.5 %**) were post-mortem confirmations (28 % in week 42) and 184 of the 286 deaths (**64 %**) were community deaths (87 % on
25 Oct). Samples 3,542 (450–580/day; week 42 ≈ 3,150), positivity 9.4–20.1 %. The day-of-week profile over weeks 38–43
(printed by the script) is flat; the 88 / 96 weekend is a batch — Nord-Kivu 39 then 58 after 20–29 on the weekdays, with 27 of the
Sunday's 58 confirmed post mortem — not a Sunday effect.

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
| **2026-10-25 (wk43)** | **508** | **285** | **1.045** | **10,060** | **4,887** |

Weeks 30–37 are the corrected series from the previous runs' corrections registers. Weeks 38–42 are from the daily tables of
the earlier runs; week 43 is computed from the daily table above. The sd of the weekly log step over weeks 31–43 is **0.129**;
the last four steps are +0.24, −0.05, +0.05, +0.04. The INSP weekly table SE41 (11–17 Oct, Sunday–Saturday) prints 478 cases /
225 deaths against 434 / 222 the week before — the same series on a different week boundary — and zone-level Rt estimates
(Mandima 2.10, Bafwasende 2.84, Bunia 0.89, Beni 0.99, Katwa 0.86, Rwampara 0.72).

### 2.3 Provincial structure

| province | cum 25 Oct (cases / deaths) | wk40 | wk41 | wk42 | **wk43** | CFR |
|---|---|---|---|---|---|---|
| Ituri | 7,211 / 3,370 (28/36 HZ) | 268 | 245 | 266 | **251** (43, 37, 40, 27, 28, 44, 32) | 46.7 % |
| Nord-Kivu | 2,309 / 1,293 (17/34) | 188 | 182 | 173 | **225** (33, 29, 27, 20, 29, 39, 58; stated 235) | 56.0 % |
| Haut-Uélé | 436 / 190 (7/13) | 24 | 24 | 32 | **21** (6, 0, 4, 4, 2, 5, 0) | 43.6 % |
| Tshopo | 83 / 27 (7/23) | 7 | 9 | 14 | 10 (Kabondo 7, of which 5 on 25 Oct) | 32.5 % |
| Bas-Uélé | 13 / 4 (4/11) | 0 | 3 | 0 | 0 | 30.8 % |
| Sud-Kivu | 3 / 1 | 0 | 0 | 0 | 0 | no case since 29 May |
| Sud-Ubangi | 2 / 1 | 0 | 0 | 0 | 0 | no case since 22 Sep |
| Nord-Ubangi | 3 / 1 (Wapinda) | 0 | 0 | 2 | 1 (19 Oct) | second confirmed patient escaped HGR Wapinda (24 Oct) |

66 of 178 health zones affected (a Tshopo zone, Wanie-Rukula 1 / 1, appears in Tableau 2 while the headline still says 66);
36 zones reported ≥ 1 case in the week. Week-43 zone deltas on the cumulative basis (wk42 in brackets): **Beni 97** (66; 107 stated;
35 on the Sunday), **Mandima 96** (79), Bunia 54 (63), Mabalako 25 (12), Oicha 22 (10), Butembo 20 (15), **Mutwanga 20 (1)**,
Rwampara 18 (35), Katwa 17 (16), Wamba 14 (21), **Aru 13 (1)**, Lita 13 (4), Nizi 12 (14), Kalunguta 11 (4), Mambasa 9 (31),
**Tchomia 9 (0; silent 30 days before 18 Oct)**, Nia-Nia 7 (4), Kabondo 7 (1), Lubero 6 (1), Komanda 5, Mangala 5 (12),
Musienene 5, Pawa 5 (4), Vuhovi 1 (16), Bafwasende 1 (10), Isiro 1 (6), Mahagi 1 (0), Wapinda 1 (2); Kayna, Alimbongo, Goma,
Dungu and every Bas-Uélé, Sud-Kivu and Sud-Ubangi zone 0. Beni + Mandima = 38 % of the week; the Nord-Kivu–Ituri border belt
(Beni, Oicha, Mabalako, Mutwanga, Mandima, Mambasa, Komanda, Lita) = 56 %. The last two weeks' provincial mix (the descriptive
hotspot read used in §6) is Ituri 52 %, Nord-Kivu 40 %, Haut-Uélé 5 %, Tshopo 2 %, others < 1 %. WHO AFRO's 21-day comparison
(29 Sep–19 Oct vs 8–28 Sep): national +10.4 %, Nord-Kivu +22.6 %, Ituri +3.7 %, Haut-Uélé −1.2 %; incidence up in 31 zones,
down in 21; 16 zones silent for 21 days. The Nord-Kivu provincial coordination's own ledger (2,423 / 1,424 at 25 Oct) runs
**5 % above the INSP case table and 10 % above its death table** (last week 2 % / 6 %) — the national series is the one forecast.

### 2.4 Operational indicators, week 43 (INSP N-0158…N-0164)

- **Laboratory**: 3,542 samples over the seven days (~505/day), positivity 9.4–20.1 % nationally, Nord-Kivu 7.2 % (22 Oct) →
  **30.7 % (25 Oct)**, Ituri 11.6–17.1 %. 12 Nord-Ubangi samples (10 Wapinda, 1 Yakoma, 1 Bosobolo) "en cours d'expédition" to
  the Gbadolite laboratory (24 Oct). SE41 table: 61.2 % of validated alerts tested (3,301 / 5,394, 28 Sep–18 Oct).
- **Alerts**: 3,023–4,068 per day (1,839 on 25 Oct with Ituri and Nord-Ubangi "ND"); validated suspects 424–663/day;
  investigated 96–99 % early in the week, then **81.8 % (23 Oct), 88.4 %, 57.0 % (25 Oct: 107 not investigated, 100 of them in
  Nord-Kivu)**; **626 unverified Nord-Kivu alerts on 23 Oct** (972 carried from the day before); Sud-Ubangi ND on five days,
  Nord-Ubangi ND on four, Ituri ND on 25 Oct.
- **Contacts**: 77.8 % (19 Oct) → 79.7 → 84.8 → **89.1 % (22 Oct, with the Nord-Kivu denominator cut from 19,410 to 11,203 in a
  day)** → 88.4 → 87.1 → **81.6 % (25 Oct, five provinces transmitting, Ituri absent)**; Nord-Kivu 73.3–92.5 %, Ituri 86–94 %;
  named pockets Bunia 38.8 % (19), Lita 32.5 % (21), Bambu 28.0 % (22), **Kayna 0 of 330 and Manguredjipa 0 of 71 (24 Oct)**,
  Beni 71 %, Kalunguta 71 %; "no province reaches 95 %" every day. Africa CDC / AP (27 Oct): "about 80 % of new cases come from
  outside monitored contacts".
- **Community deaths**: post-mortem confirmations 29, 23, 23, 12, 31, 26, 40 (35.5 % of the week's stated cases; 52 % of
  Nord-Kivu's cases on 23 Oct, 47 % on 25 Oct); 64 % of the week's confirmed deaths were community deaths. Ituri EDS completion
  59–74 %, 21–23 failed EDS/day, 17–29 % of bodies at alerted deaths not swabbed, resistance at Bambu, Mangala, Fataki, Mandima;
  Nord-Kivu **44–57 EDS carried over every day** for lack of family consent, resistance Vuhovi, Musienene; Nord-Kivu rings
  opened 41–64 %, households decontaminated 31–53 %. No Ituri or Nord-Kivu PCI/EDS data in N-0164.
- **Beds**: Ituri 38–49 % occupancy (409 hospitalised on 25 Oct, 57–64 critical; blood "insuffisant" every day; 5–20 Mandima
  patients without food daily); **Nord-Kivu 81 → 88 % of treatment beds (25 Oct), suspect beds 85 → 97.9 % (188/192, 24 Oct)**,
  107–177 patients (24–35 %) managed outside CTE/CT, 6 zones without an ambulance, data completeness 79–93 %; **Beni CTE built
  for 20 holding 40** (provincial coordination, 25 Oct); Bas-Uélé 38–118 suspects isolated in non-CTE facilities, CTE Buta still
  under construction; Nord-Ubangi "ni CTE ni cadre d'isolement". National in isolation 1,029 → 1,130 → 1,008 (24 Oct; blank on
  25 Oct). Recoveries 2,550 → 2,684.
- **Security / access**: **Bafwasende (Tshopo): a nurse killed and a school director gravely injured by the population on
  24 Oct** (accused of poisoning water), the relay house burned, 3 confirmed patients fled care, the zone unable to transmit on
  25 Oct; threats at PK 15; PoC Butuhe closed since 26 Sep, PoC Avakubi non-functional; a decontamination team "échappé de
  justesse à une agression" at Musienene (22 Oct); 30–39 % refusing screening at PoC Pluto and PoC Nzebi (Mongbwalu); a
  confirmed patient escaped CTE Boma Mangbetu (23 Oct) and five confirmed of the Bolebole axis in the community; the second
  confirmed Nord-Ubangi patient escaped HGR Wapinda (24 Oct); insecurity in 17 health areas of Mambasa and Mandima;
  ex-AFC/M23 occupation slowing interventions at Alimbongo; a confirmed-positive body of a 1-year-old from Mutwanga intercepted
  in a shared taxi at PoC Kasindi (22 Oct).
- **Workforce**: Bunia actors' strike cited for low CREC completeness (20 Oct); "retard de paiement" of September primes in
  Ituri; **Nia-Nia response providers on an unlimited "grève sèche" since 23 Oct (surveillance, CREC, PCI suspended)**; Rwampara
  and Kasenyi (Tchomia CTE) renewed 48-hour ultimata on 24 Oct (no stoppage reported by the cutoff); Nord-Kivu health unions'
  14-day notice from 15 Oct (expires ~29 Oct, no governor reply found); HGR Katwa 18 of 178 staff absent; 72 of 97 partners
  still barred (no update); **MSF Elikiya CTE in Bunia closes 31 Oct** (already not admitting). Health-worker infections: 316
  cumulative (SE41; 3.5 % of cases); 2 at Mabalako (20 Oct), a CTE Météo nurse (Tshopo, 23 Oct), ~10 at the Ania reference
  centre (Aru), closed since ~20 Oct.
- **Vaccination / trials**: Ituri frontline Ervebo paused 19 Oct, resumed (1,613 by 23 Oct); Beni **stock exhausted at 600 of
  7,105** (20 Oct), no Nord-Kivu vaccination data 21–25 Oct; Bas-Uélé 1,735; Haut-Uélé "à l'arrêt" at 589. **TUMAINI ring
  trial launched 23 Oct in Bunia** (first participant; four vaccinated at launch, two rings in place). **Nothing here bends the
  forecast**: ring sizes are tiny and efficacy against BDBV is unknown.

### 2.5 Response context, 19–28 Oct (what could move *reported* counts in the window)

- **Detection-suppressing** (argue for an artefact share in any dip and for lumpy catch-up later): the Nord-Kivu unions'
  strike notice expiring ~29 Oct (Beni–Butembo–Lubero, the province producing 44 % of cases; no reply from the governor found)
  — the single largest downside shock for the +1/+2 windows; the Nia-Nia strike (a 5–10-case/week zone); the Rwampara / Kasenyi
  ultimata; Bafwasende's non-transmission after the killing; Ituri's alert/contact sections absent from N-0164; 107
  uninvestigated suspects on 25 Oct; the Nord-Kivu entry ban from Ituri (19–26 Oct; no extension found); the 72 barred
  partners; the −10 Beni revision. These keep `P_SHOCK` at 0.15.
- **Detection-raising**: the Nord-Kivu provincial ledger 114 cases / 131 deaths above the national table (a backlog that may
  enter the INSP series); WHO's team in Mangina since ~8 Oct (community-death catch-up visible in Beni's 35 on 25 Oct); Biakato
  and the 26-lab network (> 5,000 samples/day capacity); Nizi and Mandima EDS reinforcement; Gbadolite PCR for Nord-Ubangi. None
  is large enough to impose an ascertainment trend (§9.2).
- **Transmission-raising**: Nord-Kivu at 88 % bed occupancy with 24–35 % of confirmed patients outside standardised structures
  and the Beni CTE at double capacity; Mutwanga at 49 confirmed (MCZ) with Kasindi town at 20 and no CTE until Bulongo is
  built; Aru's health-centre cluster (~10 health workers); Alimbongo (19 / 14) in ex-M23 territory with closed facilities; 43
  Nord-Kivu patients discharged against medical advice (cumulative); Kayna 0 of 330 contacts seen; Bafwasende's fugitives;
  "80 % of new cases outside monitored contacts"; Beni/Mangina school clusters.
- **Transmission-lowering / neutral**: Rwampara, Mambasa, Wamba, Mangala, Vuhovi, Bafwasende and Isiro falling week on week;
  Bas-Uélé, Sud-Kivu, Sud-Ubangi silent; 16 affected zones silent for 21 days (WHO AFRO SitRep 23); the Nord-Kivu movement
  restrictions of 19 Oct (passenger caps, gatherings, burials ≤ 20) acting with a lag; Uganda's 25 Oct measures (no effect on
  DRC counts).

---

## 3. Corrections register and evaluation of the previous run (2026-10-21)

**One correction, of ten cases and one death, silent, inside the week.** N-0160 (21 Oct) reduces Beni's cumulative by one case
while stating nine new ones and raises its deaths by seven while stating eight; no later SitRep restores them. The previous
anchor (9,552 / 4,602) is confirmed unchanged by N-0158's arithmetic (9,552 + 85 = 9,637) and by ECDC / US CDC / INRB-UMIE. No
other revision: every other daily delta 158 → 164 reconciles nationally, per province and per zone.

**Scoring the 2026-10-21 forecast against week 43 (realised 508 / 285; anchor 10,060 / 4,887):**

| | forecast median | realised | ratio | 50 % band | 80 % band | 90 % band |
|---|---|---|---|---|---|---|
| +1 new cases | 480 | 508 | **1.058** | 421–547 (inside) | 373–615 | 345–664 (inside) |
| +1 new deaths | 229 | 285 | **1.245** | 200–264 (**outside**) | 176–297 (inside; above hi70 = 283) | 163–320 (inside) |
| +1 cumulative cases | 10,032 | 10,060 | — | 9,973–10,099 (inside) | | 9,897–10,216 (inside) |
| +1 cumulative deaths | 4,831 | 4,887 | — | 4,802–4,866 (**outside**) | 4,778–4,899 (inside) | 4,765–4,922 (inside) |
| turning point, cases +1 | continued 0.56 / peak 0.22 / reacc 0.22 | r = log(508/479.1) = +0.059 → `continued_trend` (plateau persists) | | | | |
| turning point, deaths +1 | continued 0.53 / peak 0.20 / reacc 0.27 | r = log(285/224.6) = **+0.238 → `reacceleration`** (given 0.27) | | | | |
| spillover +1 | ANY imported 0.252, Uganda 0.196 | no neighbour reported a confirmed case by the cutoff (Kenya's last case 20 Oct, Nigeria no secondary case; both outside the neighbour set) | | | | |

The case call — a volatile plateau around ~480 with the growth prior near zero — was realised for the third week running,
this time on the high side (ratio 1.06, the no-change null's error of 22 beating the forecast's 28). The death call missed its
50 % band: the model centred deaths at 0.48 of lagged cases with a logit sd of 0.12, and the week printed 0.57 — the
community-death share rose back to 64 % and 35.5 % of the week's cases were confirmed post mortem, i.e. the surveillance
system found more of the week's deaths (and found cases *as* deaths), which raises the reported ratio without any change in
lethality. The published model's one-week forecast made 10 Oct is not comparable to this week (its data cut jumped to 24 Oct);
its one-week-back validation (fit frozen a week earlier) had 461 cases against 440–804 and 267 deaths against 197–325 for the
Friday-ending week to 23 Oct, cases near its lower bound, i.e. its case stream still runs high (pooled bias +0.40 across
releases, 1-week 90 % coverage 0.87).

**What changes as a result** (§4.1): (i) the plateau regime and the level blend are kept; (ii) the growth-prior window is
widened to the whole plateau (`TREND_WEEKS` 5 → 6: 475, 383, 487, 463, 486, 508 → +0.029/week), because the five-week window
now starts on the strike-depressed week 39 and reads its rebound plus three small rises as +0.056/week; (iii) the death
noise widens (`NB_SIZE_DEATHS` 60 → 50, `DCR_SD_LOGIT` 0.12 → 0.15) and the four-week ratio mean carries week 43 (0.479 → 0.507);
(iv) `P_SHOCK` stays 0.15 and `G_LONGRUN` stays 0 (the model's Rt median is 1.04 on fresh data); (v) Spillover re-weights the
realised exports (2.6 → 1.9 weighted events), retires the Kampala-transit exposure, fades the Kasindi one, and introduces the
border-belt proximity multiplier (§6); (vi) Underreporting takes the model's refreshed ascertainment and the SE41 alert-test
coverage (61 %); (vii) Late reporting takes the model's refreshed 7-day share (0.52–0.58) and a slightly larger backlog share.

### Track record at +1, weekly-new cases, now thirteen runs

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
| **wk43** | **508** | **480** | **1.06** |

Geometric-mean realised/forecast **0.973**, log-sd **0.190** (was 0.966 / 0.205). The 90 % bands have contained 12/13 at +1 and
the 50 % bands 9/13. The empirical log-sd implies a 90 % half-width of 1.645 × 0.19 = 0.31 in log space; this run's model-based
+1 band is ×0.72–1.38 of the median (log half-width ≈ 0.33), i.e. matched to the empirical error, slightly wider. Directionally,
the no-change null has now beaten seven of thirteen calls; the three "no change" forecasts of the series (runs 10-07, 10-14,
10-21) are its three most accurate.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = 0.7 × 508 + 0.3 × 486 = **501.4** (`LEVEL_WEIGHTS = (0.7, 0.3)`); `level_deaths` = 0.7 × 285 +
   0.3 × 221 = 265.8. Judgment call: "now" is a blend rather than the latest week because week 43 closes with an 88 / 96
   Saturday–Sunday pair (a Nord-Kivu post-mortem batch, §2.1) after a 51–71 Tuesday–Friday; the last three weeks' mean (486)
   sits below the blend, the Monday–Friday run-rate of week 43 (65/day = 455/week) below that, the weekend pair (92/day) far
   above. The same weights apply to deaths, where the blend (266) sits above the ratio-implied level (§4.1 step 4), which is
   what makes the death turning-point tails asymmetric (§5).
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × OLS slope of log(weekly cases) over the last TREND_WEEKS = 6
   weeks` = 0.5 × (+0.0286) = **+0.014**. The script prints the slope for every window: 3-week +0.046, 4-week +0.018, 5-week
   +0.056, **6-week +0.029**, 7-week −0.004; the two-week end-point slope is +0.046. The rule written into the script: the trend
   window is the current regime, never shorter than the regime's lowest point plus its rebound — the regime began when the
   series left the 570–590 level in week 38, so the window is six weeks. Every shorter window reads upward because the last
   three weeks rose 463 → 486 → 508; the six-week slope says the drift is +3 %/week (doubling time ~24 weeks), a fifth of
   the one-step noise.
   - `SHRINK_TREND = 0.5`: the no-change null has beaten seven of thirteen directional calls.
   - `G0_SD = 0.13`: the sd of the weekly log step over weeks 31–43 is 0.129; the OLS slope averages six weeks.
   - `PHI = 0.70`, `G_LONGRUN = 0.0` (unchanged): the published model, now on data to 24 Oct, has Rt median **1.04** (30 %
     0.91–1.04, 90 % 0.72–1.27), growth −0.007 to +0.003 per day (30 %), Rt projected to 30 Oct 0.99, P(R > 1) 36 % in Ituri
     (49 % of cases), 47 % in Nord-Kivu (44 %), 43 % in Haut-Uélé, 61 % in Tshopo, 74 % in Nord-Ubangi; WHO AFRO reads "a modest
     upward trend"; UKHSA "high and fluctuating"; WHO DON 622 "sustained, high-level transmission". The direction of the
     long run is not earned by either reading, so the attractor stays zero; the drift enters through `g_0` only.
   - `G_INNOV_SD = 0.10`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic median path is g = +0.010, +0.007, +0.005, +0.003 → cumulative factors 1.010, 1.017, 1.022, 1.026 →
   **506, 510, 513, 514** expected cases; the simulated medians (504, 507, 510, 510) sit 0.5–1 % below it because the
   negative-binomial and shock mixtures are right-skewed around the mean.
3. **Observation noise.** Reported weekly counts are negative-binomial around the path mean with `NB_SIZE_CASES = 80`
   (CV ≈ 0.11 at 500/week; daily counts ranged 51–96 this week and 40–97 last week) and a **reporting-shock mixture**:
   with probability `P_SHOCK = 0.15` a week's reported count is multiplied by `exp(N(0, SHOCK_SD = 0.22))` — the 22 Jul WHO
   batch, the 22 Aug incomplete day, the 26 Sep Mandima dump, the unpublished 3 Oct day (102), the 40 / 97 pair of 17–18 Oct, the
   −1 seam of 12 Oct, the −10 Beni revision of 21 Oct and the 88 / 96 pair of 24–25 Oct are the precedents, and the +1/+2 windows
   carry the named one-off events of §2.5 (the Nord-Kivu unions' notice, the Nia-Nia strike, the Rwampara / Kasenyi ultimata,
   Bafwasende's non-transmission, Ituri's missing sections on the suppressing side; the Nord-Kivu provincial backlog of 114
   cases, Mangina/Beni catch-up and the laboratory network on the other). The shock is symmetric: the suppressing and raising
   events are of similar size and neither is certain.
4. **Deaths.** Reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`, negative-binomial
   with `NB_SIZE_DEATHS = 50` (was 60), where `dcr` is logit-normal around `DCR_MEAN = 0.507` (the last four weeks' deaths
   divided by the same lagged mix: 0.497, 0.494, 0.462, **0.570**) with `DCR_SD_LOGIT = 0.15` (was 0.12) and no drift
   (`DCR_DRIFT_PER_WEEK = 0`). `DCR_LAG_WEIGHT = 0.35` because roughly a third of a week's confirmed deaths are deaths in care of
   cases confirmed earlier (community deaths, 64 % of the total, are confirmed and counted as cases on the same day). No drift:
   Nord-Kivu (CFR 56 %) rising to 44 % of new cases and the community-death share back up to 64 % push the ratio up, but the
   four-week mean already carries week 43, the published model's delay-corrected confirmed CFR is 47.0 %, and the 0.57 week is
   read as partly a community-death catch-up (the post-mortem share of cases jumped 28 % → 35.5 %) that reverts toward the mean,
   as week 33's 0.57 (364 deaths) reverted to 0.54 and 0.52. The +1 death median is therefore **253**, 11 % below the week-43
   count and 5 % below the blended level; the 80 % band (192–333) covers a repeat of 285.
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution, i.e. the bounds of
the central q % interval; `median` is the 0.5 quantile. Counts are rounded to integers after quantile extraction and the
ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 | 362 | 441 | **504** | 573 | 695 |
| cases | new | +2 | 313 | 417 | **507** | 616 | 816 |
| cases | new | +3 | 271 | 394 | **510** | 659 | 955 |
| cases | new | +4 | 234 | 371 | **510** | 703 | 1,108 |
| cases | cumulative | +1 | 10,422 | 10,501 | **10,564** | 10,633 | 10,755 |
| cases | cumulative | +2 | 10,771 | 10,938 | **11,076** | 11,235 | 11,517 |
| cases | cumulative | +3 | 11,074 | 11,355 | **11,592** | 11,884 | 12,408 |
| cases | cumulative | +4 | 11,337 | 11,746 | **12,110** | 12,581 | 13,455 |
| deaths | new | +1 | 177 | 219 | **253** | 293 | 360 |
| deaths | new | +2 | 157 | 209 | **254** | 309 | 409 |
| deaths | new | +3 | 137 | 199 | **256** | 329 | 475 |
| deaths | new | +4 | 119 | 188 | **257** | 350 | 542 |
| deaths | cumulative | +1 | 5,064 | 5,106 | **5,140** | 5,180 | 5,247 |
| deaths | cumulative | +2 | 5,252 | 5,332 | **5,399** | 5,477 | 5,612 |
| deaths | cumulative | +3 | 5,417 | 5,547 | **5,660** | 5,795 | 6,040 |
| deaths | cumulative | +4 | 5,561 | 5,753 | **5,923** | 6,136 | 6,537 |

(The CSV carries all nineteen quantile columns; the five shown are the ones a reader checks first.)

**Why this path.** Six weeks of oscillation between 383 and 508 around a mean of ~467, the last three rising by 4.5 % a week
but all within one noise sd of each other; a Tuesday–Friday run-rate (58/day) below the level and a weekend batch (92/day) far
above it; positivity swinging 9–20 % on flat sample volume; Rt at 1.04 in the published model with Ituri (49 %, P(R > 1) 36 %)
easing and Nord-Kivu (44 %, 47 %) pulling up but capacity-bound; and the field reads — "renewed intensification" (WHO AFRO
SitRep 23), "sustained, high-level transmission" (DON 622), "high and fluctuating" (UKHSA) — which this run treats as a
plateau with a mild upward drift and widening geography (Aru, Mutwanga, Tchomia, Kabondo re-activated; 36 zones with a case
in the week). Against the published model's one-week median of 560 (90 % 414–761, for the Friday-ending week 24–30 Oct, made on
data to 24 Oct): that stream's case medians have run high at every release (bias +0.40) and its own one-week-back validation
put the realised count near its lower bound, so its central value is not adopted; its Rt interval is what sets `G_LONGRUN`, and
its 90 % interval overlaps this run's (362–695) almost entirely. The four-week increment median is **2,050** cases (90 %
1,277–3,395) against the flat-at-501 null of 2,006 and the previous run's 1,948.

**Interval width across horizons.** The 90 % band on new cases is ×0.72–1.38 of the median at +1 and ×0.46–2.17 at +4:
the growth-rate random walk compounds (the sd of the cumulative log-growth grows roughly as √k × 0.10 on top of the g₀
uncertainty of 0.13), while the observation-noise share of the width is roughly constant. For cumulative counts the
*relative* width narrows with the anchor in the denominator (10,422–10,755 at +1 is ±1.6 %; 11,337–13,455 at +4 is ±9 %)
even as the absolute width grows, because the anchor is observed this week (no imputation ambiguity). Deaths are wider in
relative terms (×0.70–1.42 at +1) than cases because of the smaller NB size and the ratio uncertainty. The bands are
near-symmetric in log space; no skew is imposed beyond the mixtures' own.

**Reported death-to-case relationship.** The implied cumulative CFR drifts 48.6 % → 48.9 % (5,923 / 12,110 at +4): the
weekly death/case ratio path (0.51) is held flat, inside the observed range 0.46–0.57 of the last four weeks and above the
longer-run 0.48, so the reported CFR creeps up slightly rather than reverting to the pre-week-43 value.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases**: 475 → 383 → 487 → 463 → 486 → 508; log steps −0.22, +0.24, −0.05, +0.05, +0.04; six-week OLS slope
  **+0.029/week** (five-week +0.056, four-week +0.018, three-week +0.046, seven-week −0.004); the published model's growth rate
  at 24 Oct is −0.007 to +0.003 per day (30 % CrI; 90 % −0.023 to +0.018), Rt 1.04 (0.72–1.27), i.e. a doubling time of ~24
  weeks on the six-week slope and undefined (straddling zero) in the model. Positivity 9.4–20.1 % on ~505 samples/day, alerts
  3,000–4,100/day, validated suspects 424–663/day. **Current regime: plateau** with a mild upward drift (volatile, 383–640 for
  thirteen weeks; three consecutive +4.5 % steps are each a third of one noise sd).
- **New deaths**: 222 → 192 → 224 → 233 → 221 → 285; log steps −0.15, +0.15, +0.04, −0.05, **+0.25**; six-week OLS slope
  +0.049/week; the death series lags cases by roughly a week (35 % of a week's deaths are in-care deaths of earlier-confirmed
  cases) and is noisier (daily 30–46 this week); week 43's 0.57 ratio is the highest since week 33, driven by community-death
  confirmations (64 % of deaths; 87 % on 25 Oct). **Current regime: plateau** — one week above the band after five inside it
  is a step whose repeat is uncertain (the week-33 precedent reverted).

`TP_CURRENT_REGIME = "plateau"` for both metrics.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 simulated paths of the *new* reported series (never the cumulative) and
assigns the path at each horizon to exactly one regime by the **net log change at the end of +k relative to now**,
`r_k = log(new_+k / level_now)` with `level_now` = 501.4 (cases) / 265.8 (deaths):

| regime | rule (plateau regime) | reading |
|---|---|---|
| `reacceleration` | `r_k > +TP_PLATEAU_BAND` (= +0.15, i.e. > 583 cases / > 309 deaths) | net upward: the week ends materially above today's level |
| `peak_decline` | `r_k < −0.15` (< 432 cases / < 229 deaths) | net downward: the plateau breaks into a decline |
| `plateau` | `|r_k| ≤ 0.15` **and** an intermediate week left ±`TP_EXCURSION_BAND` (= ±0.30, i.e. < 371 or > 677 cases) | up-then-down / down-then-up: a substantial excursion that nets to zero |
| `continued_trend` | `|r_k| ≤ 0.15` with no such excursion | the plateau simply persists |

`any_substantial_change = reacceleration + plateau + peak_decline`; `continued_trend = 1 − any_substantial_change`.
Components are rounded to two decimals first and the aggregates are formed from the rounded components, so the identities
hold exactly in the CSV. `TP_PLATEAU_BAND = 0.15` is tied, as in every previous run, to the reported series' own one-step
noise (sd of the weekly log step 0.129); `TP_EXCURSION_BAND = 0.30` is two noise sds. At +1 there is no intermediate week, so
`plateau` is 0 by construction and every inside-band path is `continued_trend`. Probabilities are point-in-time (the
classification is re-done at each horizon), so they need not be monotone in k.

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.57 | 0.43 | 0.00 | 0.21 | 0.22 |
| cases | +2 | 0.37 | 0.63 | 0.03 | 0.29 | 0.31 |
| cases | +3 | 0.25 | 0.75 | 0.06 | 0.33 | 0.36 |
| cases | +4 | 0.18 | 0.82 | 0.07 | 0.36 | 0.39 |
| deaths | +1 | 0.51 | 0.49 | 0.00 | 0.31 | 0.18 |
| deaths | +2 | 0.34 | 0.66 | 0.06 | 0.35 | 0.25 |
| deaths | +3 | 0.21 | 0.79 | 0.10 | 0.38 | 0.31 |
| deaths | +4 | 0.13 | 0.87 | 0.12 | 0.40 | 0.35 |

**Reading.** At +1 the median case path (504) sits on the level (501), so the ±15 % band (432–583) holds 0.57 of the paths and
the two tails split the rest almost evenly (0.21 / 0.22, the upward tail a hair larger because of the +0.014 drift prior): one
more week of this series is as likely to break the plateau downward (a Nord-Kivu strike from 29 Oct, Nia-Nia and Bafwasende
dark, Rwampara/Mambasa/Wamba fading, a quiet weekend) as upward (Beni/Mangina/Mabalako/Oicha, the Nord-Kivu backlog entering,
Mutwanga and Aru compounding, a Sunday like the last one). By +4 the compounding random walk has carried 0.75 of the paths
out of the band in one direction or the other (0.36 / 0.39), `plateau` (excursion-and-return) reaches 0.07, and
`continued_trend` falls to 0.18 — the arithmetic statement that a six-week-old plateau in a series with 13 % weekly noise is
not expected to still look like one four weeks on. **Deaths are asymmetric the other way**: `peak_decline` 0.31 against
`reacceleration` 0.18 at +1, because the death level (265.8, which carries 70 % of the 285 week) sits 5 % above the +1 death
median (253): the ratio path uses the four-week mean 0.507, below week 43's own 0.570, so a reversion of the community-death
catch-up reads as a net fall from "now" even though the +1 median is above every earlier week of the plateau. The smaller
NB size (50) and the wider ratio sd (0.15) add spread, which is why deaths leave the band faster than cases at +2…+4. Last run
the same asymmetry ran the other way (deaths `reacceleration` 0.27) because week 42's ratio was below its four-week mean.

**Against last run**: `any_substantial_change` for cases moves 0.44/0.64/0.76/0.83 → **0.43/0.63/0.75/0.82**; for deaths
0.47/0.64/0.77/0.85 → **0.49/0.66/0.79/0.87**. The case tails stay symmetric; the death tails flip sign for the reason above.

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every Numbers path, a weekly importation hazard per neighbour and integrates it:

- **Base rate** `base = (SPILL_PRIOR_EVENTS + SPILL_OBS_EVENTS) / (SPILL_PRIOR_CASES + SPILL_OBS_CASES)` = (2 + 1.9) /
  (3,470 + 7,760) = **3.47 × 10⁻⁴ export events per DRC confirmed case** (was 4.29 × 10⁻⁴) — a Gamma-Poisson posterior mean.
  Prior: the Kivu 2018–20 outbreak produced two export events to Uganda in 3,470 cases. Likelihood: this outbreak has produced
  **1.9 weighted events** (was 2.6) over the ~7,760 confirmed cases since Uganda's last import (16 Jul; cumulative ~2,300 then
  → 10,060 now): the Kenyan resident of DRC (Beni → Kampala 2 Oct → Nairobi 3 Oct, confirmed 6 Oct, index of a nine-case cluster
  whose last case was reported 20 Oct; weight 1.0); the **Nigerian case confirmed in Abuja on 20 Oct, weight 0.9 → 0.5** — she was
  in Uganda (Kansanga, Kampala) from 16 Sep to 3 Oct, her virus differs from the Kenyan index's "by only one mutation" (Nigeria's
  minister, 23 Oct), Switzerland says she was infected "whilst travelling to Uganda", WHO, Africa CDC and Nigeria have "no
  verified information" of a DRC visit, her travel documents show none, and relatives from West Nile "who had been to Congo"
  visited her in Kampala; she is an export of this outbreak's virus, but half the probability now sits on a linked secondary
  infection on Ugandan soil rather than an independent DRC export; and the confirmed Mutwanga patient who crossed into Uganda
  and died there (Mutwanga MCZ, 12 Oct), **weight 0.7 → 0.4** after Uganda's Health Minister said on 26 Oct that Kasese District
  has "no confirmed cases or deaths, dismissing reports to the contrary" (not an explicit denial of this patient; no Ugandan
  source has named him). Uganda's own May–July episode (15 imported + 5 locally acquired confirmed cases, outbreak over 27 Aug)
  is *not* counted in the likelihood because it was concurrent with the DRC declaration; it is what defines Uganda's
  destination share and onward-transmission probability.
- **Current weekly hazard** `H_i,now = base × level_cases × SPILL_DEST_SHARE_i × SPILL_PROXIMITY_i`, so Uganda's is
  3.47e-4 × 501.4 × 0.55 × 1.3 = **0.124/week** (a 39 % four-week cumulative probability on a flat DRC path before the realised
  exposures; last run 0.103/week). On each path the hazard scales with the simulated national weekly cases (`new_c /
  level_cases`); the provincial mix is held at its current value (the descriptive border shares from `BORDER_PROVINCES` are
  Uganda 0.64, Rwanda 0.14, South Sudan 0.09, Tanzania 0.03, Zambia 0.02, Burundi 0.02, Angola 0.02, CAR 0.01, RoC 0.003).
- **Border-belt proximity multiplier** (`SPILL_PROXIMITY`, **new this run**; 1.0 unless named). The hazard is proportional to
  *national* weekly cases, so a change in *where* the cases are relative to a border is invisible to it; this factor carries
  what changed inside the national count. The script computes the border belt's share of national incidence from
  `BORDER_BELT_WEEKLY` (zones touching the border): Uganda's belt (Mutwanga, Aru, Mahagi, Ariwara, Tchomia) went from
  **0.4 % of national incidence in week 42 to 8.5 % in week 43** (Mutwanga 1 → 20, Aru 1 → 13, Tchomia 0 → 9, Mahagi 0 → 1);
  South Sudan's (Aru, Dungu, Watsa) 0.2 % → 2.6 %; CAR's (Wapinda, Dakwa, Yakoma, Bosobolo) 0.4 % → 0.2 % in confirmed cases but
  with a confirmed patient at large and suspects in two river-border zones. The multipliers are **Uganda 1.3, CAR 1.3, South
  Sudan 1.1**, deliberately far below the belt's own ratio: Uganda's 25 Oct measures (non-essential travel barred, trucks and
  humanitarian only, self-paid 21-day quarantine, transit ban for anyone with DRC travel) cut the flow that the belt feeds,
  while raising the probability that what does cross is detected and confirmed; Kasindi's 20 confirmed sit at a crossing that
  has been cargo-only since late May (illegal crossings continue: the Kenyan index "crossed from the DRC into Uganda
  illegally"); the Aru cluster is a health-centre cluster now closed; CAR's surveillance is weak enough that an escaped
  patient could cross undetected (which lowers the *confirmed* importation probability even as it raises the true one).
- **Destination shares** (`SPILL_DEST_SHARE`, sum to 1 over the nine neighbours plus "other"):

| destination | share (was) | rests on |
|---|---|---|
| Uganda | 0.55 (0.50) | the only neighbour with realised precedent (2019 ×2; 2026 ×15 imports) and the staging country of both October exports; Mutwanga HZ at 49 confirmed (MCZ, 26 Oct; INSP 44), **Kasindi commune 20 confirmed / 12 deaths against 5 on 12 Oct and 9 on 20 Oct**, "La Frontière" health area 9 / 6, no CTE until Bulongo is built; a confirmed-positive body in a shared taxi intercepted at PoC Kasindi; **Aru 12 → 25 cumulative** with ~15 cases at the Ania centre on the West Nile border; shaded by Mpondwe cargo-only, the 25 Oct measures and the fact that both October exports were *confirmed* outside the neighbour set. **Up** because the two air exports now look like one linked cluster (one mutation apart, both through Entebbe on 3 Oct), which halves the evidence for a separate "other" channel |
| other | 0.11 (0.15) | Kenya-type and Nigeria-type air exports and medevacs: one or two realised events in four weeks |
| South Sudan | 0.09 (0.09) | Aru / Ania near the Uganda–South Sudan tri-border; Wamba 14, Pawa 5; Dungu silent; 5 uninvestigated suspects in Watsa; SIMEX 19–24 Oct done, readiness 72.5 % (65 %), 23 of 23 alerts negative; Nimule deferred |
| Central African Republic | 0.08 (0.07) | **the second confirmed Nord-Ubangi patient escaped HGR Wapinda (24 Oct), still sought on 26 Oct**; a suspect isolated at Bosobolo, a Yakoma family refusing isolation — both Ubangi-river zones facing CAR; the province has no CTE or isolation space, alert data "ND"; Bas-Uélé (Dakwa) silent; Priority 1B; Africa CDC names CAR among the most at risk |
| Rwanda | 0.06 (0.065) | Goma–Gisenyi very high volume but restricted (30-day entry ban live; unofficial restrictions since 10 Oct); Goma no case in October; Kayna 0 of 330 contacts seen but no case; Alimbongo 19 / 14 in Lubero (ex-M23 area) is the nearest active focus; Sud-Kivu silent |
| Republic of the Congo | 0.04 (0.04) | Ubangi river corridor from Nord-Ubangi (escaped patient, Yakoma/Bosobolo suspects) and Sud-Ubangi (silent); Brazzaville Beach / Maya-Maya screening; Priority 1B |
| Burundi | 0.03 (0.035) | Sud-Kivu silent since 29 May; Kavimvira / Kalundu / Baraka PoEs have no isolation facility (INSP, 24 Oct); Priority 1B; AU chair, no October item |
| Tanzania | 0.02 (0.025) | Priority 2; CMO 21 Oct "no Ebola in Tanzania"; Travel Advisory 18 retained; the Kenyan cluster closed |
| Zambia | 0.01 (0.0125) | Priority 2; four alerts Jul–Sep all negative; no affected province within 1,000 km |
| Angola | 0.01 (0.0125) | Priority 2; distant |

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
  - Kampala transit of the Kenya index (2–3 Oct): **retired** (was 0.015) — Uganda's 60 contacts completed 21 days and were
    discharged.
  - **Nigeria case / possible Ugandan acquisition**: P(infected in Uganda) raised 0.10 → ~0.5 (Swiss statement; genomic link;
    the West Nile relatives) × P(the undetected chain that infected her yields a Uganda-confirmed case by +4) lowered 0.35 →
    ~0.08 (her own Uganda contacts' 21-day window from 3 Oct closed ~24 Oct with no case; the source chain would be three
    generations on with nothing detected; Uganda is tracing her phone contacts, "especially Congolese numbers") = **0.04**
    (was 0.035), timing (0.35, 0.65, 0.85, 1.00).
  - Kasindi escapee: import component **0.02** (was 0.05), timing (0.50, 0.80, 1, 1); local component **0.02** (was 0.06): two more
    weeks with no Ugandan confirmation, the Kasese denial, and an unsafe burial ~10 Oct would have produced detectable secondary
    cases by now.

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.157 / 0.282 / 0.384 / 0.465 | 0.038 / 0.094 / 0.140 / 0.175 |
| Central African Republic | 0.018 / 0.037 / 0.056 / 0.075 | 0.003 / 0.011 / 0.020 / 0.028 |
| South Sudan | 0.017 / 0.035 / 0.053 / 0.071 | 0.003 / 0.011 / 0.019 / 0.027 |
| Rwanda | 0.011 / 0.021 / 0.033 / 0.044 | 0.001 / 0.004 / 0.006 / 0.009 |
| Republic of the Congo | 0.007 / 0.014 / 0.022 / 0.030 | 0.001 / 0.004 / 0.007 / 0.010 |
| Burundi | 0.005 / 0.011 / 0.016 / 0.022 | 0.001 / 0.003 / 0.005 / 0.007 |
| Tanzania | 0.004 / 0.007 / 0.011 / 0.015 | 0.000 / 0.002 / 0.003 / 0.004 |
| Zambia | 0.002 / 0.004 / 0.006 / 0.007 | 0.000 / 0.001 / 0.001 / 0.002 |
| Angola | 0.002 / 0.004 / 0.006 / 0.007 | 0.000 / 0.001 / 0.001 / 0.002 |
| **ANY_NEIGHBOUR** | **0.211 / 0.372 / 0.495 / 0.589** | **0.047 / 0.126 / 0.192 / 0.246** |

**How the DRC trajectory enters each neighbour's number.** Every hazard is proportional to the simulated national weekly
cases on that path, so the flat central path leaves the four-week cumulative hazard at its current-level value and the
`reacceleration` tail (0.22–0.39 of paths) is where most of the importation mass sits; the `peak_decline` tail lowers it.
Uganda is driven by Nord-Kivu + Ituri (Beni, Mabalako, Oicha; Mutwanga/Kasindi at the crossing; Aru and Tchomia on the Lake
Albert / West Nile side), Rwanda by southern Nord-Kivu (Kayna silent, Alimbongo active) and Sud-Kivu (silent); South Sudan by
Haut-Uélé (Wamba, Pawa) and northern Ituri (Aru); CAR and RoC by Nord-Ubangi, Bas-Uélé and Sud-Ubangi. Uganda's numbers
decompose as: base hazard 0.124/week (0.117 at +1 → 0.392 at +4 on a flat path) ⊕ Kasindi import 0.01 → 0.02 ⊕ Kasindi local
0.01 → 0.02 ⊕ Nigeria-chain residual 0.014 → 0.04.

**What moved versus last run.** Uganda's `imported_case` falls at +1 (0.196 → **0.157**) and is nearly unchanged at +4
(0.482 → **0.465**): the realised exposures that carried a fifth of last week's +1 (Kampala transit 0.012, Kasindi 0.06,
Nigeria residual 0.01) are closed or faded, while the base hazard rose 20 % (proximity 1.3 and share 0.55 outweighing the
lower base rate). `ANY_NEIGHBOUR` imported_case at +4 is 0.59 (last run 0.61); CAR rises 0.060 → 0.075 on the Wapinda escape;
South Sudan 0.076 → 0.071 (lower base rate, higher proximity); every other neighbour is within ±0.01 of last run. **Drivers
not assessed**: any Ugandan statement naming the Kasindi patient (none exists); Uganda-side contact numbers for the Nigerian
case or for the West Nile relatives; the outcome of the Africa CDC ministers' meeting (28 Oct); whether the Wapinda escapee
has been found or has crossed the Ubangi; IOM flow monitoring after week 37; any neighbour alert-tested counts for October
other than South Sudan's 23; per-country readiness scores (only South Sudan's 72.5 % and the WHO AFRO tiers are published).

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
| epiforecasts `p_drc_national` (confirmed-pipeline ascertainment) | 0.58 (was 0.56) | 0.50 | 30 % CrI 0.530–0.628, 60 % 0.469–0.705, 90 % 0.381–0.841; cumulative infections 14,202–29,642 (90 %), "1.4–3.0× the 9,876 confirmed" (release v3.1.0, data cut 24 Oct) |
| epiforecasts onset-triangle ascertainment | 0.40 (was 0.37) | 0.55 | "median modelled onset ascertainment" 90 % 0.27–0.557 |
| MoH "confirmed = one third of all cases" | 0.35 | 0.60 | AP, 13 Oct; no newer statement |
| chain visibility | 0.36 (was 0.38) | 0.60 | Africa CDC / AP (27 Oct): "about 80 % of new cases come from outside monitored contacts" (benchmark ≥ 95 %; "> 70 %" on 6–11 Oct); contact follow-up 77.8–89.1 % with denominators jumping by thousands in a day; Kayna 0 of 330, Manguredjipa 0 of 71; Bunia 26 % (18 Oct); 35.5 % of week 43's cases confirmed post mortem (28 %) |
| alert cascade | 0.50 (was 0.55) | 0.50 | INSP SE41: **61.2 % of validated alerts tested** (3,301 / 5,394; MMWR had 72 % for Jul–Aug) × ~0.75 share of true cases that raise an alert; WHO AFRO: 48 % of investigated suspects isolated < 24 h; 107 suspects not investigated on 25 Oct, 626 unverified Nord-Kivu alerts on 23 Oct; Nord-Kivu 188 suspects / 124 sampled (22 Oct); Nia-Nia surveillance suspended; Bafwasende not transmitting |
| CFR coherence | 0.60 (was 0.62) | 0.50 | observed confirmed CFR 48.6 %, delay-corrected 47.0 % (43.4–51.0), the model's structural CFR 52.2 % (40.7–63.3) vs the HCW cohort 28 % and historical BDBV 30–50 %; given death reporting ~0.8, a true CFR of 35–45 % implies rr_c ≈ 0.6–0.75; week 43's 0.57 ratio widens the gap |

**Deaths** (`UR_SIGNALS_DEATHS`):

| signal | implied rr | logit sd | rests on |
|---|---|---|---|
| epiforecasts `death_ascertainment` | 0.89 (was 0.895) | 0.45 | 90 % 0.792–0.953 (v3.1.0) |
| community-death capture | 0.68 (was 0.70) | 0.50 | 64 % of week 43's confirmed deaths were community deaths (87 % on 25 Oct); DON 622: 307 of 482 (64 %) since 8 Oct; AP: "at least half of recorded deaths occurred among people never admitted"; Ituri 17–29 % of bodies at alerted deaths not swabbed, 21–23 EDS failures/day, EDS completion 59–74 %; Nord-Kivu 44–57 EDS carried over daily; the Nord-Kivu governor's ledger (1,424 deaths at 25 Oct) runs **10 %** above the INSP table (1,293); an unswabbed or un-alerted community death is never counted (DRC reports zero probable deaths) |
| CFR coherence | 0.68 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ≈ 0.5 and true CFR 35–45 % |

Signals that could **not** be assessed: any serosurvey; health-service utilisation after June; the share of suspected cases
never tested after the SE41 window (INSP prints validated suspects and investigations but not tests per suspect); deaths
still pending among recent cases (handled by the lag mix in Numbers, not here); the Nord-Kivu provincial surplus's composition
(backlog of confirmed deaths vs probable deaths the national table excludes); Nord-Ubangi's alert data ("ND" on four days).

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.318 | 0.410 | **0.479** | 0.548 | 0.644 |
| cases | underreporting_rate | 0.356 | 0.452 | **0.521** | 0.590 | 0.682 |
| cases | underreporting_factor | 1.55 | 1.82 | **2.09** | 2.44 | 3.14 |
| deaths | reporting_rate | 0.640 | 0.733 | **0.789** | 0.835 | 0.887 |
| deaths | underreporting_rate | 0.113 | 0.165 | **0.211** | 0.267 | 0.360 |
| deaths | underreporting_factor | 1.13 | 1.20 | **1.27** | 1.36 | 1.56 |

Posterior logit mean/sd: cases −0.084 / 0.413; deaths +1.317 / 0.456 (computed from the signal tables above by
`reporting_rate_draws`).

**Reading and reconciliation.** The case rate moves 0.488 → **0.479**: the model's refreshed ascertainment (on data to 24 Oct)
pulls up (0.56 → 0.58, 0.37 → 0.40), the alert cascade (61 % tested) and chain visibility (80 % off-list) pull down more.
Death reporting moves 0.797 → **0.789** on the community-death channel. Implied true burden at the anchor: 10,060 / 0.479 ≈
**21,000 infections** (inside the model's 60 % CrI 16,745–24,368 at the 24 Oct cut, scaled) and 4,887 / 0.789 ≈ **6,190 deaths**,
an **implied true CFR of 29.5 %** — at the low end of the historical BDBV range (30 % in 2007, 50 % in 2012) and consistent
with the health-worker cohort's 28 %. The tension with the model's structural CFR (52 %, 41–63 %) persists: that estimate
would want either a higher case rate or a lower death rate than this pair; the pair adopted is the precision-weighted
compromise, and the CFR-coherence signals are what pull it toward the model.

---

## 8. Late reporting (recent-week backfill, cohort = week 43 by onset / by date of death)

### 8.1 Method

`simulate_late` draws, for each of 40,000 scenarios, a delay distribution and simulates a cohort of 400 *eventually
reported* events whose occurrence dates are uniform over the seven days of the week; it then computes the share reported
by the week's end and by 7, 14, 21, 28 days after it. `unreported_this_week` = 1 − share reported by day 0;
`late_report_fraction_+k` = share arriving during week +k; `still_unreported_+k` = share not yet reported at the end of week
+k. On every scenario `unreported_this_week = Σ late_+k + still_+4` and `still_+k = unreported_this_week − Σ_{j≤k} late_+j`
hold exactly; the CSV quantiles are taken across scenarios, so the identities hold only approximately for the medians (the
script prints the gap: +0.009 for cases, +0.008 for deaths). Never-reported cases are excluded by construction — they belong
to §7.

Delay for **cases** (onset → confirmed report), all named parameters:

- Fast component: Gamma with mean `LR_CASE_DELAY_MEAN = 7.0` days (was 7.3; scenario-varied by `exp(N(0, 0.15))`) and shape
  `LR_CASE_DELAY_SHAPE = 2.2`. Rests on the published model's refreshed estimates (data cut 24 Oct): **"share of eventual
  reports within 7 days of onset" 0.516–0.582** (was 0.526–0.542) and report-to-laboratory-receipt 4.0–6.3 days; the mixture
  below reproduces a 7-day share of **0.551** (simulated by the script's parameters). The Biakato laboratory and the 26-lab
  network (11 open RT-PCR, 19 RadiOne, > 5,000 samples/day capacity) shorten the fast path by a fraction of a day.
- Backlog component: with scenario probability `LR_CASE_BACKLOG_P = 0.09` (was 0.08; varied ×`exp(N(0, 0.5))`) the delay is
  instead Gamma(2, mean `LR_CASE_BACKLOG_MEAN = 21` days): retrospective investigation of community clusters and data
  harmonisation — the −10 Beni revision, the Nord-Kivu provincial ledger 114 cases above the national table, Bafwasende not
  transmitting, Ituri's alert/contact sections absent from N-0164, the Nia-Nia strike (confirmations deferred, not lost), three
  confirmed patients fled care in Bafwasende, the escaped Wapinda patient. Late confirmations enter the INSP series as *new*
  cases on the entry date, so they never revise the truncated week — the right-truncation is invisible on the report-date
  basis and must be read on the onset basis, which is what this block does.

Delay for **deaths** (death → confirmed-death report): fast Gamma mean `LR_DEATH_DELAY_MEAN = 3.3` (×`exp(N(0, 0.20))`),
shape 1.6; backlog p = 0.08 (was 0.07), mean 18 days. In-care deaths of confirmed cases (36 % of deaths this week) are reported
the next day; community deaths are confirmed by post-mortem swab in 1–4 days, with the EDS tables' carried-over alerts (Ituri
21–23 failures/day, Nord-Kivu 44–57 carried over daily) as the visible queue, which grew this week. Deaths are therefore
**faster** than cases (7-day share 0.85): a death is an event with a swab, an onset is a date recalled at investigation.

Signals not assessed: INSP's onset-basis curve carries no cumulative *n*, so the level of the onset triangle cannot be
measured from the primary source; the 14/21/28-day shares are not published by the model (only the 7-day share), so the
tail shape is this run's; a Nord-Kivu strike from ~29 Oct would fall inside the +1 week and could shift confirmations into +2
without changing the cohort's eventual total.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.672 | 0.728 | **0.762** | 0.795 | 0.838 |
| cases | late_report_fraction | +1 | 0.427 | 0.468 | **0.492** | 0.515 | 0.545 |
| cases | late_report_fraction | +2 | 0.110 | 0.150 | **0.177** | 0.205 | 0.245 |
| cases | late_report_fraction | +3 | 0.020 | 0.035 | **0.047** | 0.065 | 0.093 |
| cases | late_report_fraction | +4 | 0.005 | 0.012 | **0.017** | 0.025 | 0.040 |
| cases | still_unreported_fraction | +1 | 0.160 | 0.220 | **0.265** | 0.315 | 0.392 |
| cases | still_unreported_fraction | +2 | 0.040 | 0.065 | **0.088** | 0.115 | 0.162 |
| cases | still_unreported_fraction | +3 | 0.015 | 0.025 | **0.037** | 0.052 | 0.080 |
| cases | still_unreported_fraction | +4 | 0.005 | 0.012 | **0.020** | 0.027 | 0.047 |
| deaths | unreported_this_week | 0 | 0.373 | 0.438 | **0.485** | 0.535 | 0.605 |
| deaths | late_report_fraction | +1 | 0.310 | 0.362 | **0.395** | 0.427 | 0.468 |
| deaths | late_report_fraction | +2 | 0.018 | 0.035 | **0.047** | 0.065 | 0.100 |
| deaths | late_report_fraction | +3 | 0.005 | 0.010 | **0.017** | 0.025 | 0.040 |
| deaths | late_report_fraction | +4 | 0.000 | 0.005 | **0.008** | 0.015 | 0.025 |
| deaths | still_unreported_fraction | +1 | 0.037 | 0.062 | **0.088** | 0.115 | 0.170 |
| deaths | still_unreported_fraction | +2 | 0.012 | 0.025 | **0.037** | 0.052 | 0.085 |
| deaths | still_unreported_fraction | +3 | 0.005 | 0.012 | **0.020** | 0.030 | 0.050 |
| deaths | still_unreported_fraction | +4 | 0.002 | 0.007 | **0.010** | 0.017 | 0.030 |

**Reading.** Three-quarters of the week-43 onset cohort's eventual confirmed reports had not been made by Sunday 25 Oct —
because with a mean onset-to-confirmation delay of ~7 days an onset on the Thursday of the week has roughly a one-in-four chance
of being confirmed by Sunday and an onset on the Sunday almost none. Half the cohort arrives during the +1 week, another 18 %
in +2; 2.0 % arrives after four weeks (the backlog component, up from 1.7 %). Deaths are far less truncated (49 % unreported at
week end, 9 % after one more week). The slightly faster fast component (7.0 vs 7.3 days) lowers `unreported_this_week` by one
point (0.772 → 0.762) and the larger backlog raises the +3/+4 tail by a few tenths of a point; the rest is simulation noise
(different seed). The right-truncation magnitude is large in fraction terms but modest in *count* terms for the report-date
series the Numbers block forecasts, because the report-date series is by construction complete (see §9.4).

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points
Same 40,000 paths. The regime probabilities in §5 are the shares of paths whose *new* reported cases (deaths) at the end of
+k fall in each regime zone; the median is never classified alone. Check: at +1 the median case path (504) has
r = log(504/501.4) = +0.005, inside the ±0.15 band, and `continued_trend` (0.57) is indeed the largest component; at +4
the median (510) has r = +0.017, still inside the band, but `continued_trend` is only 0.18 because the band holds the
median and little else once the random walk has compounded — the two tails (0.36 / 0.39) are the distribution's spread, not a
directional call. For deaths the median path at +1 (253) has r = log(253/265.8) = −0.049, inside the band, and the
`peak_decline` tail (0.31) exceeds `reacceleration` (0.18) by exactly the amount the downward-shifted centre implies.

### 9.2 Numbers ↔ Underreporting
The Numbers block forecasts *reported* counts under **stable ascertainment** over the four weeks: no trend is imposed on the
reporting rate and none is in the data (positivity swings but sample volume is flat at ~500/day, contact follow-up has
oscillated 78–89 % with denominator artefacts, alert volume rose 26 % in week 42 and held; the detection-raising and
detection-suppressing events of §2.5 are of the size of the shock mixture, not of a trend, and the two that could become
trends — a Nord-Kivu strike and the Nord-Kivu backlog entering — point in opposite directions). The death-to-case ratio in
Numbers (0.51) is the *reported* ratio, and it is consistent with the ascertainment pair: true CFR × rr_d / rr_c =
0.295 × 0.789 / 0.479 = 0.486 — the reported cumulative ratio (48.6 %) is reproduced from the underreporting pair (the two
blocks were built to agree on this identity); the weekly path ratio (0.507) sits 2 points above it because the four-week
window includes the 0.57 week, i.e. a transient rise in death *capture* (more post-mortem swabs), which is exactly the
community-death channel in §7 and not a change in lethality.

### 9.3 Late reporting ↔ Underreporting
The two partition the cohort's missing reports: §7 covers reports that never arrive (52 % of true cases, 21 % of true
deaths at the median), §8 the delay among the 48 % / 79 % that do. Implied share of the week-43 cohort's **true** cases
reported by +k, `reporting_rate × (1 − still_unreported_+k)` at the medians (printed by the script): **0.35 / 0.44 / 0.46 /
0.47** (cases); **0.72 / 0.76 / 0.77 / 0.78** (deaths). Plausible: by a month after the week the reported count of that week's
onsets is essentially its permanent value, about half of the true onsets; the deaths of that week are ~three-quarters counted
within a week.

### 9.4 Late reporting ↔ Numbers
The Numbers block is on the report-date basis, on which INSP's cumulative is complete every day (the zero-revision run is
now broken twice in a fortnight by small silent subtractions, −1 on 12 Oct and −10 on 21 Oct, both inside the shock mixture).
Backfill of week-43 onsets shows up in Numbers as *new* reports in the +1 and +2 weeks: at the medians, 0.49 × (eventual
week-43 onset reports) arrives in +1, i.e. roughly half of the 504 forecast for +1 is late confirmation of week-43 onsets —
which is why the +1 week's reported count is largely determined by onsets that have already happened, and why one week
cannot settle whether the drift is real. The 88 / 96 weekend is read in this light: 27 of Nord-Kivu's 58 Sunday cases were
post-mortem confirmations and 20 of Beni's 35 were community deaths — confirmations of events that occurred days earlier,
landing on one day — so the weekend's excess over the weekday run-rate is backlog arrival, not a change in onsets; the
weekday run-rate (58/day) and the weekend (92/day) average to 73/day, the week's rate. The backlog assumption (9 % of cases
confirmed > 2 weeks after onset) is the same one that motivates the reporting-shock mixture in Numbers (`P_SHOCK = 0.15`).

### 9.5 Spillover ↔ the rest
Same anchor (25 Oct), same paths, same hotspot read: Ituri 52 % / Nord-Kivu 40 % of the last two weeks' incidence, both inside
the plateau with Nord-Kivu drifting up; the Nord-Kivu–Ituri border belt (56 % of the week) is the engine, and its eastern edge
— Mutwanga/Kasindi, Aru, Tchomia — is what the new proximity multiplier carries into Uganda's hazard; Haut-Uélé (Wamba, Pawa)
and Aru the outward-pointing salient toward South Sudan; Nord-Ubangi (escaped patient; Yakoma, Bosobolo suspects) the CAR
front; Alimbongo the nearest focus to the Rwanda corridor, Kayna silent. The flat-with-drift central path leaves every
neighbour's four-week hazard near its current-level value; the `reacceleration` tail of §5 is where the importation mass
concentrates. Uganda's local_transmission (0.18 at +4) sits below its imported_case (0.47) by the factor ONWARD_P × lag
structure plus the realised exposures, and ANY local (0.25) < ANY imported (0.59).

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** 16 rows; header exact; all 19 quantile columns non-decreasing within every row; non-negative integers;
  cumulative ≥ anchor at every quantile and non-decreasing across horizons; `+1` cumulative = anchor + `+1` new at every
  quantile (10,060 + 362 = 10,422 … 10,060 + 695 = 10,755; 4,887 + 177 = 5,064 … 4,887 + 360 = 5,247).
- **Turning points** 40 rows; `continued_trend + any_substantial_change = 1` and
  `any_substantial_change = plateau + peak_decline + reacceleration` exactly at every metric × horizon; regimes derived from
  the Numbers paths; non-monotone across horizons where the paths say so.
- **Spillover** 80 rows; non-decreasing in k; `local ≤ imported` everywhere; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at every
  event × horizon on the rounded values (e.g. imported +4: max 0.465 ≤ 0.589 ≤ 0.736).
- **Underreporting** 6 rows; each quantity's quantiles ordered; `underreporting_rate` = 1 − flipped `reporting_rate` and
  `underreporting_factor` = 1 / flipped `reporting_rate` within rounding; `reporting_rate` ∈ (0, 1].
- **Late reporting** 18 rows; fractions ∈ [0, 1]; `still_unreported` non-increasing in k and ≤ `unreported_this_week` at
  every quantile; identities exact on every scenario, median gaps +0.009 / +0.008.
- Shared frame: `forecast_date` 2026-10-28, `anchor_date` 2026-10-25, `days_from_anchor` 7/14/21/28, horizon dates
  identical across the four horizon-bearing CSVs; `current_week_ending` 2026-10-25; `country` = `DRC`,
  `source_countries` = `DRC`. `python3 scripts/validate_forecasts.py` (the repository's validator for the runs to
  2026-09-22) still passes for those nine runs.

---

## 11. Limitations

1. **The anchor is observed but the week has a ten-case seam.** N-0160's silent Beni subtraction makes the cumulative basis
   (508 / 285) smaller than the stated-count basis (518 / 286); the run uses the cumulative basis because that is what the
   scores read. A later INSP "mise à jour" could add the cases back — or the Nord-Kivu provincial surplus (114 / 131) could
   enter — and both are inside the shock mixture, not the central path.
2. **Six weeks of plateau with a three-week drift.** The series has reverted from every apparent trend this quarter, so
   `SHRINK_TREND = 0.5`, `G_LONGRUN = 0`, a six-week trend window and a ±15 % band that holds only 0.57 at +1; if the drift is
   real the central path is ~5 % low by +4, which is well inside the 50 % band.
3. **The death week.** The 0.57 ratio is read as capture, not lethality, and the +1 death median (253) sits 11 % below the
   week-43 count; if community-death capture stays at 64 % with Nord-Kivu at 44 % of cases, the realised ratio will sit in
   the upper half of the band every week. The widened `DCR_SD_LOGIT` and `NB_SIZE_DEATHS` are the hedge.
4. **The +1 and +2 windows carry named one-off events** (a Nord-Kivu health-union strike from ~29 Oct is the largest; Nia-Nia,
   Rwampara/Kasenyi, Bafwasende, the Elikiya closure, the Nord-Kivu backlog) whose net sign on *reported* counts is not known;
   `P_SHOCK = 0.15` is symmetric by design.
5. **Nord-Kivu is at 88 % bed occupancy** with the Beni CTE at double capacity, a quarter to a third of confirmed patients
   outside standardised structures, 43 discharged against advice, and its provincial ledger already above the national table:
   the one province where a step change upward would not be an artefact.
6. **No serosurvey.** Every underreporting signal is surveillance-derived and shares blind spots; `UR_EXTRA_SD` is the
   acknowledgement, not a measurement. The published model's ascertainment is refreshed but is itself a model output.
7. **The onset triangle's level is not measurable** from INSP; the late-reporting shape beyond 7 days is this run's.
8. **Spillover rests on a base rate** from one prior outbreak and 1.9 weighted export events whose weights moved this week on
   genomic and testimonial evidence that is still contested (Uganda maintains the Nigerian case visited DRC; Switzerland says
   she was infected in Uganda); the **proximity multiplier is new and judgmental** (1.3 against a belt-share ratio of ~20),
   chosen so that the Kasindi and Aru fronts raise Uganda's hazard by a fifth rather than by an order of magnitude; Uganda
   has published no alert or contact counts, so its clean sheet is attested by WHO / ECDC / US CDC and its own ministers rather
   than evidenced. Kenya and Nigeria are outside the neighbour set, so their clusters enter only through the base rate and
   the Uganda residual.
9. **The published model's confirmed-case stream is biased high** (pooled bias +0.40) but its data cut is now four days old
   rather than eleven; its Rt and ascertainment are used as signals, never as anchors.
10. **Structural**: the late-reporting block and the underreporting block are linked only through the reconciliation in
    §9.3; the "recoverable" cohort is defined as eventually-reported, so `still_unreported_+4` is a pure delay tail (2.0 %).

---

## 12. Summary

Anchor Sunday 25 Oct 2026: **10,060 confirmed cases / 4,887 confirmed deaths** (INSP N-0164, uploaded 27 Oct, verified from the
PDF and reproduced by ECDC, US CDC, INRB-UMIE and the Ministry's relayed report on 27 Oct). Week 43 printed 508 / 285 on the
cumulative basis, the sixth week of a volatile plateau (383–508) whose last three weeks rose 4.5 % each: Nord-Kivu rose to
44 % (Beni, Mabalako, Oicha, Butembo, Mutwanga at the Uganda crossing) at 88 % bed occupancy, Ituri eased to 49 % (Mandima,
Bunia; Aru and Tchomia re-activated on the Uganda side), deaths jumped 29 % on a community-death catch-up (64 % community
deaths; 35.5 % of cases confirmed post mortem), and the published model, now on data to 24 Oct, puts Rt at 1.04 (0.72–1.27).
The central path is flat with a mild drift: +1 median 504 new cases (90 % 362–695), four-week cumulative median 12,110
(11,337–13,455); deaths 253 at +1 (a partial reversion of the 285 week) and 5,923 cumulative at +4. The turning-point block,
read off the same 40,000 paths, gives the case plateau 0.57 at +1 with near-symmetric 0.21 / 0.22 tails and by +4 a three-way
split (0.18 persists, 0.36 breaks down, 0.39 breaks up); for deaths the downward tail leads at +1 (0.31 vs 0.18) because the
death level carries the catch-up week. Spillover re-weights the realised exports (the Nigerian and Kenyan cases now look like
one linked cluster staged through Uganda), closes the Kampala-transit exposure, fades the Kasindi one, and adds a border-belt
multiplier for Uganda, CAR and South Sudan: ANY_NEIGHBOUR imported case 0.21 → 0.59 across the four weeks, Uganda 0.16 → 0.47,
CAR 0.08 and South Sudan 0.07 at +4, every other neighbour ≤ 0.05. Case reporting is nowcast at 0.48 and death reporting at
0.79 (implied true CFR 29.5 %), and 76 % of week 43's eventually-reported cases (49 % of deaths) were still unreported at the
anchor, almost all arriving within two weeks. The five deliverables share one anchor, one path set and one ascertainment
pair, and every identity between them is checked in code.
