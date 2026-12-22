# Recorded industrial datasets for discrete machines

Research for issue #2 (map #1). Checked 2026-12-22 against dataset landing pages, papers and, where marked **inspected**, the downloaded data itself. Anything not confirmed from a primary source is marked *unverified*.

## Answer in brief

One recorded dataset fits FactoryPulse well: the **SME Manufacturing Dataset** (Atzeni et al., 2023). It has 9 machines (Company A) over about 19 months with a **produced-items count, machine status, cycle time and power** in every row. A second company in the same release adds 18 machines with status and power, but no counts. It covers **Availability and Performance** of OEE. It has **no scrap or quality data, no orders and no shift calendar**, so Quality and all planning context must be configured or simulated. The catch: it has **no formal licence**, only "provided freely for research and educational purposes".

No free recorded dataset found here supports **full OEE** (availability + performance + quality on the same machines). Quality labels exist only in single-machine lab or DoE datasets.

## Ranked shortlist for FactoryPulse

| Rank | Dataset | Machines | Why / why not |
|---|---|---|---|
| 1 | SME Manufacturing Dataset, Company A | 9 anonymised discrete machines | Real shop floor, ≥3 comparable machines, ~19 months, item counts + states + cycle time + power. Gaps: no quality, orders or shifts; rows are 5-minute aggregates, not a raw signal; licence informal. |
| 2 | SME Manufacturing Dataset, Company B | 18 anonymised machines | Real, 1 year at 1-minute cadence, rich states (Production / Standby / Loading / Tooling / Alarm) + power. No item counts, so performance and cycle counting are impossible without simulation. Good for availability and state monitoring. |
| 3 | KIT SPARK (TEC workshop) | 5 CNC mills/mill-turns + 3 lathes + wire EDM | Real, 5 s three-phase power, all of 2024, CC BY 4.0. A raw signal to derive run/idle/off states from. But it is a one-off prototyping job shop ("highly individualized fabrication tasks"), so it has no repeating cycles and no counts or labels. Availability only. |
| 4 | Bosch CNC Machining | 3 CNC milling machines | Real, CC BY 4.0, 2 kHz vibration, 15 operations, good/bad labels. But it is cut into per-operation snippets (only month/year time context), not a continuous timeline. Labels are vibration anomalies, not part scrap. Signal processing heavy. |

Not usable as the main source (single machine, synthetic, or not discrete): see the table at the end.

### Combinations that could be made consistent

- **SME Company A + configured master data (best option).** Map the 9 assets to fictitious machines. Use the `product` IDs from the labelled subset (14 products, 3 machines, 3 weeks) as a seed for a product table. Configure shifts and ideal cycle times; the observed cycle times give realistic values. Simulate **scrap** as a fraction of `items` so the Quality factor exists. All variability in the actuals (states, counts, cycle times) stays real. Replay with re-timing to the present for streaming.
- **SME Company A + Company B.** Both come from the same retrofit platform (4ZeroBox, MQTT to the Zerynth cloud) but use different state vocabularies. Company B machines would be monitoring-only (no counts). Possible, but mixing two plants adds mapping work for little gain.
- **SPARK or Bosch signals + SME counts**: not consistent. They are different machines, plants and time periods. Pairing them would mean fabricating a relationship, which is closer to simulation than to real data.

## Candidates in detail

### 1. SME Manufacturing Dataset (Companies A and B): **inspected**

- **Source:** repo https://github.com/HumanCenteredTechnology/SME-Manufacturing-Dataset. Paper: Atzeni, Ramjattan, Figliè, Baldi, Mazzei, "Data-Driven Insights through Industrial Retrofitting: An Anonymized Dataset with Machine Learning Use Cases", *Sensors* 23(13):6078, 2023, https://www.mdpi.com/1424-8220/23/13/6078
- **Setting:** two anonymised "medium-sized companies" in discrete manufacturing. The paper names neither sector nor machine type (*unverified* what the machines are). Data come from a retrofit: a 4ZeroBox IoT unit with a current clamp, sending over MQTT to the Zerynth cloud (paper).
- **Company A (`company_A.csv`, 80 MB):** inspected. 1,520,330 rows; **9 assets (0–8)**; 2021-03-30 → 2022-10-27, roughly continuous for every asset (about 8–10k rows per asset per month).
  - Columns: `ts`, `asset`, `items` (items produced in the span), `status` (0 idle, 1 manual production, 2 automatic production, 3 alarm/interrupted), `status_time`, `power_avg` (kW), `cycle_time` (s), `alarm`.
  - **Cadence (observed):** 90% of rows fall on 5-minute boundaries, and extra rows appear at state changes. The paper says "rows were produced at a 1 min frequency"; the published file is 5-minute plus events. The paper also describes 7 months, but the repo was updated in Aug 2025 and now holds about 19 months.
  - **Semantics caveats (observed):** `cycle_time` is capped at 60. For asset 4, 11–12 items per 5-minute row match a `cycle_time` of about 28.5 s, so it looks like the mean cycle time per item. For most other assets the median is exactly 60, which suggests clipping (the paper: "values above 60 in time-related columns were replaced"). `status_time` is also capped at 60. `power_avg` contains outliers up to 16,777,216 (the paper says measurement errors were kept on purpose). Total `items` is about 3.27 M.
- **Company A labelled subset:** 14,492 rows, 3 assets, 2022-08-31 → 2022-09-21, plus a `product` column (IDs 0–13).
- **Company B (`company_B.zip` → `company_B.csv`):** inspected. 1,568,736 rows; **18 assets**; 2021-11-16 → 2022-11-16; 1-minute cadence. Columns: `status` (Production, Standby, MachineOn, Alarm, Loading, Tooling), `alarm_time`, `loading_time`, `tooling_time`, `maintenance_time`, `support_time`, `power_avg/min/max`. **No item counts.**
- **OEE content:** availability (states) yes; part ground truth: an `items` count per interval (A only), not individual cycle boundaries; ideal cycle time: none (observed cycle time only); scrap/quality: **none**; orders/products: product ID in the A subset only; shift calendar: **none**.
- **Licence:** **no licence file**; the GitHub API reports `license: null`. The README says "provided freely for research and educational purposes" and asks for citation. The CC BY on the MDPI page covers the article, not the data. A capstone is educational use, but redistributing the data (for example in a public repo) is not clearly permitted. Safer to download it at build time and not commit it.
- **Access:** CSV and zip files in the git repo (about 100 MB in total).

### 2. KIT SPARK: high-resolution energy data, Karlsruhe (successor to HIPE)

- **Source:** Sievers, Bischof, Blank, Simon, "High-resolution energy data from a sustainable industrial production area in Karlsruhe", *Scientific Data* 13:310 (2026), https://doi.org/10.1038/s41597-026-06955-4 (PDF read via https://publikationen.bibliothek.kit.edu/1000191069). Data: RADAR4KIT, https://doi.org/10.35097/bjdg3m3rg5jv3skk (repository record itself not opened; *unverified* beyond the paper).
- **Machines:** 22 machines plus PV. TEC workshop: 5-axis mills Chiron 800, DMG Mori DMF 300/8 and DMU 125 monoBLOCK; mill-turn DMG Mori CTX beta 800 TC; mill Deckel Maho DNG 50 evo; lathes VDF Boehringer 48 S, Weiler E 30 D2 and E 110; wire EDM Mitsubishi MV 2400 R; plus a chiller and a cooler. EPI electronics line: pick-and-place, screen printer, solder oven, chip saw, chip press and others.
- **Duration and sampling:** EPI 2018–2024, TEC 1 Jan – 31 Dec 2024; **5 s**; Europe/Berlin timestamps.
- **Signals:** up to 190 electrical quantities (voltages, currents, active/reactive/apparent power, harmonics, THD); TEC records 125 quantities. Exogenous files: prices, emissions, weather, holidays.
- **OEE content:** none beyond the signal. TEC is described as "highly individualized fabrication tasks, resulting in irregular and diverse electrical load profiles", so there are no repeating cycles. No counts, states, orders or quality.
- **Licence:** CC BY 4.0. **Access:** `.csv.xz` files per machine, quantity and year.

### 3. HIPE (KIT, 2017)

- **Source:** https://www.energystatusdata.kit.edu/hipe.php; Bischof et al., ACM e-Energy 2018, https://dbis.ipd.kit.edu/download/eenergy18eda-final3.pdf
- **Machines:** 10 plus the main terminal of an electronics plant making small batches (<1000 pieces): PickAndPlaceUnit, SolderingOven, WashingMachine, ScreenPrinter, VacuumPump1/2, HighTemperatureOven, VacuumOven, ChipSaw, ChipPress. All different types, so **not comparable**.
- **Duration and sampling:** 2017-10-01 → 2018-01-01 (3 months); about 5 s.
- **Signals:** power, voltage, current, frequency and harmonics (114 or 362 columns). No production labels.
- **Licence:** CC BY 4.0. **Access:** zip download, 1.33 GB packed / 30.6 GB unpacked. Superseded by SPARK.

### 4. Bosch CNC Machining

- **Source:** https://github.com/boschresearch/CNC_Machining; Tnani, Feil, Diepold, Procedia CIRP 2022.
- **Machines:** 3 brownfield CNC milling machines (M01–M03), each running 15 operations (OP00–OP14).
- **Duration and sampling:** six timeframes of about six months each between Oct 2018 and Aug 2021; **2 kHz** tri-axial vibration (Bosch CISS).
- **Ground truth:** labels "good" or "bad" (anomalous vibration) per operation recording. File names carry machine, month/year and operation, so there are no absolute timestamps, idle time or a continuous timeline.
- **Licence:** data CC BY 4.0 (code BSD-3). **Access:** HDF5 files in the git repo.
- **OEE content:** process-level anomaly labels only, with no states, counts, orders or shifts.

### Not suitable as the main source

| Dataset | Source | Why excluded |
|---|---|---|
| Sound dataset of discrete manufacturing operations (17 machines, 9 companies, incl. 8 stamping presses) | *Data* (MDPI) 11(12):357, https://mdpi.com/2306-5729/11/12/357; Harvard Dataverse https://doi.org/10.7910/DVN/OMBSTN; CC BY 4.0 | Only 28.9 h in total, 48 kHz audio, 6,598 annotated operation events. Good cycle ground truth, but far too short and audio processing heavy. Per-machine split of the stamping recordings *unverified*. |
| Pneumatic pressure & current time series (Jožef Stefan Inst.) | *Data in Brief* 55:110619 (2024), https://pmc.ncbi.nlm.nih.gov/articles/PMC11239481/; Mendeley https://doi.org/10.17632/ypzswhhzh9.2; CC BY 4.0 | 1 end-of-line test station, 7 days, about 150 units, 100 Hz, PLC state log (24 steps). Real cycle ground truth, but only one machine. |
| Injection-moulding production data with quality labels (SKZ / Fraunhofer IPA) | https://b2share.eudat.eu/records/k0v7s-jf859; CC BY 4.0 | 1 KraussMaffei 160-750PX, 564 parts from a DoE, OK/NOK per part. One machine, lab experiment. |
| Data Model for Injection Molding and Blow Molding | https://data.mendeley.com/datasets/gtnb4j7bfx (doi 10.17632/gtnb4j7bfx.1); CC BY 4.0 | One row per production order (date, machine, shift, product, target qty, good/rejected units, cycle time). Batch MES-style data with no signal. Machine count and period not stated; the xlsx (4.8 MB) could not be downloaded (Cloudflare block), so its contents are *unverified*. Possibly useful as a **template for realistic order and scrap master data**. |
| NIST SMS Test Bed (MTConnect, Mazak/Hurco/GF machine tools) | NIST AMS 200-2, https://doi.org/10.6028/NIST.AMS.200-2; NIST data records mds2-1464 / mds2-1465 | Would have been ideal (real MTConnect from 8 machine tools), but `smstestbed.nist.gov` does not resolve (DNS failure, checked 2026-12-22). VDS, QDR and TDP are unreachable. |
| HIPE | see above | Superseded by SPARK; heterogeneous machines. |
| Kaggle "OEE" / "production operations" datasets, AI4I 2020 | e.g. databasesample.com "Manufacturing OEE dataset" | Synthetic, so they fall under option (b)/(c), not recorded data. |
| Bosch Production Line Performance (Kaggle competition) | not opened | Anonymised station measurements per part; competition data terms likely restrict reuse (*unverified*). |

## Implications for the map

- **Full OEE from recorded data alone: not feasible.** No free dataset combines states, counts and scrap for ≥3 machines. Quality must be simulated (a scrap rate on real counts) or dropped.
- **Cycle-counter fallback from a raw signal: not feasible with recorded data.** Candidates with a raw high-rate signal either lack repeating cycles (SPARK TEC), are snippets (Bosch), or are tiny (sound, pneumatic). SME Company A gives counts directly, already aggregated, so no counting from a signal is needed.
- **Most realistic path:** SME Company A as the real backbone (states + counts + cycle time + power for 9 machines), replayed and re-timed for streaming, plus configured shifts, products and ideal cycle times and a simulated scrap layer. Licence risk: informal "research and educational" terms; do not redistribute the raw files.
