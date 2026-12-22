# Data sources for the Full OEE profile

Research for issue #10 (map #1). Checked 2026-12-22 against dataset landing pages, repository APIs (Zenodo, 4TU.ResearchData, Mendeley Data, GitHub), papers and licence texts. Sources marked **inspected** were downloaded and read (outside the repo, not committed). Anything not confirmed from a primary source is marked *unverified*.

Scored against [source-scoring-criteria.md](source-scoring-criteria.md). Search framing: MES / PLC execution data, manufacturing event logs (process mining), OEE / downtime / scrap datasets, learning-factory and test-bed data, published synthetic MES datasets. Findings from #2 (SME Manufacturing Dataset, SPARK, Bosch CNC, …) are not repeated, apart from one correction (Mendeley injection / blow moulding, below).

## Answer in brief

- **One real source passes Full OEE:** the **Production Analysis with Process Mining Technology** log (Levy, 4TU.ResearchData, 2014). It is an MES / ERP production-report export from a machining job shop: about 3 months (Jan–Mar 2012), 4,543 reports, 225 work orders, **5 comparable turning & milling machines** (plus grinders and others). Each report has machine, start / end timestamp (minute), report type (setup / production / breakdown), qty completed, qty rejected, qty to MRB and a rework flag, plus work-order quantity and part. Caveats: sparse (about 200–270 reports per machine), no downtime reason codes in the CSV, no shift calendar or ideal cycle time, report-type codes not documented (*meaning inferred*), and the licence is **non-commercial** (4TU General Terms of Use), which fits this capstone.
- **Two real sources have the best OEE data found but fail "≥ 3 machines":** the **heavy clay brick line** (Evocon OEE tool, daily A / P / Q, good / total quantities, 3,600+ stop events with reason, type, location and product, CC BY 4.0) and the **stretch blow moulding machine** (shift-level good / reject counts, 2,146 downtime records with order, product, cause and Six-Big-Loss category, CC BY 4.0). Each covers one line / one machine. Both are strong **templates** for reason-code vocabularies, stop types and realistic loss distributions.
- **Synthetic MES generators pass on paper** (MIT-licensed `oee-analytics`, `mes-data-pipeline`): multiple machines, states with reason codes, good / scrap counts, shifts. They are small personal projects, ranked below real and test-bed data, and offer nothing a self-written simulator (#4) would not.
- **No source serves both profiles.** No candidate pairs a raw signal with MES quantities on ≥ 3 machines.

## Scoring table

Values per criteria doc. "Pass" = all must-haves of that profile met. Rows ordered by fit.

| Source | 1 Discrete | 2 Cost €0 | 3 Licence OK | 4 Machines ≥ 3 | 5 Raw signal shows cycles | 6 Quantity labels | 7 Time-resolved state (A) | 8 Scrap / quality (Q) | 9 Order / product / operation | 10 Shift calendar | 11 Comparable machines | 12 Labels time-aligned with raw signal | Full OEE | Cycle counter |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Levy, Production Analysis with Process Mining (4TU) | Y | Y | Y (non-commercial) | Y (5 turning & milling, 2 round grinding, ~20 others) | N | Count (per report interval, start / end timestamps) | Y (setup / production / breakdown intervals; idle = gaps) | Y (rejected, MRB, rework flag) | Y (work order, order qty, part, operation) | N | Y | N | **Pass** | Fail |
| Synthetic: `oee-analytics` generator (GitHub) | Y | Y | Y (MIT) | Y (4, configurable) | N | Count | Y | Y | Y (ideal cycle time per machine) | Y | Y | N | Pass (synthetic) | Fail |
| Synthetic: `mes-data-pipeline` simulator (GitHub) | Y | Y | Y (MIT) | Y (6) | N | Count (good / scrap per 5 min) | Y (state events + reason codes) | Y | *unverified* | Y (3 shifts) | N (CNC, injection moulding, packaging) | N | Pass (synthetic) | Fail |
| Heavy clay brick line OEE & downtime (Zenodo) | Y | Y | Y (CC BY 4.0) | N (1 line; OEE at the extrusion–cutting station) | N | Count (per day) | Y (stop log with start / end) | Y (good / total qty per day) | Y (product code per stop) | Y (one shift 07:15–15:30, documented) | n/a | N | Fail (machines) | Fail |
| Stretch blow moulding, PET bottles (Zenodo) | Y | Y | Y (CC BY 4.0) | N (1 machine, SBM001) | N | Count (per shift) | Y (downtime records with duration; no clock times) | Y (good / reject per shift) | Y (production order, product) | Y (3 shifts) | n/a | N | Fail (machines) | Fail |
| Data Model for Injection Molding and Blow Molding (Mendeley) | Y | Y | Y (CC BY 4.0) | *unverified* | N | Count (per order) | N (*unverified*; production vs downtime time ratio only) | Y (rejected / good units) | Y (order, machine, shift, product) | Y (shift no.) | *unverified* | N | Fail (*unverified*: no state timeline) | Fail |
| Beverage bottling line (Zenodo) | Y | Y | Y (CC BY 4.0) | N (1 line) | N | Count (per day / hour) | Y (downtime event log, ms timestamps) | N | N (product type only) | N | n/a | N | Fail | Fail |
| THWS series production, 5-axis CNC milling (Zenodo) | Y | Y | Y (CC BY 4.0) | N (1 Hermle C600 U) | Y (NC variables, 1–3 s) | Not available (phase labels only) | Y (phase labels incl. changeover / idle) | N | Y (13 series orders, product changeovers) | N | n/a | N | Fail | Fail (machines, no counts) |
| Hourly OEE time series (Zenodo) | Y | Y | Y (CC BY 4.0) | Y (H2 = 4 presses, aggregated) | N | Not available | N | N | N | N | Y | N | Fail | Fail |
| TV-ALP television assembly log (GitHub) | Y | Y | N (no licence) | Y (manual stations) | N | Timestamps (per unit per station) | N | N | N | N | N | N | Fail | Fail |
| DASCEN-LF learning factory (Zenodo) | Y (disassembly) | Y | Y (CC BY 4.0) | Y (3–5 workstations) | N | Timestamps (*unverified*) | *unverified* | Y (4 quality types of returned products) | Y (60 orders) | N | N | N | Fail (6 short experiments, disassembly) | Fail |
| Festo CP Factory telemetry, GJU (GitHub) | Y | Y | N (no licence) | Y (4 stations) | Y (1 Hz power, PLC tags) | Timestamps (MES4, *unverified* in data) | Y | N | *unverified* | N | N | Y (*unverified*) | Fail | Fail (licence, minutes-long runs) |
| Synthetic OCEL logs: manufacturing-maintenance (FlowVault), hinge production sOCEL (Zenodo) | Y | Y | Y (CC BY 4.0 / CC BY-SA 4.0) | *unverified* / Y (3 workstations) | N | Timestamps (events per object) | *unverified* | *unverified* | Y | Y (hinge: 7:30–15:00 with lunch) | *unverified* | N | Fail (*unverified* counts / scrap; not inspected) | Fail |

## Additional info per source

### 1. Production Analysis with Process Mining Technology (Levy): **inspected**

- **Source:** Dafna Levy (2014), NooL – Integrating People & Solutions, 4TU.ResearchData, https://doi.org/10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399 (record 12697997). Files: `Production_Data.csv` (634 kB) and a slide deck `MI_-Eng.pdf`. Tags: IEEE Task Force on Process Mining, event logs.
- **Real / test-bed / simulated:** the deck says "Production reports data are exported from the ERP or MES". Presented as real (anonymised: workers as `ID4932`, machines as `Machine 4`), but the company is not named, so *unverified* that it is unaltered real data.
- **Delivery:** file (CSV). **Reliability:** static archive.
- **History length:** 2012-01-02 → 2012-03-30 (about 3 months). Timestamps at night (e.g. 23:24) suggest multi-shift or 24 h operation.
- **Continuous timeline vs snippets:** continuous log, but sparse: reports only cover recorded work; gaps between reports are unrecorded (idle or not reported). Report intervals sum to 800–1,500 h per turning machine over about 2,150 h.
- **Columns:** `Case ID` (work order), `Activity` (operation), `Resource` (machine / work centre), `Start Timestamp`, `Complete Timestamp`, `Span`, `Work Order Qty`, `Part Desc.`, `Worker ID`, `Report Type`, `Qty Completed`, `Qty Rejected`, `Qty for MRB`, `Rework`.
- **Counts (observed):** 4,543 rows, 225 work orders, 30 resources. Report types: D 3,785, S 705, B 53. Qty completed 92,519; rejected 593 (most at `Quality Check 1`); MRB 105; rework flag on 32 rows. Parts: Cable Head, Ballnut, Spur Gear, Housing, Punch Holder, …
- **Comparable machines (observed):** Machines 4, 5, 6, 8, 9 – Turning & Milling (198–271 reports each, 3–15 `B` reports each); Machines 2, 3 – Round Grinding; several grinders (10, 11, 12, 27).
- **Granularity:** events (one row per production report per operation and machine).
- **Event types:** setup (`S`), production (`D`), breakdown (`B`), counts, rejects. The letters are **not defined** in the data; the meaning is inferred from the counts (`B` rows always 0 qty) and from the deck's "Analysis of Breakdowns" section (*inferred*).
- **Downtime / scrap reason codes:** N in the CSV (the deck shows "Statistics of the Breakdown Reasons", but no reason column is published).
- **Timestamp resolution:** minute.
- **Licence:** 4TU General Terms of Use (https://doi.org/10.4121/resource:terms_of_use): attribution required, remix and build upon "only for noncommercial purposes", redistribution allowed with acknowledgement, users should report publications to 4TU. OK for a public, non-commercial capstone repo.
- **Known quality issues:** undocumented report-type codes; no ideal cycle time or planned time; availability needs a configured shift calendar, and gaps cannot be told apart from unreported production.
- **Fit:** A from setup / production / breakdown intervals against a configured calendar; P from completed qty per production interval against a configured ideal cycle time; Q from rejected / MRB / rework. Old (2012); re-timing to the present needed for any replay.

### 2. Synthetic generators: `oee-analytics` and `mes-data-pipeline`

- **Sources:** https://github.com/Gabriel33oliveira/oee-analytics (MIT, last push 2026-10-26); https://github.com/tdathuynh/mes-data-pipeline (MIT, last push 2026-11-23). Both personal projects with 0 stars.
- **Real / test-bed / simulated:** simulated (seeded random models).
- **Delivery:** generated files (CSV / JSONL). **History length:** any (e.g. 7 or 30 days).
- `oee-analytics`: 4 machines, 3 shifts; machine state changes with reason codes (mechanical failure, material shortage, changeover, electrical fault), good and scrap counts, `machines.csv` with `ideal_cycle_time_s`.
- `mes-data-pipeline`: 6 machines (CNC, injection moulding, packaging), 3 shifts; `machine_events.jsonl` (state changes + reason codes), `production_counts.jsonl` (good / scrap every 5 min), sensor temperature; optional injected data-quality defects.
- **Timestamp resolution:** seconds. **Known quality issues:** generic randomness, no real loss patterns.
- **Fit:** usable as a reference schema; a self-written SimPy model (#4) gives the same with control over master data.

### 3. Heavy clay brick line OEE and downtime: **inspected**

- **Source:** Ntoas, P. & Kyprianou, A. (University of Cyprus), Zenodo v2 https://zenodo.org/records/24553268 (2026-11-26; v1 https://zenodo.org/records/17855209). CC BY 4.0.
- **Real / test-bed / simulated:** real; collected with the Evocon OEE tool on a heavy clay brick line.
- **Delivery:** file (CSV). **History length:** baseline 22 Sep – 18 Dec 2025 (62 working days) and post-intervention 30 Jan – 3 Apr 2026 (43 working days).
- **Continuous timeline vs snippets:** two campaigns; one shift per working day.
- **Granularity:** per-day totals (OEE file) + stop events (downtime file).
- **Event types:** downtime (unplanned / planned-included / planned-not-included in OEE), counts (good / total per day), ideal quantity.
- **Reason codes:** Y (stop group, stop reason, stop location, operator text in Greek). Scrap reasons: N.
- **Timestamp resolution:** minute (stops); day (counts).
- **Machines:** OEE is measured at one station (extrusion–cutting, the line constraint); `StopLocation` names where a cause originated (hacking station, extruder press, dryer, cutter, …), not separate machines.
- **Known quality issues:** documented in the README: planned time inflated on 13 days in Oct 2025 and cleaning left out of planned time; v2 adds corrected columns (`OEE_uniform`).
- **Fit:** fails ≥ 3 machines. Excellent template for stop taxonomy and planned / unplanned semantics.

### 4. Semi-automatic stretch blow moulding: **inspected**

- **Source:** Lukito, D., Zenodo https://zenodo.org/records/17116973 (2025-09-14). CC BY 4.0. One xlsx.
- **Real / test-bed / simulated:** described as real PET bottle production (*unverified* beyond the record text).
- **History length:** 2025-01-02 → 2025-07-31 (485 shift rows).
- **Granularity:** per shift (production sheet) + downtime records (2,146 rows).
- **Production sheet:** date, shift leader, technicians, cycle time (s), hourly target, target pcs, actual output, good count, reject, planned production time, run time, mould changes, break time.
- **Downtime sheet:** date, shift, group, machine (`SBM001` only), production order (135 distinct), product (37), repair duration (min), defect analysis, cause, Six Big Losses category.
- **Reason codes:** Y (cause + Six Big Loss). **Timestamp resolution:** shift / day (no clock times for stops).
- **Fit:** fails ≥ 3 machines. Good template for order / product / loss-category master data.

### 5. Data Model for Injection Molding and Blow Molding (Mendeley): correction to #2

- **Source:** Lino Moreno, S. E. (Universidad Peruana de Ciencias Aplicadas), https://doi.org/10.17632/gtnb4j7bfx.1, published 2025-08-05. One file `modelo.xlsx` (4.8 MB).
- **Correction:** #2 listed the contents as *unverified* and the licence as CC BY 4.0. The Mendeley API confirms **CC BY 4.0**, and the method text says data came from PLCs, digital scales, velocity sensors and an integrated MES, plus manual spreadsheets; one row per production order (date, machine ID, shift, product), with target qty, rejected and good units, cycle / cooling times, mould cavities, total production time and a production-vs-downtime ratio.
- **Still unverified:** the file download is blocked (Cloudflare page instead of the xlsx), so machine count, period and whether any state timeline exists are unknown. As described, it has no time-resolved state, so it would fail Full OEE criterion 7.

### 6. Beverage bottling line: **inspected**

- **Source:** David, Monson, Soares Junior, Zenodo https://zenodo.org/records/18146866 (2026-01-04). CC BY 4.0. `production_raw.xlsx`.
- Real, IIoT monitoring, one line, July 2022 – Feb 2023 (59 production days). Sheets: hourly gallons, daily summary (units, litres, start / end, efficiency), hourly operation / downtime hours, downtime event log (1,388 events, start / end, ms). No scrap, no reasons, no orders. Fails machines and Q.

### 7. THWS series production data set, 5-axis CNC milling

- **Source:** Schmitt & Engelmann, *Data* 9(5):66 (2024), https://doi.org/10.3390/data9050066; Zenodo https://doi.org/10.5281/zenodo.10853254. CC BY 4.0.
- Real; one Hermle C600 U (Heidenhain iTNC 530) at a contract manufacturer; 13 series orders, 26 Nov 2021 – 8 Apr 2022, about 96 h in total (paper's Table 3, summed by the fetcher).
- **Raw signal:** 20 features from NC variables, logged on change or every 2 s. **Labels:** production phases (2-, 6- or 23-phase schemes), including changeover and idle. No part counts or scrap.
- Fails both profiles (one machine; no quantity labels). Noted because it was not in #2 and has a real per-phase raw signal.

### 8. Other candidates (not passing, brief)

| Source | Facts | Why it fails |
|---|---|---|
| Hourly OEE Time Series (Anapa, Güzel, Yozgatligil), https://zenodo.org/records/19001598, CC BY 4.0 | Real; three ~1-month series (GH2, H2 = 4 hydraulic presses, GM2), hourly OEE on a 1–60 scale | Only an OEE value; no A / P / Q inputs, counts or states |
| TV-ALP, https://github.com/Zzou-Sdust/TV-ALP-dataset; *Applied Intelligence*, https://doi.org/10.1007/s10489-024-05347-8 | TV assembly line, per-unit per-station start / end (10 ms), workers, stations; Chinese text | No licence (GitHub API `null`); manual stations; built from "field survey experience" (per the paper's abstract, *unverified*); no scrap or downtime |
| DASCEN-LF, https://zenodo.org/records/24652999, CC BY 4.0 | TUM iwb Smart Production Lab, Jan 2025: 6 disassembly scenarios, 60 orders (RC cars), 3–5 workstations | Disassembly experiments, short snippets; contents not inspected |
| Festo CP Factory telemetry (GJU), https://github.com/RamezM2004/festo-smart-factory-cyber-physical-telemetry | 4 stations, 1 Hz power / air, 546 PLC tags (~3.9 s), Festo MES4 as ground truth; e.g. 883 s run with 8 parts | No licence; minutes-long runs; "under active research". The only find with raw signal + MES on several stations, but unusable |
| FlowVault synthetic OCEL 2.0, https://zenodo.org/records/22140119, CC BY 4.0 | 43,458 events, machine lifecycles with operational states | Synthetic; counts / scrap not checked (*unverified*) |
| sOCEL 2.0 hinge production, https://zenodo.org/records/24331838, CC BY-SA 4.0 | Simulated (CPN Tools), 3 workstations, one worker, 7:30–15:00 | Synthetic; share-alike; quantities / scrap *unverified* |
| Chess pieces production (TUM), https://zenodo.org/records/7958478 (OCEL variant 8139445), CC BY 4.0 | EMCO lathe + robot + micrometer, 9 parts | One machine, nine parts |
| Synthetic event log (Hompes), https://doi.org/10.4121/670bf51b-cb96-4c80-9c20-caff31b2f568, CC0 | 31,255 events, one simulated month, CPN model | Generic process-performance log; not MES-shaped (*unverified* domain) |
| NIST SMS Test Bed (MTConnect) | see #2 | Still unreachable (not re-checked beyond #2) |

## Notes

- **Search coverage:** Zenodo API keyword searches (OEE, downtime, MES, scrap, production orders), 4TU records, Mendeley API, GitHub repos, web search for learning-factory / PLC / process-mining / synthetic MES datasets. The 4TU full-text search API ignored the query and was not usable. Kaggle was not searched directly; Kaggle OEE sets are synthetic with unclear terms (#2).
- **Pattern:** real OEE-grade data (stops with reasons + good / scrap counts) exists, but only for **single lines or machines** (heavy clay, blow moulding, bottling). Multi-machine real data has either counts + states without scrap (SME Company A, #2) or sparse MES reports (Levy).
- **Levy as a real backbone:** small and old, but the only real multi-machine source with all three OEE factors. It complements SME Company A (dense states + counts, no scrap) rather than replacing it; the two cannot be joined (different plants and years).
- **Templates for configured / simulated data:** heavy clay (stop taxonomy, planned-included vs not-included, operator text), blow moulding (Six Big Losses mapping, order and product lists), Levy (routing: operation sequences per part across machines).
- **Cycle counter:** nothing new passes. THWS has a real NC signal with phase labels but only one machine and no counts; the Festo GJU repo has signal + MES on 4 stations but no licence and only minutes of data.

## Sources

- Levy: https://doi.org/10.4121/uuid:68726926-5ac5-4fab-b873-ee76ea412399; 4TU terms: https://doi.org/10.4121/resource:terms_of_use
- Heavy clay: https://zenodo.org/records/24553268, https://zenodo.org/records/17855209
- Blow moulding: https://zenodo.org/records/17116973
- Mendeley moulding: https://doi.org/10.17632/gtnb4j7bfx.1
- Bottling: https://zenodo.org/records/18146866
- THWS CNC: https://doi.org/10.5281/zenodo.10853254, https://doi.org/10.3390/data9050066
- Hourly OEE: https://zenodo.org/records/19001598
- TV-ALP: https://github.com/Zzou-Sdust/TV-ALP-dataset
- DASCEN-LF: https://zenodo.org/records/24652999
- Festo GJU: https://github.com/RamezM2004/festo-smart-factory-cyber-physical-telemetry
- OCEL: https://zenodo.org/records/22140119, https://zenodo.org/records/24331838, https://zenodo.org/records/7958478
- Hompes: https://doi.org/10.4121/670bf51b-cb96-4c80-9c20-caff31b2f568
- Generators: https://github.com/Gabriel33oliveira/oee-analytics, https://github.com/tdathuynh/mes-data-pipeline
