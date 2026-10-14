# BDBV 2026 DRC outbreak — full forecast, run 2026-10-14

**`forecast_date` 2026-10-14 (Wednesday, ISO week 42) · `anchor_date` 2026-10-11 (Sunday, end of epi week 41) ·
`current_week_ending` 2026-10-11 · horizons +1…+4 = 2026-10-18, 10-25, 11-01, 11-08 (`days_from_anchor` 7, 14, 21, 28) ·
`country` / `source_countries` = `DRC` · neighbour set (nine DRC land neighbours): Uganda, South Sudan, Central African
Republic, Rwanda, Republic of the Congo, Burundi, Tanzania, Zambia, Angola.**

Twelfth weekly run of this series (previous runs are indexed in `forecasts/all/METHODS.md`). All five CSVs are produced
by **`reasoning/code/forecast_2026-10-14.py`** (numpy only, fixed seed 20261014, 40,000 Monte-Carlo paths);
`python3 reasoning/code/forecast_2026-10-14.py --check` rebuilds them byte for byte and runs the structural self-checks.
Every number in the CSVs is traceable to a `DATA` row or a named parameter in the `P = dict(...)` block of that script; this
document names each parameter, what it rests on, and shows the calculation.

Files written:

| deliverable | path | rows |
|---|---|---|
| Numbers | `forecasts/all/numbers/2026-10-14_full.csv` | 16 |
| Turning points | `forecasts/all/turning_points/2026-10-14_full.csv` | 40 |
| Spillover | `forecasts/all/spread/2026-10-14_full.csv` | 80 |
| Underreporting | `forecasts/all/underreporting/2026-10-14_full.csv` | 6 |
| Late reporting | `forecasts/all/future_underreporting/2026-10-14_full.csv` | 18 |

---

## 0. Headline

**A volatile plateau, now four weeks long, with the Nord-Kivu rebound holding.** Weekly-new confirmed cases: 572 (wk37) →
475 (wk38) → 383 (wk39) → 487 (wk40) → **463** (wk41); confirmed deaths 284 → 222 → 192 → 224 → **233**. The Monday–Saturday
run-rate of week 41 (375 cases in six days, 62.5/day) was 12 % below week 40's, and the Sunday that closes the week —
**88 cases / 45 deaths**, the largest day since 3 October — came only from the Ministry's figure of 13 October (§1.1), not yet
from an INSP SitRep. Nord-Kivu carried 41 % of the six observed days' cases (154 of 375; Katwa, Beni, Mabalako, Lubero
rising, Alimbongo and Kayna in AFC/M23-held southern Lubero), Ituri 50 % (Bunia, Mandima, Rwampara, Nia-Nia), and a 65th
health zone (Dakwa, Bas-Uélé) was added on 8 October. Positivity fell to 12–16 % on ~415 samples a day. The published real-time
model (epiforecasts, data cut 10 Oct, published 12 Oct) now puts **Rt at 1.05–1.19 (30 % CrI; 0.84–1.54 at 90 %)**, with
P(R > 1) of 48 % in Ituri and 81 % in Nord-Kivu, and WHO AFRO's SitRep 21 reads "a recent reversal in trajectory" where the
Minister of Health (2 Oct) said "the peak is truly behind us".

**The anchor carries one unpublished day.** INSP SitRep N-0149 (reporting date Saturday 10 Oct, uploaded 11 Oct 22:55 UTC) is
the newest asset on insp.cd at the cutoff: **8,978 / 4,336**. The Ministry of Health released on Tuesday 13 Oct a cumulative of
**9,066 confirmed cases / 4,381 confirmed deaths** with "88 new cases" in the latest report (AP, Reuters, Al Jazeera); the
arithmetic 8,978 + 88 = 9,066 ties that figure to the single report after N-0149, i.e. Sunday 11 Oct (N-0150). That pair is
the anchor. The day-of-week imputation this run would otherwise have used (53 / 32 → 9,031 / 4,368) is printed by the
script for comparison; §2.1 and §11 state the residual ambiguity (the figure could instead be 12 Oct data, in which case the
anchor would be ~44 cases / ~23 deaths too high).

**The previous run (2026-10-07) scored well**: its +1 median of 452 new cases (50 % 397–514) against 463 realised (ratio 1.02),
deaths 218 (190–249) against 233 (1.07), cumulative 9,055 against 9,066, all inside the 50 % bands, and its turning-point call
(continued plateau 0.57) was the regime realised. §3 scores it and §4.1 states what changes as a result: little — the plateau
regime is kept, the growth prior is now the least-squares slope over four weeks (+0.017/week, shrunk to +0.008) rather
than a two-week end-point slope, and the long-run attractor moves from −0.02 to 0 because the published model's Rt has
crossed above 1.

**Central path**: +1 median **470** new cases (90 % 339–644), then 471, 471, 472; deaths 219, 221, 221, 222; four-week
cumulative median **10,971** cases (10,258–12,225) and **5,277** deaths (4,968–5,803). Turning points (plateau regime, ±15 %
band): continued plateau 0.57 at +1 falling to 0.18 at +4, `peak_decline` 0.22 → 0.37, `reacceleration` 0.21 → 0.38.
Spillover: `ANY_NEIGHBOUR` imported case 0.23 → 0.59 across +1…+4, Uganda 0.19 → 0.47 (carrying two realised exposures:
the Kampala transit of the Kenya-confirmed traveller and a confirmed Mutwanga patient who crossed into Uganda and died
there, reported 12 Oct), every other neighbour ≤ 0.08. Case reporting is nowcast at **0.49** (90 % 0.33–0.66), death reporting
at **0.80** (0.65–0.89); 77 % of week 41's eventually-reported cases (48 % of deaths) were still unreported at the anchor,
almost all arriving within two weeks.

---

## 1. Sources

Every current-outbreak figure below comes from one of these documents. Publication dates are the upload / publication
timestamps recorded at retrieval (retrieved 2026-10-14 00:05–01:40 UTC, i.e. at or before the information cutoff).

### 1.1 Primary: INSP daily situation reports (national MoH / Institut National de Santé Publique) and the 11 Oct figure

| SitRep | reporting date | uploaded (UTC, WordPress media API `date_gmt`) | URL |
|---|---|---|---|
| N-0143 | 2026-10-04 | 2026-10-06 09:23 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_143_04_10_2026.pdf |
| N-0144 | 2026-10-05 | 2026-10-07 11:19 (file `-2`; plain and `-1` names 404) | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_144_05_10_2026-2.pdf |
| N-0145 | 2026-10-06 | 2026-10-08 02:31 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_145_06_10_2026.pdf |
| N-0146 | 2026-10-07 | 2026-10-09 16:33 (re-uploaded as `-1` 11 Oct 14:27, identical) | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_146_07_10_2026.pdf |
| N-0147 | 2026-10-08 | 2026-10-11 14:29 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_147_08_10_2026.pdf |
| N-0148 | 2026-10-09 | 2026-10-11 14:31 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_148_09_10_2026.pdf |
| **N-0149** | **2026-10-10** | 2026-10-11 22:55 | https://insp.cd/wp-content/uploads/2026/10/SitRep_MVEBDB_149_10_10_2026.pdf |
| N-0150 | 2026-10-11 | **not uploaded** at the cutoff | — |

N-0150…N-0152 (11–13 Oct) do not exist on insp.cd: the media API
(`https://insp.cd/wp-json/wp/v2/media?per_page=15&orderby=date&order=desc&media_type=application`, queried 14 Oct 00:18 UTC)
lists N-0149 as the newest SitRep (the newest asset of any kind is the weekly all-disease table `…SE39_2026.pdf`, 12 Oct
08:14), the posts API has no post for 150, and every filename variant (`-1`, `-2`, `_VF`, September/October folders) returns
404. Publication lag this week was 1–3 days after the reporting date (N-0146-1, 147, 148 and 149 were uploaded in one batch
on 11 Oct). Each PDF was text-extracted (`pdftotext -layout`) and the headline box, Tableau 2 (province × health zone) and
the laboratory table were read directly; every daily delta reconciles with the SitRep's own stated 24-hour count (§2.1).

**The 11 Oct figure.** Three independent wire reports on 13 Oct carry the Ministry's cumulative:

| source | published | wording |
|---|---|---|
| AP (ABC News wire, Bunia dateline) | 2026-10-13 13:24 EDT | "The Health Ministry reported 9,066 confirmed cases and 4,381 deaths … The latest report recorded 88 new cases, with 65 health zones across seven provinces now affected … government figures released Tuesday"; https://abcnews.com/Health/wireStory/congos-confirmed-ebola-cases-exceed-9000-containment-efforts-137233349 (also PBS NewsHour, https://www.pbs.org/newshour/health/congos-confirmed-ebola-cases-surpass-9000-as-containment-efforts-falter) |
| Reuters (French service, via Boursorama) | 2026-10-13 16:00 | "L'institut a recensé à ce jour 9.066 cas … 4.381 morts … selon des données gouvernementales publiées mardi"; https://www.boursorama.com/actualite-economique/actualites/le-nombre-de-cas-d-ebola-en-rdc-depasse-les-9-000-donnees-5181cdc5c4415a5a73a6d2be9d947204 |
| Al Jazeera | 2026-10-13 | "The ministry reported 9,066 confirmed cases and 4,381 deaths on Tuesday"; https://www.aljazeera.com/news/2026/10/13/dr-congo-ebola-cases-pass-9000-as-efforts-to-curb-transmission-falter |
| CIDRAP | 2026-10-13 | "now stands at 9,066 cases 4,381 deaths … case-fatality rate 48.2 %"; https://www.cidrap.umn.edu/ebola/ebola-cases-top-9000-dr-congo-outbreak |

None of the four names the reporting date. The anchor reading rests on the arithmetic: 9,066 − 8,978 = 88 equals the "88 new
cases" the report itself records, which is only possible if the report is the one immediately after N-0149, i.e. Sunday
11 Oct (4,381 − 4,336 = 45 deaths). The alternative reading — that the figure is Monday 12 Oct's and the 88 is a two-day
increment (44/day) with the "88 new" being the wire's own subtraction — would imply an 11 Oct count of zero in the report
itself, which no INSP SitRep has ever printed, so it is the less likely reading; it is carried as the anchor's stated
ambiguity (§11, item 1). The task instructions prefer the INSP series and, where it is unavailable, an authoritative
relay; the MoH figure relayed by AP/Reuters is the national figure, not an aggregator's.

Earlier days in the `DATA` block (30 Aug – 4 Oct, N-0108…N-0143) are carried from the previous runs' primary-sourced
tables and are reproduced identically by the epiforecasts observations file (`observations.toml`, `as_of_date =
"2026-10-10"`, which — like INSP — has no entry for 3 Oct).

### 1.2 Cross-validation, modelling inputs and context

| source | published | data cut | URL |
|---|---|---|---|
| ECDC live outbreak page (10 Oct provincial table digit-identical to N-0149 Tableau 2; 8,978 / 4,336; 65/167 HZ; 945 hospitalised; 81 % contacts) | 2026-10-12 13:35 | 2026-10-10 | https://www.ecdc.europa.eu/en/ebola-outbreak-democratic-republic-congo-and-uganda |
| ECDC Communicable Disease Threats Report week 41 (8,728 / 4,205; province table as of 6 Oct) | 2026-10-09 | 2026-10-06 | https://www.ecdc.europa.eu/en/publications-data/communicable-disease-threats-report-3-9-october-week-41 · PDF https://www.ecdc.europa.eu/sites/default/files/documents/communicable-disease-threats-report-week-41-2026.pdf |
| ECDC CDTR week 40 (8,224 / 3,982 as of 29 Sep) | 2026-10-02 | 2026-09-29 | https://www.ecdc.europa.eu/en/publications-data/communicable-disease-threats-report-26-september-2-october-week-40 |
| US CDC situation summary (DRC 8,978 / 4,336; Uganda 20 conf + 1 prob, last case 16 Jul; Kenya 1/1; France 1/0; "spreading substantially faster than previous Ebola outbreaks") | 2026-10-13 | 2026-10-10 | https://www.cdc.gov/ebola/situation-summary/index.html |
| WHO AFRO Weekly External Situation Report 21 (8,603 / 4,148; wk40 = 487 / 224; 21-day comparison; readiness tiers; Kenya itinerary) — SitRep 20 was never published, 22 not yet | IRIS 2026-10-04 (AFRO page "Oct 2026") | 2026-10-04 | https://www.afro.who.int/countries/democratic-republic-of-congo/publication/ebola-bundibugyo-virus-disease-outbreak-5 · PDF https://iris.who.int/bitstreams/1f28125a-3712-4b7c-a31d-434adf5a6152/download |
| WHO AFRO Weekly Bulletin on Outbreaks, week 39 (8,116 / 3,924 at 27 Sep) | IRIS 2026-10-07 | 2026-09-27 | https://iris.who.int/handle/10665/387823 |
| WHO Disease Outbreak News 619 (8,728 / 4,205; 264 of 372 deaths since DON 618 in the community; contact follow-up 80.4 %; "transmission remains intense") — no DON after it | 2026-10-08 | 2026-10-06 | https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON619 |
| WHO DG opening remarks, media briefing (8,665 / 4,178; "in some areas … slowing down, in others … continuing to grow"; "new hotspots … close to the border with South Sudan"; vaccine trial "later this month") | 2026-10-07 | ~2026-10-05 | https://www.who.int/news-room/speeches/item/who-director-general-s-opening-remarks-at-the-media-briefing---7-october-2026 |
| UKHSA Outbreaks under monitoring, week 40 (8,603 / 4,148; Ituri 6,450 / 2,968; NK 1,729 / 1,005) | ~2026-10-09 | 2026-10-04 | https://www.gov.uk/government/publications/outbreaks-under-monitoring-in-2026/outbreaks-under-monitoring-week-40-week-ending-4-october-2026 |
| OCHA DRC Ebola infographic, week 41 (8,914 / 4,315 at 9 Oct; 65/140 HZ; days-since-last-case lists) | 2026-10-13 | 2026-10-09 | https://reliefweb.int/report/democratic-republic-congo/republique-democratique-du-congo-epidemie-de-maladie-virus-ebola-apercu-de-la-situation-semaine-41-la-date-du-12-octobre-2026 |
| Africa CDC situational reports, 29 Sep / 1 Oct / 2 Oct (8,224 / 3,982; 8,376 / 4,042; 8,442 / 4,080) — none after 2 Oct on khub | 2026-09-29 … 2026-10-05 | 29 Sep – 2 Oct | https://khub.africacdc.org/records/resource/bundibugyo-virus-disease-outbreak-situational-report-october-2-2026 |
| Africa CDC press release (Kenya; ">70 % of new cases found in the community among people not previously listed as contacts"; ~US$2.9 bn mobilised) | 2026-10-06 | — | https://africacdc.org/news-item/africa-cdc-expresses-solidarity-with-kenya-and-calls-for-stronger-regional-ebola-preparedness/ |
| Africa CDC briefings via Health Policy Watch (1 Oct: security "could be behind the significant decline"; 8 Oct: "24 % decrease in Ituri in the past three weeks, 19 % in Nord-Kivu") and AP (8 Oct: "only 23 % of expected contacts … traced"; ">70 % of new cases outside known contacts") | 2026-10-01 / 10-08 | — | https://healthpolicy-watch.news/conflict-may-explain-drop-in-ebola-cases-as-amnesty-documents-m23-abuses-in-drc/ · https://healthpolicy-watch.news/kenyas-ebola-patient-travelled-extensively-in-drc-and-uganda-before-flying-home-to-die/ · https://www.arkansasonline.com/news/2026/oct/08/ebola-creates-new-hot-spots-in-congo-as-response/ |
| Africa CDC via Tribune Online / myRepublica (Kaseya: "recent declines … should be interpreted cautiously"; contacts per case ~24; 7,775 vaccinated; BRAVO 848 then suspended) | 2026-10-09 | 2026-10-07 | https://tribuneonlineng.com/ebola-kenya-case-travelled-through-drc-uganda-before-death-africa-cdc/amp/ · https://myrepublica.nagariknetwork.com/news/ebola-slows-in-parts-of-dr-congo-but-new-hotspots-cross-border-spread-surfa-55-17.html |
| epiforecasts *BVDOutbreakSize* real-time joint model, dev build (Rt, growth, ascertainment, delays, forecasts, evaluation) | 2026-10-12 | 2026-10-10 | https://epiforecasts.io/BVDOutbreakSize/dev/ (pages `estimates/summary`, `estimates/national`, `estimates/province`, `forecasts/national`, `evaluation/forecast/national`); release files `observations.toml` (`as_of_date = "2026-10-10"`), `forecast.csv` (`made_date 2026-10-10`), `forecast_validation.csv` (`made_date 2026-10-03`), `posterior_summary.csv` from https://github.com/epiforecasts/BVDOutbreakSize/releases/latest |
| epiforecasts stable build (for comparison; data cut 27 Sep) | 2026-10-01 | 2026-09-27 | https://epiforecasts.io/BVDOutbreakSize/stable/ |
| MoH weekly press point (Minister Kamba: "Le pic est vraiment derrière nous"; 12 HZ > 42 days silent) | 2026-10-03 | 2026-09-29 | https://www.radiookapi.net/2026/10/03/actualite/sante/ebola-baisse-du-nombre-de-nouveaux-cas-assure-le-ministre-de-la-sante |
| MoH 180-day plan (US$1.2 bn) and partner accreditation | 2026-10-02 / 10-03 | — | https://actualite.cd/2026/10/03/ebola-en-rdc-kinshasa-met-en-place-un-plan-de-preparation-et-de-reponse-de-180-jours · https://actualite.cd/2026/10/02/ebola-en-rdc-roger-kamba-annonce-des-mesures-coercitives-contre-les-partenaires-qui-ne |
| Nord-Kivu provincial coordination (25 new on 10 Oct in 9 HZ; "recrudescence … notamment à Katwa et Beni"; 16,510 contacts, 79 % seen) | 2026-10-12 | 2026-10-10 | https://www.congoquotidien.com/2026/10/12/ebola-nord-kivu-25-nouveaux-cas/ · https://reporter.cd/nord-kivu-25-nouveaux-cas-debola-enregistres-dans-neuf-zones-de-sante |
| Mutwanga HZ (24 confirmed, 5 in Kasindi; "un cas qui a fui en Ouganda", died and buried there; no CTE or burial team in Kasindi) | 2026-10-13 | 2026-10-12 | https://www.radiomoto.net/2026/10/13/nord-kivu-24-cas-confirmes-debola-en-zone-de-sante-de-mutwanga-dont-5-a-kasindi-un-malade-en-fuite-retrace-en-ouganda-mcz/ |
| Nord-Kivu governor back from Uganda (11 Oct) on the Kasindi/Mpondwe crossing, closed by Uganda to passengers since 27–28 May; "working jointly to find a solution" | 2026-10-12 | — | https://congoquotidien.com/2026/10/12/gouverneur-nord-kivu-ouganda-ebola |
| AFC/M23 closes four axes around Kanyabayonga after Kayna/Alimbongo cases; Vitshumbi fishing suspended | 2026-10-08 / 10-09 | — | https://www.radiomoto.net/2026/10/08/ebola-a-kayna-et-alimbongo-lafcm23-ferme-4-axes-autour-de-kanyabayonga-le-trafic-paralyse/ · https://actualite.cd/2026/10/09/rutshuru-les-activites-economiques-au-ralenti-apres-la-suspension-de-peche-vitshumbi-et |
| Alimbongo: ~50 health workers quarantined at Kitsombiro/Kavisire (AFC/M23 area) | 2026-10-13 | — | https://rtnc.cd/lubero-ebola-entraine-la-mise-en-quarantaine-de-pres-de-50-agents-de-sante-a-kitsombiro-et-kavisire/ |
| MSF (Kayna/Alimbongo mobile team; road closures "a major concern"; refusals of isolation) · MSF response page (NK "nearly half of all newly reported cases") | 2026-10-13 · ~2026-10-09 | — | https://fr.allafrica.com/stories/202610130468.html · https://www.doctorswithoutborders.org/latest/ebola-disease-outbreak-2026-how-msf-responding |
| Biakato/Mandima: 18 burials in two days, no laboratory within 100 km; WHO RRT announced | 2026-10-05 | — | https://www.radiookapi.net/2026/10/05/actualite/sante/ebola-en-ituri-18-nouveaux-deces-enregistres-en-deux-jours-biakato |
| ADF attacks in Mambasa (Nduye 4 Oct; Longela 7 Oct, fifth incursion in October) | 2026-10-05 / 10-09 | — | https://www.radiookapi.net/2026/10/05/actualite/securite/mambasa-6-corps-de-civils-decouverts-nduye-apres-une-attaque-attribuee · https://actualite.cd/2026/10/09/mambasa-deux-civils-tues-dans-une-attaque-des-adf-longela |
| Beni: no CTE closed (building closed after a positive health worker passed through); 13 patients discharged in 24 h | 2026-10-08 / 10-09 | — | https://www.radiookapi.net/2026/10/08/actualite/sante/aucun-centre-de-traitement-debola-na-ferme-ses-portes-beni · https://actualite.cd/2026/10/09/ebola-beni-en-moins-de-24-heures-13-patients-dont-un-medecin-et-deux-infirmieres |
| Tshopo governor: sanctions for facilities hiding cases; 60 confirmed / 25 deaths at 12 Oct | 2026-10-13 | 2026-10-12 | https://mediacongo.net/article-actualite-168307_ebola_tshopo_le_gouverneur_menace_de_suspendre_les_structures_sanitaires_fautives.html |
| BRAVO frontline vaccination (857 vaccinated; target 20,000) | 2026-10-10 | — | https://www.radiookapi.net/2026/10/10/actualite/sante/ituri-la-vaccination-des-personnels-de-premiere-ligne-contre-ebola-se |
| Ring vaccine trial "Tumaini" (NCT07842107; estimated start 20 Oct; no ring vaccination before the cutoff) | 2026-10-05 (record update) | — | https://clinicaltrials.gov/study/NCT07842107 |
| UN News (Kigonze transit centre burned 29–30 Sep; Djugu fighting suspends Fataki/Drodro/Lita activities) | 2026-10-01 | — | https://news.un.org/en/story/2026/10/1168499 · https://news.un.org/fr/story/2026/10/1159585 |
| UNICEF (2,076 child cases, 1,162 child deaths to 29 Sep; DRC response US$40.1 m of 113.4 m funded) | 2026-10-06 | 2026-09-29 | https://www.unicef.org/press-releases/more-1900-children-orphaned-or-separated-their-families-ebola-eastern-dr-congo |
| IOM PoE plan 27 % funded | 2026-10-05 | — | https://www.congoquotidien.com/2026/10/05/ebola-plan-oim-financement-insuffisant/ |
| Kenya follow-up (122 contacts, 108 quarantined, no secondary case by 11 Oct) | ~2026-10-11 | — | https://www.cidrap.umn.edu/ebola/kenyan-officials-no-new-ebola-cases-past-week |
| Uganda MoH (6 Oct: "Uganda remains free of Ebola", no contacts of the Kampala transit announced) | 2026-10-06 | — | https://chimpreports.com/ministry-of-health-uganda-remains-ebola-free-despite-outbreak-report-in-kenya/ |
| Rwanda entry restriction (live): travellers who were in / transited DRC ≤ 30 days denied entry | 2026-05-22 | — | https://rbc.gov.rw/info-note-for-travelers/ |
| WHO RRA v4 (latest) · second IHR EC meeting report (latest) | 2026-08-20 · 2026-08-28 | — | https://www.who.int/emergencies/situations/ebola-outbreak---drc-2026 |
| CDC MMWR 75(35), operational indicators 31 Jul–21 Aug (alert testing 72 %, 15–20 % of new cases known contacts) | 2026-09-10 | 2026-08-21 | cited via `forecasts/all/methods/2026-09-22.md` §6 |
| Damas HZ suspension (13 Sep) · Beni relays strike (21 Sep) — no resumption reported by the cutoff | 2026-09-14 · 2026-09-23 | — | https://www.radiookapi.net/2026/09/14/actualite/sante/ituri-les-activites-de-riposte-contre-ebola-suspendues-dans-la-zone-de · https://actualite.cd/2026/09/23/nord-kivu-beni-des-prestataires-de-la-riposte-contre-ebola-en-greve-depuis-deux-jours |

Searched and **not found** at the cutoff: INSP SitReps N-0150…N-0152; WHO AFRO SitRep 20 (never issued; the series went
19 → 21) and 22 (data to 11 Oct); any WHO DON after 619; UKHSA week 41; any Africa CDC situational report after 2 Oct
or an October Epidemic Intelligence issue; any WHO RRA v5 or third IHR EC meeting; any CDC MMWR on this outbreak after
24 Sep; any Ugandan, South Sudanese, Rwandan, Burundian, Tanzanian, Zambian, Angolan, CAR or RoC official report of a
confirmed, probable or published suspected BDBV case between 27 Sep and 14 Oct (the Mutwanga chief medical officer's
12 Oct statement about a patient who died in Uganda is a DRC-side report; no Ugandan confirmation exists); any Ugandan MoH
publication after 6 Oct; IOM DTM flow-monitoring dashboards for weeks 38–41; any October ACAPS or INSO product; any
PARTNERS / EBO-PEP / BRAVO efficacy readout; any ring vaccination of contacts actually begun.

---

## 2. Data and anchor

### 2.1 Daily series, report-date basis (INSP; confirmed only — DRC reports zero probable cases)

| date | SitRep | cum cases | cum deaths | 24 h cases (by province) | 24 h deaths (community + CTE) | samples / positives | Δ check |
|---|---|---|---|---|---|---|---|
| Sun 4 Oct | N-0143 | 8,603 | 4,148 | 59 (NK 33, It 23, HU 2, Tshopo 1) | 34 = 23 + 11 | 331 / 59 (17.8 %) | ✓ (previous anchor) |
| Mon 5 Oct | N-0144 | 8,665 | 4,178 | 62 (It 30, NK 26, HU 5, Tshopo 1) | 30 = 20 + 10 | 311 / 62 (19.9 %) | ✓ |
| Tue 6 Oct | N-0145 | 8,728 | 4,205 | 63 (It 33, NK 30) | 27 = 17 + 10 | 523 / 63 (12.0 %) | ✓ |
| Wed 7 Oct | N-0146 | 8,787 | 4,242 | 59 (It 29, NK 26, HU 4) | 37 = 26 + 11 | 393 / 59 (15.0 %) | ✓ |
| Thu 8 Oct | N-0147 | 8,845 | 4,275 | 58 (NK 30, It 20, Tshopo 4, HU 3, BU 1) | 33 = 14 + 19 | 390 / 58 (14.9 %) | ✓ (Dakwa, Bas-Uélé, new HZ → 65) |
| Fri 9 Oct | N-0148 | 8,914 | 4,315 | 69 (It 47, NK 17, Tshopo 2, BU 2, HU 1) | 40 = 30 + 10 | 431 / 69 (16.0 %) | ✓ (Ituri: 25 of 47 positives from corpse swabs; Mandima 18 cases, 14 community deaths) |
| Sat 10 Oct | N-0149 | 8,978 | 4,336 | 64 (It 30, NK 25, HU 7, Tshopo 2) | 21 = 13 + 8 | 445 / 64 (14.3 %) | ✓ (Ituri and Sud-Ubangi "ND" for contacts / alerts) |
| **Sun 11 Oct** | *(N-0150 unpublished)* | **9,066** | **4,381** | *88 (province split unknown)* | *45 (split unknown)* | — | MoH figure of 13 Oct (AP / Reuters / Al Jazeera); 9,066 − 8,978 = 88 = "88 new cases" |

"Δ check" = the change in the cumulative equals the SitRep's stated 24-hour count, for both metrics, nationally and per
province (verified from the extracted text of each PDF, 143 → 149). No "réconciliation", "validation", "mise à jour" or
retrospective addition appears in any SitRep 144–149. **Week 41 (5–11 Oct) = 463 cases / 233 deaths**, of which 375 / 188 on
the six published days; on those days 120 of 188 deaths (64 %) were community deaths. The imputed alternative for the
Sunday (day-of-week profile of weeks 36–40, Sunday share 0.123 of cases / 0.147 of deaths: 375 × 0.123/0.877 = 53;
188 × 0.147/0.853 = 32) would have given 428 / 220 and an anchor of 9,031 / 4,368; the script prints both (`imputation:
… 'sunday': (53, 32), 'replaced_by': (9066, 4381, …)`).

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
| **2026-10-11 (wk41)** | **463** | **233** | **0.951** | **9,066** | **4,381** |

Weeks 30–37 are the corrected series from the previous runs' corrections registers (WHO reconciliation batch of 22 Jul and
two silent retrospective death additions stripped; raw values 839/470, 304, 367). Weeks 38–41 are computed from the daily
table. The sd of the weekly log step over weeks 31–41 is **0.14** (0.133 population / 0.140 sample); the last four steps
are −0.19, −0.21, +0.24, −0.05.

### 2.3 Provincial structure

| province | cum 10 Oct (cases / deaths) | wk38 | wk39 | wk40 | **wk41 (Mon–Sat)** | CFR |
|---|---|---|---|---|---|---|
| Ituri | 6,639 / 3,074 | 288 | 235 | 268 | **189** | 46.3 % |
| Nord-Kivu | 1,883 / 1,075 | 144 | 116 | 188 | **154** | 57.1 % |
| Haut-Uélé | 379 / 159 | 30 | 24 | 24 | **20** | 42.0 % |
| Tshopo | 59 / 22 | 11 | 4 | 7 | 9 | 37.3 % |
| Bas-Uélé | 13 / 4 | 2 | 3 | 0 | 3 (Dakwa, Ganga) | 30.8 % |
| Sud-Kivu | 3 / 1 | 0 | 0 | 0 | 0 | no case since 29 May |
| Sud-Ubangi | 2 / 1 | 0 | 1 | 0 | 0 | no case since 22 Sep |

65 of 167 health zones affected (Dakwa added 8 Oct). Most active zones on 10 Oct: Bunia 8, Mabalako 6, Mandima 5, Beni 5,
Lubero 5, Nia-Nia 4, Katwa 3, Nizi 3, Rwampara 3. Nord-Kivu's share of the six observed days' cases is 41 % (154 of 375);
the last two weeks' provincial mix (descriptive hotspot read used in §6) is Ituri 53 %, Nord-Kivu 40 %, Haut-Uélé 5 %,
others 2 %. WHO AFRO's 21-day comparison (14 Sep–4 Oct vs 24 Aug–13 Sep): national −19.7 %, Ituri −21 %, Nord-Kivu −19 %,
but Mandima +760 % (15 → 129), Beni +49 %, Mambasa 3 → 20; Bunia −31 %, Katwa −56 %, Butembo −59 %. The Nord-Kivu
provincial coordination's own 10 Oct cumulative (1,908 / 1,149) runs above the INSP national table (1,883 / 1,075) — the
national series is the one forecast.

### 2.4 Operational indicators, week 41 (INSP N-0144…N-0149)

- **Laboratory**: 2,493 samples over the six days (~415/day; week 40 ≈ 2,300 over six days), positivity 12.0–19.9 %
  (week 40: 14.5–20.4 %). Nord-Kivu 11–22 %, Ituri 14–24 %. Volume up, positivity down — the same signature as week 39, but
  this time without a fall in the count.
- **Alerts**: 1,713–3,197 per day, 97–100 % verified, 256–506 validated suspects/day, 100 % investigated (Messages clés);
  Ituri reported no alert or contact data ("ND") on 10 Oct.
- **Contacts**: under follow-up 29,140–31,832; followed 80.4 % (5 Oct) → 82.0 → 80.0 → 83.5 → 83.1 → 81.0 % (10 Oct, Ituri
  excluded); Nord-Kivu 76–79 %, "no province reaches the 95 % threshold" (N-0146). Africa CDC (8 Oct): only 23 % of
  expected contacts traced; contacts per case up to ~24 from < 10.
- **Community deaths**: 24–44 % of daily new confirmed cases are post-mortem confirmations; 64 % of the week's deaths
  were community deaths (DON 619: 71 % since 25 Sep). Ituri safe-burial failures 21 % (23 of 108) on 10 Oct for refusals at
  Bambu, Mangala, Mandima; 23–32 EDS failures/day through the week; Nord-Kivu carried 48 EDS alerts over on 9 Oct.
- **Beds**: Ituri 35.5 % occupancy; **Nord-Kivu 94.9 %** (501 patients, suspect beds 158/165, 148 patients = 31 % outside
  CTE/CT); Bas-Uélé has no CTE (26 patients in transit centres). National 945 in isolation on 10 Oct (896 on 4 Oct).
  Recoveries 2,235 → 2,356.
- **Security / access**: PoC Zunguluka and Avakubi non-functional (ADF), PoC Butuhe closed since 26 Sep; Kabondo
  surveillance focal point wounded by machete (6 Oct); decontamination team assaulted at Boikeni and burial team at
  Bundji (Beni, 7 and 9 Oct); two confirmed cases escaped CTE Pawa (8 Oct); AFC/M23 closed four axes around Kanyabayonga
  (from ~3 Oct) after Kayna/Alimbongo cases; ~50 health workers quarantined in Alimbongo (13 Oct); Bas-Uélé only 19 of 41
  notification sites functional.
- **Vaccination** (research / frontline-worker use only): Ituri suspended for Ervebo stock-out since 30 Sep (857 BRAVO
  vaccinees); Haut-Uélé 399 of 858 pre-registered; Bas-Uélé stock exhausted; Tshopo 439 on experimental treatment. The
  ring trial (Tumaini) is scheduled to start ~20 Oct; no ring vaccination before the cutoff. **Nothing here bends the
  forecast.**

### 2.5 Response context, 4–14 Oct (what could move *reported* counts in the window)

- **Detection-suppressing** (argue for an artefact share in any dip and for lumpy catch-up later): the Damas suspension
  (13 Sep) and the Beni relay strike (21 Sep) remain unresolved; Ituri's "ND" day; Mandima/Biakato without a laboratory
  (samples > 100 km to Komanda); Djugu-north zones (Fataki, Drodro, Lita) cut off; PoC closures on the Butembo and
  Mambasa axes; Kigonze/ISP IDP dispersal; partner accreditation requirements (MoH, 2 Oct) that could thin field
  presence; IOM's PoE plan 27 % funded; 41 % of Tshopo ambulance drivers demotivated. These keep `P_SHOCK` at 0.12 and the
  weekly noise wide.
- **Detection-raising**: WHO RRT in Mambasa/Mandima; MSF mobile team in Kayna/Alimbongo (from 6 Oct); Tshopo governor's
  sanctions for facilities concealing cases (12 Oct); the Kenya export prompting regional testing; the Sunday batch of
  88 itself (post-mortem confirmations catching up). None is large enough to impose an ascertainment trend (§9.2).
- **Transmission-raising**: Nord-Kivu at 95 % bed occupancy with a third of confirmed patients outside standardised
  structures (nosocomial risk; a health worker positive in Beni, 3 of 30 recent NK cases health workers on 9 Oct);
  southern Lubero (Kayna, Alimbongo) in AFC/M23 territory with road closures; Mandima/Biakato; Mutwanga/Kasindi on the
  Uganda border (24 confirmed, 5 in Kasindi, no CTE or burial team there); > 70 % of cases off contact lists.
- **Transmission-lowering / neutral**: Mahagi silent two months; Sud-Kivu silent since 29 May; 12 zones > 42 days silent
  (MoH, 2 Oct); 18 zones with no case in 21 days (WHO AFRO SitRep 21); Ituri's 21-day trend −21 %.

---

## 3. Corrections register and evaluation of the previous run (2026-10-07)

**No corrections to the published series.** The 2026-10-07 anchor (8,603 / 4,148) and its derived 3 Oct day are confirmed by
WHO AFRO SitRep 21, UKHSA week 40 and the epiforecasts observations file; every daily delta since reconciles. **One
provisional value enters this run**: the 11 Oct Sunday (88 / 45) from the MoH figure of 13 Oct (§1.1), to be replaced by
N-0150 when it is uploaded.

**Scoring the 2026-10-07 forecast against week 41 (realised 463 / 233; anchor 9,066 / 4,381):**

| | forecast median | realised | ratio | 50 % band | 90 % band |
|---|---|---|---|---|---|
| +1 new cases | 452 | 463 | **1.024** | 397–514 (inside) | 327–620 (inside) |
| +1 new deaths | 218 | 233 | **1.069** | 190–249 (inside) | 155–302 (inside) |
| +1 cumulative cases | 9,055 | 9,066 | — | 9,000–9,117 (inside) | 8,930–9,223 (inside) |
| +1 cumulative deaths | 4,366 | 4,381 | — | 4,338–4,397 (inside) | 4,303–4,450 (inside) |
| turning point, cases +1 | continued 0.57 / peak 0.23 / reacc 0.20 | r = log(463/455.8) = +0.016 → `continued_trend` (plateau persists) | | | |
| turning point, deaths +1 | continued 0.54 / peak 0.21 / reacc 0.25 | r = log(233/214.4) = +0.083 → `continued_trend` | | | |
| spillover +1 | ANY imported 0.135, Uganda 0.089 | no neighbour reported a confirmed case by the cutoff (a DRC-confirmed patient died in Uganda, unconfirmed there) | | | |

(Against the imputed alternative, 428 / 220, the ratios would be 0.947 / 1.009 — also inside every 50 % band.) That run's
central read — a volatile plateau around ~456 cases/week with the growth prior centred near zero — was realised almost
exactly, and its widened noise (`NB_SIZE_CASES` 80, `P_SHOCK` 0.12) was what the realised Sunday batch of 88 needed. The
published model's one-week forecast for 4–10 Oct (made 3 Oct: median 564, 90 % 396–870) overshot the realised 434 for that
Sunday–Saturday window (ratio 0.77), its third consecutive overshoot of the confirmed-case stream.

**What changes as a result** (§4.1): (i) the plateau regime and the level blend are kept; (ii) the growth prior is now the
**least-squares slope over four weeks** (+0.017/week; shrunk +0.008) instead of a two-week end-point slope, because the
end-point slope (+0.095/week) is an artefact of the strike-depressed week 39 and would have imposed a rising path that
nothing in the daily run-rate supports; (iii) `G_LONGRUN` moves from −0.02 to **0.0** because the published model's Rt has
crossed 1 at the 30 % level and WHO AFRO reads a reversal, while the MoH and Africa CDC read a decline — the long run is a
draw; (iv) the spillover base rate now carries two realised export events and Uganda two realised exposures (§6).

### Track record at +1, weekly-new cases, now eleven runs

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
| **wk41** | **463** | **452** | **1.02** |

Geometric-mean realised/forecast **0.960**, log-sd **0.204** (was 0.954 / 0.224). The 90 % bands have contained 10/11 at +1
and the 50 % bands 7/11. The empirical log-sd implies a 90 % half-width of 1.645 × 0.204 = 0.34 in log space; this run's
model-based +1 band is ×0.72–1.37 of the median (log half-width ≈ 0.32–0.33), i.e. matched to the empirical error, not
tighter. Directionally, the no-change null has beaten six of eleven calls; the plateau call of the last run was the
first "no change" forecast of the series and it was the right one.

---

## 4. Numbers

### 4.1 Method

One Monte-Carlo simulation (`simulate_numbers`) of the *reported* weekly-new counts for the four horizon weeks, 40,000 paths:

1. **Level.** `level_cases` = 0.7 × 463 + 0.3 × 487 = **470.2** (`LEVEL_WEIGHTS = (0.7, 0.3)`); `level_deaths` = 0.7 × 233 +
   0.3 × 224 = 230.3. Judgment call: "now" is a blend rather than the latest week because week 41 closes with an
   88-case Sunday from a figure that is not yet an INSP SitRep and week 40 contains the unpublished 3 Oct day (102); the
   Mon–Sat run-rate of week 41 (62.5/day = 437/week) and the last three weeks' mean (444) bracket the blend from below,
   the two lumpy weeks from above.
2. **Growth rate.** Weekly log-growth `g` follows an AR(1) toward a long-run value:
   `g_k = G_LONGRUN + PHI·(g_{k−1} − G_LONGRUN) + ε_k`, `ε_k ~ N(0, G_INNOV_SD²)`, started from
   `g_0 ~ N(g0_mean, G0_SD²)` with `g0_mean = SHRINK_TREND × OLS slope of log(weekly cases) over the last TREND_WEEKS = 4
   weeks` = 0.5 × (+0.0165) = **+0.008**. The OLS slope over (475, 383, 487, 463) is the named replacement for the two-week
   end-point slope (+0.095/week = ½·log(463/383)), which is dominated by the strike-depressed week 39 (the script prints both).
   - `SHRINK_TREND = 0.5`: the no-change null has beaten six of eleven directional calls.
   - `G0_SD = 0.13`: the sd of the weekly log step over weeks 31–41 is 0.14; the OLS slope averages four weeks.
   - `PHI = 0.70`, `G_LONGRUN = 0.0` (was −0.02): the published model's latest growth rate is −0.013 to +0.036 per day
     (90 %), Rt 1.05–1.19 (30 %) and 0.84–1.54 (90 %), P(R > 1) 48 % in Ituri (53 % of cases, 21-day trend −21 %) and 81 % in
     Nord-Kivu (40 %, rebounding); WHO AFRO reads a reversal, the MoH and Africa CDC a decline. Neither direction earns the
     long run, so the attractor is zero growth.
   - `G_INNOV_SD = 0.10`: week-to-week change in the growth rate, from the same log-step series.
   The deterministic median path is g = +0.006, +0.003, +0.004, +0.002 → cumulative factors 1.006, 1.008, 1.012, 1.014 →
   **470, 471, 471, 472** expected cases; the simulated medians reproduce it.
3. **Observation noise.** Reported weekly counts are negative-binomial around the path mean with `NB_SIZE_CASES = 80`
   (CV ≈ 0.11 at 470/week; daily counts ranged 58–88 this week and 53–102 last week) and a **reporting-shock mixture**:
   with probability `P_SHOCK = 0.12` a week's reported count is multiplied by `exp(N(0, SHOCK_SD = 0.22))` — the 22 Jul
   WHO batch, the 22 Aug incomplete day, the 26 Sep Mandima dump, the unpublished 3 Oct day (102), the 11 Oct Sunday
   (88) and Ituri's "ND" day (10 Oct) are the precedents.
4. **Deaths.** Reported new deaths = `dcr × [(1 − DCR_LAG_WEIGHT)·cases_k + DCR_LAG_WEIGHT·cases_{k−1}]`, negative-binomial
   with `NB_SIZE_DEATHS = 60`, where `dcr` is logit-normal around `DCR_MEAN = 0.472` (the last four weeks' deaths divided by
   the same lagged mix: 0.436, 0.462, 0.497, 0.494) with `DCR_SD_LOGIT = 0.12` and no drift (`DCR_DRIFT_PER_WEEK = 0`).
   `DCR_LAG_WEIGHT = 0.35` because roughly a third of a week's confirmed deaths are deaths in care of cases confirmed
   earlier (community deaths, 64 % of the total, are confirmed and counted as cases on the same day). No drift: Nord-Kivu
   (CFR 57 %) holding ~40 % of new cases pushes the ratio up, the community-death share easing (67 % → 64 %) pushes it
   down; the published model's delay-corrected confirmed CFR is 46.5 %.
5. **Cumulative** = anchor + Σ new on every path; quantiles are taken per horizon from the paths, so cumulative quantiles are
   ≥ anchor and non-decreasing in k by construction and `+1` cumulative quantiles equal anchor + `+1` new quantiles exactly.

Quantile columns: `lo{q}`/`hi{q}` are the (1−q/100)/2 and (1+q/100)/2 quantiles of the path distribution, i.e. the bounds of
the central q % interval; `median` is the 0.5 quantile. Counts are rounded to integers after quantile extraction and the
ordering is enforced (never violated in practice).

### 4.2 Results

| metric | type | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | new | +1 | 339 | 413 | **470** | 533 | 644 |
| cases | new | +2 | 294 | 389 | **471** | 571 | 756 |
| cases | new | +3 | 252 | 364 | **471** | 612 | 884 |
| cases | new | +4 | 217 | 343 | **472** | 648 | 1,022 |
| cases | cumulative | +1 | 9,405 | 9,479 | **9,536** | 9,599 | 9,710 |
| cases | cumulative | +2 | 9,735 | 9,886 | **10,012** | 10,157 | 10,417 |
| cases | cumulative | +3 | 10,015 | 10,267 | **10,490** | 10,758 | 11,252 |
| cases | cumulative | +4 | 10,258 | 10,629 | **10,971** | 11,399 | 12,225 |
| deaths | new | +1 | 155 | 191 | **219** | 251 | 305 |
| deaths | new | +2 | 139 | 183 | **221** | 267 | 349 |
| deaths | new | +3 | 121 | 173 | **221** | 283 | 404 |
| deaths | new | +4 | 105 | 163 | **222** | 301 | 467 |
| deaths | cumulative | +1 | 4,536 | 4,572 | **4,600** | 4,632 | 4,686 |
| deaths | cumulative | +2 | 4,700 | 4,768 | **4,824** | 4,888 | 5,000 |
| deaths | cumulative | +3 | 4,843 | 4,953 | **5,050** | 5,161 | 5,371 |
| deaths | cumulative | +4 | 4,968 | 5,128 | **5,277** | 5,455 | 5,803 |

(The CSV carries all nineteen quantile columns; the five shown are the ones a reader checks first.)

**Why this path.** Four weeks of oscillation between 383 and 487 around a mean of ~450; a Mon–Sat run-rate (437/week)
slightly below the blended level and a Sunday batch slightly above it; positivity falling on rising volume (as in week 39)
but without a fall in the count; Rt straddling 1 in the published model with Ituri (declining, 53 %) and Nord-Kivu
(rebounding, 40 %) pulling in opposite directions; and the twin field reads — "peak behind us" (MoH) and "reversal in
trajectory" (WHO AFRO) — which this run treats as cancelling. Against the published model's one-week median of 610
(90 % 438–847): that stream has overshot the realised Sunday–Saturday count three weeks running (ratios 1.07, 0.77 and,
for the week before, 0.60) and its pooled bias is +0.38, so its central value is not adopted; its Rt interval is what sets
`G_LONGRUN`. The four-week increment median is **1,905** cases (90 % 1,192–3,159) against the flat-at-470 null of 1,881
and the previous run's 1,798.

**Interval width across horizons.** The 90 % band on new cases is ×0.72–1.37 of the median at +1 and ×0.46–2.17 at +4:
the growth-rate random walk compounds (the sd of the cumulative log-growth grows roughly as √k × 0.10 on top of the g₀
uncertainty of 0.13), while the observation-noise share of the width is roughly constant. For cumulative counts the
*relative* width narrows with the anchor in the denominator (9,405–9,710 at +1 is ±1.6 %; 10,258–12,225 at +4 is ±9 %)
even as the absolute width grows, because the anchor is taken as known (its ±44 ambiguity, §11, is inside the +1 band).
The bands are near-symmetric in log space; no skew is imposed.

**Reported death-to-case relationship.** The implied cumulative CFR drifts 48.3 % → 48.1 % (5,277 / 10,971 at +4): the
weekly death/case ratio path (0.47) is held flat, inside the observed range 0.44–0.50 of the last four weeks.

---

## 5. Turning points

### 5.1 Current dynamics (the reference regime)

- **New cases**: 572 → 475 → 383 → 487 → 463; log steps −0.19, −0.22, +0.24, −0.05; four-week OLS slope **+0.017/week**
  (two-week end-point +0.095/week, three-week net −2.5 %); the published model's growth rate at 10 Oct is +0.004 to
  +0.014 per day (30 % CrI; 90 % −0.013 to +0.036), Rt 1.05–1.19 (30 %), doubling time unbounded at the 60 % level.
  Positivity down on rising volume, alerts 1,700–3,200/day, validated suspects 256–506/day. **Current regime: plateau**
  (volatile, 383–640 for eleven weeks).
- **New deaths**: 284 → 222 → 192 → 224 → 233; log steps −0.25, −0.15, +0.15, +0.04; OLS slope +0.030/week; the death
  series lags cases by roughly a week (35 % of a week's deaths are in-care deaths of earlier-confirmed cases) and is noisier
  (daily 21–40 this week). **Current regime: plateau**, with the lagged mix pulling the +1 week toward the case load of
  weeks 40–41.

`TP_CURRENT_REGIME = "plateau"` for both metrics.

### 5.2 How the probabilities follow from the Numbers distribution

`classify_paths` reads every one of the 40,000 simulated paths of the *new* reported series (never the cumulative) and
assigns the path at each horizon to exactly one regime by the **net log change at the end of +k relative to now**,
`r_k = log(new_+k / level_now)` with `level_now` = 470.2 (cases) / 230.3 (deaths):

| regime | rule (plateau regime) | reading |
|---|---|---|
| `reacceleration` | `r_k > +TP_PLATEAU_BAND` (= +0.15, i.e. > 546 cases / > 268 deaths) | net upward: the week ends materially above today's level |
| `peak_decline` | `r_k < −0.15` (< 405 cases / < 198 deaths) | net downward: the plateau breaks into a decline |
| `plateau` | `|r_k| ≤ 0.15` **and** an intermediate week left ±`TP_EXCURSION_BAND` (= ±0.30, i.e. < 348 or > 635 cases) | up-then-down / down-then-up: a substantial excursion that nets to zero |
| `continued_trend` | `|r_k| ≤ 0.15` with no such excursion | the plateau simply persists |

`any_substantial_change = reacceleration + plateau + peak_decline`; `continued_trend = 1 − any_substantial_change`.
Components are rounded to two decimals first and the aggregates are formed from the rounded components, so the identities
hold exactly in the CSV. `TP_PLATEAU_BAND = 0.15` is tied, as in every previous run, to the reported series' own one-step
noise (sd of the weekly log step 0.14); `TP_EXCURSION_BAND = 0.30` is two noise sds (week 40's own step was +0.24 and did
not count as an excursion under this rule). At +1 there is no intermediate week, so `plateau` is 0 by construction and every
inside-band path is `continued_trend`. Probabilities are point-in-time (the classification is re-done at each horizon), so
they need not be monotone in k.

| metric | horizon | continued_trend | any_substantial_change | plateau | peak_decline | reacceleration |
|---|---|---|---|---|---|---|
| cases | +1 | 0.57 | 0.43 | 0.00 | 0.22 | 0.21 |
| cases | +2 | 0.37 | 0.63 | 0.03 | 0.30 | 0.30 |
| cases | +3 | 0.26 | 0.74 | 0.05 | 0.34 | 0.35 |
| cases | +4 | 0.18 | 0.82 | 0.07 | 0.37 | 0.38 |
| deaths | +1 | 0.53 | 0.47 | 0.00 | 0.31 | 0.16 |
| deaths | +2 | 0.35 | 0.65 | 0.05 | 0.35 | 0.25 |
| deaths | +3 | 0.24 | 0.76 | 0.08 | 0.38 | 0.30 |
| deaths | +4 | 0.15 | 0.85 | 0.11 | 0.40 | 0.34 |

**Reading.** At +1 the median path (470) sits on the level, so the ±15 % band (405–546) holds 0.57 of the paths and the two
tails split the rest almost evenly (0.22 down, 0.21 up): one more week of this series is as likely to break the plateau
downward (a Nord-Kivu rebound fading, Ituri's 21-day decline continuing, an "ND"-type reporting day) as upward (a Mandima
or Katwa post-mortem batch, the Alimbongo/Kayna front, a Sunday like the last one). By +4 the compounding random walk has
carried 0.75 of the paths out of the band in one direction or the other (0.37 / 0.38), `plateau` (excursion-and-return)
reaches 0.07, and `continued_trend` falls to 0.18 — the arithmetic statement that a four-week-old plateau in a series with
a 14 % weekly noise is not expected to still look like one four weeks on. Deaths show more `peak_decline` at +1 (0.31 vs
0.22) because the death level (230) is above the +1 death median (219): the lagged ratio uses the four-week mean 0.472,
below week 41's own 0.50, so the +1 death week is centred 5 % under the level; the smaller NB size (60) adds spread.

**Against last run**: `any_substantial_change` for cases moves 0.43/0.59/0.70/0.82 → **0.43/0.63/0.74/0.82**; the only
material change is at +2/+3, where `G_LONGRUN = 0` (no longer pulling the paths gently down) and the slightly positive
`g0_mean` make the up and down tails symmetric where last run's were tilted toward `peak_decline` (0.33 vs 0.28 at +3).

---

## 6. Spillover

### 6.1 Method

`simulate_spread` evaluates, on every Numbers path, a weekly importation hazard per neighbour and integrates it:

- **Base rate** `base = (SPILL_PRIOR_EVENTS + SPILL_OBS_EVENTS) / (SPILL_PRIOR_CASES + SPILL_OBS_CASES)` = (2 + 1.7) /
  (3,470 + 6,800) = **3.60 × 10⁻⁴ export events per DRC confirmed case** — a Gamma-Poisson posterior mean. Prior: the Kivu
  2018–20 outbreak produced two export events to Uganda in 3,470 cases. Likelihood: this outbreak has produced **1.7
  weighted events** over the ~6,800 confirmed cases since Uganda's last import (16 Jul; cumulative ~2,300 then → 9,066 now):
  the Kenyan resident of DRC (Beni → Kampala 2 Oct → Nairobi 3 Oct, confirmed in Kenya 6 Oct; weight 1) and the confirmed
  Mutwanga patient who crossed into Uganda, died and was buried there (Mutwanga chief medical officer, 12 Oct; weight 0.7
  because Uganda's MoH reported "no new cases or contacts" on ~12 Oct and no Ugandan confirmation exists). Uganda's own
  May–July episode (15 imported + 5 locally acquired confirmed cases, last confirmed case 21 Jun, outbreak declared over
  27 Aug) is *not* counted in the likelihood because it was concurrent with the DRC declaration (day-0 seeding, not
  month-5 export); it is what defines Uganda's destination share and onward-transmission probability.
- **Current weekly hazard** `H_i,now = base × level_cases × SPILL_DEST_SHARE_i`, so Uganda's is 3.60e-4 × 470.2 × 0.58 =
  **0.098/week** (a 32.5 % four-week cumulative probability on a flat DRC path before the realised exposures). On each
  path the hazard scales with the simulated national weekly cases (`new_c / level_cases`); the provincial mix is held at its
  current value (both big provinces are inside the plateau; the descriptive border shares are Uganda 0.64, Rwanda 0.14,
  South Sudan 0.09, Tanzania 0.03, Zambia 0.02, Burundi 0.02, Angola 0.02, CAR 0.01, RoC 0.002 — see `BORDER_PROVINCES`).
- **Destination shares** (`SPILL_DEST_SHARE`, sum to 1 over the nine neighbours plus "other"):

| destination | share | rests on |
|---|---|---|
| Uganda | 0.58 | the only neighbour with realised precedent (2019 ×2; 2026 ×15 imports); every realised 2026 export passed through Uganda; Mutwanga HZ (24 confirmed, 5 in Kasindi town, no CTE or burial team there) and the Beni–Kasindi axis; shaded by the Kasindi/Mpondwe crossing being closed to passengers by Uganda since 27–28 May, PoE screening and "temporary travel bans to and from the DRC" (ECDC CDTR wk41) — which did not stop the 2 Oct transit or the Kasindi escapee |
| South Sudan | 0.10 | Dungu (Haut-Uélé) first case 6 Oct; Tedros (7 Oct): "new hotspots … close to the border with South Sudan"; South Sudan on "highest state of alert", readiness 65 %, no case |
| Rwanda | 0.07 | Goma–Gisenyi very high volume but prohibited for most travellers; Goma HZ one case ever; the southern-Lubero front (Kayna, Alimbongo) points toward Goma but AFC/M23 closed the Kanyabayonga axes; 30-day entry ban live |
| Central African Republic | 0.055 | Bas-Uélé (Dakwa, Ganga: 3 cases this week) and Sud-Ubangi (silent since 22 Sep) front CAR; IOM Mbomou mapping of informal crossings (5 Oct); Priority 1B |
| Republic of the Congo | 0.04 | Ubangi river corridor from a silent Sud-Ubangi; Priority 1B |
| Burundi | 0.04 | Sud-Kivu silent since 29 May; Priority 1B |
| Tanzania | 0.025 | Priority 2; Lake Tanganyika route from a quiet Sud-Kivu; new filovirus guideline (30 Sep) |
| Zambia | 0.015 | Priority 2; no affected province within 1,000 km |
| Angola | 0.015 | Priority 2; distant |
| other | 0.06 | Kenya-type air exports and medevacs (one realised event in 2026) |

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
- **Uganda's realised exposures** (independent of the DRC path; a Uganda-confirmed secondary case counts for
  `imported_case` — any origin — as well as `local_transmission`):
  - `UG_KAMPALA_CHAIN_P = 0.02`, timing (0.60, 0.90, 1.00, 1.00): the Kenya-confirmed traveller's < 24 h Kampala transit on
    2–3 Oct; Uganda announced no contacts or cases by 12 Oct; with incubation mean 6.3 d (sd 3.5) almost any secondary
    chain would be confirmed by 17 Oct, so only a small residual remains.
  - `UG_KASINDI_IMPORT_P = 0.10`, timing (0.60, 0.85, 1.00, 1.00): P(the event is as described) ~0.7 × P(Uganda publishes a
    confirmed case after the cutoff rather than folding the death into DRC's count, given "no new cases or contacts")
    ~0.15.
  - `UG_KASINDI_LOCAL_P = 0.10`, timing (0.30, 0.70, 0.90, 1.00): 0.7 × P(≥ 1 confirmed secondary case | an unsafe burial of
    a confirmed case in Uganda with no announced contact list) ~0.15, surfacing mostly in +1…+2.

### 6.2 Results (probability, cumulative by horizon)

| neighbour | imported_case +1/+2/+3/+4 | local_transmission +1/+2/+3/+4 |
|---|---|---|
| Uganda | 0.185 / 0.317 / 0.409 / 0.474 | 0.053 / 0.127 / 0.174 / 0.207 |
| South Sudan | 0.017 / 0.034 / 0.052 / 0.069 | 0.003 / 0.010 / 0.018 / 0.026 |
| Central African Republic | 0.009 / 0.019 / 0.029 / 0.039 | 0.001 / 0.006 / 0.010 / 0.015 |
| Rwanda | 0.012 / 0.024 / 0.037 / 0.049 | 0.001 / 0.004 / 0.007 / 0.010 |
| Republic of the Congo | 0.007 / 0.014 / 0.021 / 0.028 | 0.001 / 0.004 / 0.007 / 0.009 |
| Burundi | 0.007 / 0.014 / 0.021 / 0.028 | 0.001 / 0.004 / 0.007 / 0.009 |
| Tanzania | 0.004 / 0.009 / 0.013 / 0.018 | 0.001 / 0.002 / 0.004 / 0.005 |
| Zambia | 0.003 / 0.005 / 0.008 / 0.011 | 0.000 / 0.001 / 0.002 / 0.003 |
| Angola | 0.003 / 0.005 / 0.008 / 0.011 | 0.000 / 0.001 / 0.002 / 0.003 |
| **ANY_NEIGHBOUR** | **0.233 / 0.397 / 0.509 / 0.589** | **0.061 / 0.155 / 0.219 / 0.269** |

**How the DRC trajectory enters each neighbour's number.** Every hazard is proportional to the simulated national weekly
cases on that path, so the flat central path leaves the four-week cumulative hazard at its current-level value and the
`reacceleration` tail (0.21–0.38 of paths) is where most of the importation mass sits; the `peak_decline` tail lowers
it. Uganda and Rwanda are driven by Nord-Kivu + Ituri; South Sudan and CAR by Haut-Uélé / Bas-Uélé (Dungu's first case and
Dakwa's addition this fortnight are why those two hold second and fourth place despite a tenth of Uganda's flow); RoC and
CAR carry the Sud-Ubangi river exposure. Uganda's numbers decompose as: base hazard 0.098/week (0.094 at +1 → 0.325 at
+4 on a flat path) ⊕ Kasindi import 0.06 → 0.10 ⊕ Kasindi local 0.03 → 0.10 ⊕ Kampala residual 0.01 → 0.02.

**What moved versus last run.** Uganda's `imported_case` rises (0.09/0.19/0.27/0.33 → **0.19/0.32/0.41/0.47**) for three
reasons, in order of size: the base rate is up (3.07e-4 → 3.60e-4) because a second export event was reported; the
destination share is up (0.55 → 0.58) on Mutwanga/Kasindi's 24 confirmed cases; and the Kasindi escapee adds a realised
exposure that the Kampala transit (now 0.02, was 0.08) no longer provides. `ANY_NEIGHBOUR` imported_case at +4 is 0.59
(last run 0.45). Every other neighbour is within ±0.01 of last run. **Drivers not assessed**: any Ugandan statement on the
Kasindi death (none exists; the event is attested only by the DRC chief medical officer); Uganda-side contact numbers for
either exposure; IOM flow monitoring after week 37; any neighbour alert-tested counts for September–October (South Sudan's
last public figure is from July); per-country readiness scores (only the 55 % → 61 % average is published).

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
| epiforecasts `p_drc` (confirmed-pipeline ascertainment) | 0.56 | 0.50 | 30 % CrI 0.507–0.619, 90 % 0.365–0.823; cumulative infections 18,051–21,533 (30 %) vs 8,978 confirmed at 10 Oct ("roughly 1.6–3.3× as many") |
| epiforecasts onset-triangle ascertainment | 0.375 | 0.55 | "modelled onset ascertainment (median)" 30 % 0.342–0.41, 90 % 0.251–0.532 |
| MoH "confirmed = one third of all cases" | 0.35 | 0.60 | AP, 13 Oct: officials say "the confirmed cases account for only a third of all cases"; Africa CDC (8 Oct): "so many other people who are becoming sick, who are not tested, treated, or listed" |
| chain visibility | 0.40 | 0.60 | Africa CDC (6 Oct): "> 70 % of new cases … not previously listed or followed as contacts"; (8 Oct) "only 23 % of expected contacts … traced", contacts per case up to ~24; Nord-Kivu follow-up 76–79 %, Ituri "ND" on 10 Oct |
| alert cascade | 0.55 | 0.50 | MMWR 75(35): laboratory testing for 72 % of validated alerts × ~0.75 share of true cases that raise an alert; 9 Oct: 25 of 47 Ituri positives were corpse swabs; Mandima/Biakato without a laboratory |
| CFR coherence | 0.62 | 0.50 | observed confirmed CFR 48.3 %, delay-corrected 46.5 % (epiforecasts), the model's structural CFR 0.47–0.52 (30 %) vs the HCW cohort 28 % and historical BDBV 30–50 %; given death reporting ~0.8, a true CFR of 35–45 % implies rr_c ≈ 0.6–0.75 |

**Deaths** (`UR_SIGNALS_DEATHS`):

| signal | implied rr | logit sd | rests on |
|---|---|---|---|
| epiforecasts `death_ascertainment` | 0.895 | 0.45 | 30 % 0.879–0.914, 90 % 0.801–0.953 |
| community-death capture | 0.70 | 0.50 | 60–71 % of confirmed deaths are community deaths (DON 619: 264 of 372 since 25 Sep; INSP week 41 Mon–Sat: 120 of 188); Ituri safe-burial failures 21 % (23 of 108) on 10 Oct and 23–32 EDS failures/day; Nord-Kivu 48 carried-over EDS alerts on 9 Oct; an unswabbed or un-alerted community death is never counted (DRC reports zero probable deaths) |
| CFR coherence | 0.68 | 0.60 | rr_d = rr_c × observed CFR / true CFR with rr_c ≈ 0.5 and true CFR 35–45 % |

Signals that could **not** be assessed: any serosurvey; health-service utilisation after June (ACAPS' −42 % primary-care
use in four Ituri zones for Apr–Jun is too old); the share of suspected cases never tested after August (INSP prints
validated suspects and investigations but not tests per suspect); deaths still pending among recent cases (handled by the
lag mix in Numbers, not here); the Ituri contact and alert data missing on 10 Oct.

### 7.2 Results

| metric | quantity | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|
| cases | reporting_rate | 0.327 | 0.421 | **0.490** | 0.560 | 0.655 |
| cases | underreporting_rate | 0.345 | 0.440 | **0.510** | 0.579 | 0.673 |
| cases | underreporting_factor | 1.53 | 1.79 | **2.04** | 2.38 | 3.05 |
| deaths | reporting_rate | 0.651 | 0.743 | **0.797** | 0.843 | 0.893 |
| deaths | underreporting_rate | 0.107 | 0.157 | **0.203** | 0.257 | 0.349 |
| deaths | underreporting_factor | 1.12 | 1.19 | **1.25** | 1.35 | 1.54 |

Posterior logit mean/sd: cases −0.039 / 0.41; deaths +1.37 / 0.46 (printed by the script).

**Reading and reconciliation.** The case rate edges down from last run (0.505 → 0.490) because the Ministry's own
"one third" statement enters as a new signal and the chain-visibility and alert-cascade indicators did not improve
(Ituri "ND", 25 of 47 positives from corpses); it is held up by the published model, whose `p_drc` rose to 0.56 and whose
onset-based ascertainment rose to 0.375. Death reporting is unchanged (0.80). Implied true burden at the anchor: 9,066 /
0.490 ≈ **18,500 infections** (inside the model's 30 % CrI 18,051–21,533) and 4,381 / 0.797 ≈ **5,500 deaths**, an **implied
true CFR of 30 %** — at the low end of the historical BDBV range (30 % in 2007, 50 % in 2012) and consistent with the
health-worker cohort's 28 %. The tension with the model's structural CFR (0.47–0.52) persists: that estimate would want
either a higher case rate or a lower death rate than this pair; the pair adopted is the precision-weighted compromise, and
the CFR-coherence signals are what pull it toward the model.

---

## 8. Late reporting (recent-week backfill, cohort = week 41 by onset / by date of death)

### 8.1 Method

`simulate_late` draws, for each of 40,000 scenarios, a delay distribution and simulates a cohort of 400 *eventually
reported* events whose occurrence dates are uniform over the seven days of the week; it then computes the share reported
by the week's end and by 7, 14, 21, 28 days after it. `unreported_this_week` = 1 − share reported by day 0;
`late_report_fraction_+k` = share arriving during week +k; `still_unreported_+k` = share not yet reported at the end of week
+k. On every scenario `unreported_this_week = Σ late_+k + still_+4` and `still_+k = unreported_this_week − Σ_{j≤k} late_+j`
hold exactly; the CSV quantiles are taken across scenarios, so the identities hold only approximately for the medians (the
script prints the gap: +0.007 for cases, +0.004 for deaths). Never-reported cases are excluded by construction — they belong
to §7.

Delay for **cases** (onset → confirmed report), all named parameters:

- Fast component: Gamma with mean `LR_CASE_DELAY_MEAN = 7.3` days (scenario-varied by `exp(N(0, 0.15))`) and shape
  `LR_CASE_DELAY_SHAPE = 2.2`. Rests on the published model's decomposition (10 Oct build): onset-to-report Gamma shape
  0.91–1.09 × scale 1.95–2.73 (mean ≈ 2.3 days) plus report-to-laboratory-receipt mean **4.8–5.4** days (sd 3.6–4.2) — total
  ≈ 7.5 — and, directly, its **"share of eventual reports within 7 days of onset" = 0.526–0.541 (30 % CrI; 90 %
  0.50–0.567)**, which the mixture below reproduces (~0.53). Last run used 7.6 against a 7-day share of 0.507–0.520; the
  model's share rose, so the mean is shortened.
- Backlog component: with scenario probability `LR_CASE_BACKLOG_P = 0.08` (varied ×`exp(N(0, 0.5))`) the delay is instead
  Gamma(2, mean `LR_CASE_BACKLOG_MEAN = 21` days): retrospective investigation of community clusters and data harmonisation
  (ECDC: data "under continuous review and harmonisation"; Mandima/Biakato samples travelling > 100 km; Fataki → Bunia
  transfers blocked; the Sunday batch of 88; Ituri's "ND" day). Late confirmations enter the INSP series as *new* cases
  on the entry date, so they never revise the truncated week — the right-truncation is invisible on the report-date basis
  and must be read on the onset basis, which is what this block does.

Delay for **deaths** (death → confirmed-death report): fast Gamma mean `LR_DEATH_DELAY_MEAN = 3.3` (×`exp(N(0, 0.20))`),
shape 1.6; backlog p = 0.07, mean 18 days. In-care deaths of confirmed cases (~36 % of deaths) are reported the next day;
community deaths are confirmed by post-mortem swab in 1–4 days, with the EDS tables' carried-over alerts (Ituri 23–32
failures/day, Nord-Kivu 48 on 9 Oct) as the visible queue. Deaths are therefore **faster** than cases: a death is an event
with a swab, an onset is a date recalled at investigation.

Signals not assessed: INSP's onset-basis curve carries no cumulative *n*, so the level of the onset triangle cannot be
measured from the primary source; the 14/21/28-day shares are not published by the model (only the 7-day share), so the
tail shape is this run's.

### 8.2 Results

| metric | quantity | horizon | lo90 | lo50 | median | hi50 | hi90 |
|---|---|---|---|---|---|---|---|
| cases | unreported_this_week | 0 | 0.682 | 0.738 | **0.772** | 0.805 | 0.845 |
| cases | late_report_fraction | +1 | 0.425 | 0.465 | **0.490** | 0.513 | 0.545 |
| cases | late_report_fraction | +2 | 0.118 | 0.157 | **0.188** | 0.215 | 0.253 |
| cases | late_report_fraction | +3 | 0.022 | 0.037 | **0.052** | 0.068 | 0.097 |
| cases | late_report_fraction | +4 | 0.005 | 0.012 | **0.018** | 0.025 | 0.040 |
| cases | still_unreported_fraction | +1 | 0.170 | 0.230 | **0.277** | 0.328 | 0.402 |
| cases | still_unreported_fraction | +2 | 0.042 | 0.068 | **0.090** | 0.118 | 0.165 |
| cases | still_unreported_fraction | +3 | 0.012 | 0.025 | **0.037** | 0.050 | 0.078 |
| cases | still_unreported_fraction | +4 | 0.005 | 0.012 | **0.017** | 0.027 | 0.042 |
| deaths | unreported_this_week | 0 | 0.368 | 0.432 | **0.480** | 0.530 | 0.600 |
| deaths | late_report_fraction | +1 | 0.312 | 0.363 | **0.398** | 0.430 | 0.470 |
| deaths | late_report_fraction | +2 | 0.017 | 0.032 | **0.045** | 0.062 | 0.097 |
| deaths | late_report_fraction | +3 | 0.003 | 0.010 | **0.015** | 0.022 | 0.035 |
| deaths | late_report_fraction | +4 | 0.000 | 0.005 | **0.008** | 0.012 | 0.020 |
| deaths | still_unreported_fraction | +1 | 0.035 | 0.057 | **0.080** | 0.108 | 0.157 |
| deaths | still_unreported_fraction | +2 | 0.010 | 0.022 | **0.032** | 0.045 | 0.075 |
| deaths | still_unreported_fraction | +3 | 0.005 | 0.010 | **0.017** | 0.025 | 0.042 |
| deaths | still_unreported_fraction | +4 | 0.002 | 0.005 | **0.010** | 0.015 | 0.025 |

**Reading.** Three-quarters of the week-41 onset cohort's eventual confirmed reports had not been made by Sunday 11 Oct —
because with a mean onset-to-confirmation delay of ~7 days an onset on the Thursday of the week has a one-in-four chance
of being confirmed by Sunday and an onset on the Sunday almost none. Half the cohort arrives during the +1 week, another
19 % in +2; 1.7 % arrives after four weeks (the backlog component). Deaths are far less truncated (48 % unreported at week
end, 8 % after one more week). The right-truncation magnitude is large in fraction terms but modest in *count* terms for the
report-date series the Numbers block forecasts, because the report-date series is by construction complete (see §9.4).

---

## 9. Cross-deliverable reconciliation

### 9.1 Numbers ↔ Turning points
Same 40,000 paths. The regime probabilities in §5 are the shares of paths whose *new* reported cases (deaths) at the end of
+k fall in each regime zone; the median is never classified alone. Check: at +1 the median case path (470) has
r = log(470/470.2) = −0.000, inside the ±0.15 band, and `continued_trend` (0.57) is indeed the largest component; at +4
the median (472) has r = +0.004, still inside the band, but `continued_trend` is only 0.18 because the band holds the
median and little else once the random walk has compounded — the two tails (0.37 / 0.38) are the distribution's spread,
not a directional call.

### 9.2 Numbers ↔ Underreporting
The Numbers block forecasts *reported* counts under **stable ascertainment** over the four weeks: no trend is imposed on the
reporting rate and none is in the data (positivity is falling on rising volume, contact follow-up is flat at 80–84 %, the
alert volume is flat; the detection-raising and detection-suppressing events of §2.5 are of the size of the shock mixture,
not of a trend). The death-to-case ratio in Numbers (0.47) is the *reported* ratio, and it is consistent with the
ascertainment pair: true CFR × rr_d / rr_c = 0.297 × 0.797 / 0.490 = 0.483 — the reported ratio is reproduced from the
underreporting pair (the two blocks were built to agree on this identity).

### 9.3 Late reporting ↔ Underreporting
The two partition the cohort's missing reports: §7 covers reports that never arrive (51 % of true cases, 20 % of true
deaths at the median), §8 the delay among the 49 % / 80 % that do. Implied share of the week-41 cohort's **true** cases
reported by +k, `reporting_rate × (1 − still_unreported_+k)` at the medians: **0.35 / 0.45 / 0.47 / 0.48** (cases);
**0.73 / 0.77 / 0.78 / 0.79** (deaths). Plausible: by a month after the week the reported count of that week's onsets is
essentially its permanent value, about half of the true onsets; the deaths of that week are ~75 % counted within a week.

### 9.4 Late reporting ↔ Numbers
The Numbers block is on the report-date basis, on which INSP's cumulative is complete every day (the zero-revision run now
extends to 49 days, the two unpublished SitReps notwithstanding). Backfill of week-41 onsets shows up in Numbers as *new*
reports in the +1 and +2 weeks: at the medians, 0.49 × (eventual week-41 onset reports) arrives in +1, i.e. roughly half of
the 470 forecast for +1 is late confirmation of week-41 onsets — which is why the +1 week's reported count is largely
determined by onsets that have already happened, and why one week cannot settle whether the plateau holds. The Sunday
batch of 88 is read in this light: post-mortem confirmations of deaths in the preceding days, not a change in onsets. The
backlog assumption (8 % of cases confirmed > 2 weeks after onset) is the same one that motivates the reporting-shock
mixture in Numbers (`P_SHOCK = 0.12`).

### 9.5 Spillover ↔ the rest
Same anchor (11 Oct), same paths, same hotspot read: Ituri 53 % / Nord-Kivu 40 % of the last two weeks' incidence, both
inside the plateau; Haut-Uélé/Bas-Uélé (Dungu, Dakwa) the outward-pointing salient toward South Sudan and CAR; Mutwanga/
Kasindi the Uganda front; Sud-Ubangi the river exposure. The flat central path leaves every neighbour's four-week hazard
at its current-level value; the `reacceleration` tail of §5 is where the importation mass concentrates. Uganda's
local_transmission (0.21 at +4) sits below its imported_case (0.47) by the factor ONWARD_P × lag structure plus the
Kasindi local exposure, and ANY local (0.27) < ANY imported (0.59).

---

## 10. Self-check (run by `--check`, all passed)

- **Numbers** 16 rows; header exact; all 19 quantile columns non-decreasing within every row; non-negative integers;
  cumulative ≥ anchor at every quantile and non-decreasing across horizons; `+1` cumulative = anchor + `+1` new at every
  quantile (9,066 + 339 = 9,405 … 9,066 + 644 = 9,710; 4,381 + 155 = 4,536 … 4,381 + 305 = 4,686).
- **Turning points** 40 rows; `continued_trend + any_substantial_change = 1` and
  `any_substantial_change = plateau + peak_decline + reacceleration` exactly at every metric × horizon; regimes derived from
  the Numbers paths; non-monotone across horizons where the paths say so.
- **Spillover** 80 rows; non-decreasing in k; `local ≤ imported` everywhere; `max_i p_i ≤ ANY ≤ min(1, Σ_i p_i)` at every
  event × horizon on the rounded values (e.g. imported +4: max 0.474 ≤ 0.589 ≤ 0.727).
- **Underreporting** 6 rows; each quantity's quantiles ordered; `underreporting_rate` = 1 − flipped `reporting_rate` and
  `underreporting_factor` = 1 / flipped `reporting_rate` within rounding; `reporting_rate` ∈ (0, 1].
- **Late reporting** 18 rows; fractions ∈ [0, 1]; `still_unreported` non-increasing in k and ≤ `unreported_this_week` at
  every quantile; identities exact on every scenario, median gaps +0.007 / +0.004.
- Shared frame: `forecast_date` 2026-10-14, `anchor_date` 2026-10-11, `days_from_anchor` 7/14/21/28, horizon dates
  identical across the four horizon-bearing CSVs; `current_week_ending` 2026-10-11; `country` = `DRC`,
  `source_countries` = `DRC`. `python3 scripts/validate_forecasts.py` (the repository's validator for the runs to
  2026-09-22) still passes for those nine runs.

---

## 11. Limitations

1. **The anchor Sunday is a Ministry figure relayed by the wires, not an INSP SitRep.** If the 9,066 / 4,381 refers to
   12 Oct rather than 11 Oct, the anchor is ~44 cases / ~23 deaths too high and week 41 is ~420 rather than 463; the +1
   cumulative band (9,405–9,710) contains either reading, the +1 `new` band is unaffected in width, and the level blend
   would move from 470 to ~445 (median path ~5 % lower). The imputation the script would otherwise use (53 / 32) is
   printed beside the override.
2. **Four weeks of plateau are four noisy weeks.** The series has reverted from every apparent trend this quarter; hence
   `SHRINK_TREND = 0.5`, `G_LONGRUN = 0`, and a ±15 % plateau band that holds only 0.57 at +1.
3. **Nord-Kivu is at 95 % bed occupancy** with a third of confirmed patients outside standardised structures and AFC/M23
   road closures around the southern front: the one province where a step change upward would not be an artefact.
4. **No serosurvey.** Every underreporting signal is surveillance-derived and shares blind spots; `UR_EXTRA_SD` is the
   acknowledgement, not a measurement. The Ministry's "one third" is a statement, not an estimate with an interval.
5. **The onset triangle's level is not measurable** from INSP; the late-reporting shape beyond 7 days is this run's.
6. **Spillover rests on a base rate** from one prior outbreak and two reported export events, one of them attested only by a
   DRC-side official; Uganda has published nothing since 6 Oct, so Uganda's clean sheet is attested by WHO/ECDC/US CDC
   rather than evidenced by Uganda, and neighbour alert data for October do not exist in any published source.
7. **The published model's confirmed-case stream is biased high** (pooled bias +0.38, relative CRPS skill 5.5 vs a
   persistence baseline; three consecutive one-week overshoots); its Rt and ascertainment are used as signals, never as
   anchors. Its joint fit passes convergence checks this build (R-hat 1.015, ESS 124, 0 divergences).
8. **Structural**: the late-reporting block and the underreporting block are linked only through the reconciliation in
   §9.3; the "recoverable" cohort is defined as eventually-reported, so `still_unreported_+4` is a pure delay tail (1.7 %).

---

## 12. Summary

Anchor Sunday 11 Oct 2026: **9,066 confirmed cases / 4,381 confirmed deaths** (INSP N-0149 of 10 Oct, 8,978 / 4,336,
verified from the PDF and reproduced by ECDC and US CDC, plus the Ministry's 11 Oct figure of 88 / 45 relayed by AP,
Reuters and Al Jazeera on 13 Oct). Week 41 printed 463 / 233, the fourth week of a volatile plateau (383–487) in which
Nord-Kivu's rebound (41 % of cases; Katwa, Beni, Mabalako, Lubero, Alimbongo) offsets Ituri's slow decline, positivity
falls on rising volume, and the published model's Rt has moved to 1.05–1.19 (30 % CrI) while the Ministry says the peak is
behind. The central path is flat: +1 median 470 new cases (90 % 339–644), 4-week cumulative median 10,971 (10,258–12,225);
deaths 219 at +1 and 5,277 cumulative at +4. The turning-point block, read off the same 40,000 paths, gives the plateau
0.57 at +1 with symmetric 0.22 / 0.21 tails, and by +4 a three-way split (0.18 persists, 0.37 breaks down, 0.38 breaks up).
Spillover rises on two realised exports — the Kenya case via Kampala and a confirmed Mutwanga patient who died in Uganda —
to ANY_NEIGHBOUR imported case 0.23 → 0.59 across the four weeks, Uganda 0.19 → 0.47, every other neighbour ≤ 0.07. Case
reporting is nowcast at 0.49 and death reporting at 0.80 (implied true CFR 30 %), and 77 % of week 41's eventually-reported
cases (48 % of deaths) were still unreported at the anchor, almost all arriving within two weeks. The five deliverables share
one anchor, one path set and one ascertainment pair, and every identity between them is checked in code.
