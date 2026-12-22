# Data sources for the cycle-counter profile

Research for issue [#11](https://github.com/raadon96/factory-pulse/issues/11) (map [#1](https://github.com/raadon96/factory-pulse/issues/1)). Checked 2026-12-22. Scored against [source-scoring-criteria.md](source-scoring-criteria.md). It verifies the seed list in [cycle-counter-sources-initial-survey.md](cycle-counter-sources-initial-survey.md) and replaces the counter side of [#2](https://github.com/raadon96/factory-pulse/issues/2).

**Inspected** means the data files were downloaded and analysed. Everything else comes from the landing page or paper. Anything not confirmed from a primary source is marked *unverified*.

## Answer in brief

**One source passes the Cycle counter profile, and it passes Full OEE as well:** the Zenodo hydroforming dataset ("Cyber-Physical System power Consumption", Iuhasz & Fortiș, West University of Timișoara, [doi:10.5281/zenodo.14215756](https://doi.org/10.5281/zenodo.14215756), CC BY 4.0). I inspected all five machines:

- **Five real hydroforming machines** (same type). Power is sampled at about 3 Hz from 2023-06-01 to 2023-09-05, about 59–72 % of that time is covered, and the cycles are clearly visible.
- **An MES-style report** (`scamp_report_3m.csv`) with 2,793 job/shift segments. Each has a job, product, good quantity, scrap, interruption minutes and an operator cycle time.
- **A per-cycle digital signal** (sensor `sid 11`, not mentioned in the Zenodo description) that drops 1→0 once per cycle. It works as a per-part timestamp.
- **Verification:** after a **−3 h time-zone shift** (the report uses local time, the signal UTC), the cycle counts match reported quantities very closely. The digital edges match produced + scrap within a median of 0.2–1.4 % per segment on all 5 machines. A naive power-threshold count matches within about 1–2 % on 3 machines and needs per-machine tuning on the other 2.

No other free source found has a raw signal **and** time-aligned quantity labels on ≥ 3 machines. The nearest miss is a new **injection-moulding plant dataset** (Zenodo 20338544, CC BY 4.0). It has very rich MES data (order, product, mould, cavities, status, cumulative good/scrap count, downtime reason) joined row by row to power, but it covers **one machine** and its 5 s power sampling is too coarse to show the ~12 s cycles. It is a good template for MES master data.

## Scoring table

Columns follow the scoring criteria (#1–#12). Values: Y / N, Timestamps / Count / Not available. "–" means not applicable or not assessed.

| Source | 1 Discrete manufacturing | 2 Cost €0 | 3 Licence OK | 4 Machine count ≥ 3 | 5 Raw signal shows cycles | 6 Quantity labels per order / operation / workstep | 7 Time-resolved state | 8 Scrap / quality labels | 9 Order / product / operation context | 10 Shift calendar | 11 Comparable machines | 12 Quantity labels time-aligned with raw signal, same machines | Cycle counter | Full OEE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Zenodo hydroforming** (14215756), **inspected** | Y | Y | Y (CC BY 4.0) | Y (5) | Y | Count (per job/shift segment); per-cycle digital signal on top | Y (per-cycle digital signal + interruption minutes per segment) | Y (QuantityScrap per segment) | Y (JobID, ProductID, operator cycle time) | Y, derivable (segments break at 06/14/22 local = 3 × 8 h shifts) | Y (all hydroforming) | Y (after −3 h time-zone shift) | **Pass** | **Pass** |
| Injection-moulding plant, Hungary (Zenodo [20338544](https://doi.org/10.5281/zenodo.20338544)), **inspected** | Y | Y | Y (CC BY 4.0) | N (1 machine, FGP085, 2 power meters) | N (≈5 s sampling, ~12 s cycle: aliased) | Timestamps (cumulative good count per row, steps = cavities) | Y (production + device status per row) | Y (cumulative scrap) | Y (order, product, mould, cavities, mould cycle time, target qty) | N | N (1 machine) | Y | Fail (#4, #5) | Fail (#4) |
| Pneumatic pressure & current test station (Mendeley [ypzswhhzh9](https://doi.org/10.17632/ypzswhhzh9.3)) | Y | Y | Y (CC BY 4.0) | N (1) | Y (100 Hz, per prior research #2) | Timestamps (PLC state segments) | Y | N | N | N | N | Y | Fail (#4) | Fail |
| Future Factories V2 ([arXiv 2502.05020](https://arxiv.org/abs/2502.05020)) | Y (assembly test bed) | Y | Y? (CC BY-SA per seed, *unverified*) | N? (one assembly line, *unverified*) | N (no power signal, per seed, *unverified*) | Count (per seed, *unverified*) | Y? | N? | N? | N | – | – | Fail | Fail |
| MTConnect public demo ([demo.mtconnect.org](https://demo.mtconnect.org/current)) | Y (machine tools) | Y | N (no terms stated) | N (2 devices: OKUMA, Mazak) | ? (axis/spindle load, not checked) | Count (`PartCount` item, read 0 at check time) | Y (Execution, Availability) | N | Y (program name) | N | N | ? | Fail (#3, #4) | Fail |
| KIT SPARK ([doi:10.35097/bjdg3m3rg5jv3skk](https://doi.org/10.35097/bjdg3m3rg5jv3skk)) | Partly (TEC prototyping job shop + EPI electronics line) | Y | Y (CC BY 4.0, per paper) | Y (22 metered machines; 9 TEC machine tools) | N (TEC: "highly individualized fabrication tasks", per paper) | Not available | N | N | N | N | Partly | N | Fail (#5, #6, #12) | Fail |
| SME Manufacturing Dataset, Company A ([GitHub](https://github.com/HumanCenteredTechnology/SME-Manufacturing-Dataset)), inspected in #2 | Y | Y | ? (no licence; "research and educational purposes") | Y (9) | N (5-min aggregates, no raw signal) | Count (items per 5-min row) | Y | N | Partly (product ID in a 3-week subset) | N | ? | – (no raw signal) | Fail (#5) | Fail (#8) |
| Bosch CNC Machining ([GitHub](https://github.com/boschresearch/CNC_Machining)) | Y | Y | Y (CC BY 4.0) | Y (3) | Snippets only (per-operation recordings) | Not available | N | N (vibration anomaly labels, not scrap) | Partly (operation ID) | N | Y | N | Fail (#6, #12) | Fail |
| Sound dataset of discrete manufacturing ops ([doi:10.7910/DVN/OMBSTN](https://doi.org/10.7910/DVN/OMBSTN)) | Y | Y | Y (CC BY 4.0) | Y (17 machines, 9 companies) | Y (audio, annotated events) | Timestamps (6,598 annotated events) | N | N | N | N | Partly (8 stamping presses) | Y | Fail in practice: only 28.9 h in total, 48 kHz audio (passes the letter of the musts only if the per-machine split is ≥ 3 comparable machines, *unverified*) | Fail |
| Industrial asset-level energy, 15-min ([Zenodo 19180972](https://doi.org/10.5281/zenodo.19180972)) | ? (unnamed "manufacturing facility") | Y | Y (CC BY 4.0) | Y (43 assets) | N (15-min aggregates) | Not available | N | N | N | N | ? | N | Fail | Fail |
| Milling tool-life dataset ([Sci. Data 2025](https://www.nature.com/articles/s41597-025-04923-y)) | Y (lab) | Y | ? (*unverified*) | N (1 Haas VF-1) | Y (968 cycles, current + vibration) | Timestamps (per cycle) | N | N | N | N | N | Y | Fail (#4) | Fail |

Excluded without scoring: Saha et al. 2025 (CNC part counting from current, 96.2 %), whose data is available only on request. Two other hits were not manufacturing data: FactoryNet (robots/CNC anomaly corpus, [arXiv 2605.09081](https://arxiv.org/abs/2605.09081)) and the IIoT message datasets in [arXiv 2612.16578](https://arxiv.org/abs/2612.16578) (simulated plant communications).

## Additional info per source

### Zenodo hydroforming (passes)

- **Origin:** Zenodo record 14215756, published 2024-11-25. Creators Gabriel Iuhasz and Teodor-Florin Fortiș (West University of Timișoara). Paper: Iuhasz, Fortiș, Panica, "Exploring machine learning methods for the identification of production cycles and anomaly detection", *Internet of Things* 30:101508 (2025), [doi:10.1016/j.iot.2025.101508](https://doi.org/10.1016/j.iot.2025.101508). The article itself is CC BY-NC-ND (Crossref). Data licence is **CC BY 4.0** (Zenodo API). The record page also lists Apache 2.0, presumably for the notebook. Both allow public GitHub use with attribution.
- **Common**
  - Real / test-bed / simulated: **real** production (data from the "SCAMP" project per file names; plant not named).
  - Delivery: file. `data.zip`, 1.22 GB, unzips to 5 CSVs of 4.7–5.8 GB (27.8 GB in total), plus three small annotation CSVs and a notebook.
  - Reliability: n/a (static file).
  - History length: signal 2023-06-01 → 2023-09-05 (≈ 97 days; machine 170 ends 2023-08-05; the Zenodo text says 2023-08-05 for all). Report 2023-06-01 → 2023-09-05.
  - Continuity: one continuous timeline per machine with gaps. Total gaps > 60 s are 440 h for machine 170 (of 1,560 h) and 943–972 h for the other four (of ≈ 2,330 h), so about 59–72 % coverage. The longest gap is ≈ 17 days. Use only report segments with full signal coverage (I kept those with ≥ 98 %).
  - Known quality issues:
    - (a) Report timestamps are **local time (UTC+3, EEST)** while the signal is UTC. The −3 h shift was found empirically: correlation of per-segment counts with quantity peaks at −3 h on all 5 machines (0.895–0.998).
    - (b) The Zenodo text says `QuantityScrap` is included in `QuantityProduced`, but the data shows **cycles ≈ QuantityProduced + QuantityScrap**, so `QuantityProduced` behaves like the good count. Example: job 14037 has 52 produced, 137 scrap and 190 counted cycles.
    - (c) `CycleTime` is operator-entered, in **minutes** (0.18–0.5; pattern cycles last 21–25 s). The Zenodo text says seconds and calls it unreliable.
    - (d) InfluxDB export artefact columns. The first `_time` column is duplicated.
    - (e) Machine 172 counts sum to ≈ 0.89 of reported quantity, because a few segments have large mismatches.
- **Raw signal**
  - Signal type: electrical **power** (W) at `sid 1`. `sid 11` is a **binary signal that drops 1→0 once per cycle**; in the plots it is 1 during the press phase and 0 between parts. It is undocumented (*semantics unverified*, likely a machine digital output). `sid 12` is constant 1 (heartbeat?).
  - Interval between samples: power median **0.333 s (≈ 3 Hz)**. The Zenodo text says "average cadence … 5 measurements per second", which counts all sensors together. `sid 11` and `sid 12` are at ≈ 1 Hz.
  - Channels per machine: 3 (`sid 1`, `11`, `12`).
  - Cycle shape: a 17–25 s cycle with a pressing plateau at 1.3–1.7 kW and a drop to ≈ 1.0–1.2 kW between parts. Idle is ≈ 0.5–1.0 kW. Clear, regular cycles on all five machines (plots checked for 170 and 321).
- **MES-like data** (`scamp_report_3m.csv`, 2,793 rows, 5 machines)
  - Granularity: **per job × shift segment** (median 83 min, max 7.9 h). Columns: ReportID, JobID, DeviceID, StartTime, EndTime, ProductID, CycleTime, QuantityProduced, QuantityScrap, InteruptMinutes. 2,291 segments fall inside the signal window.
  - Event types: count, scrap and downtime minutes per segment. No state events.
  - Downtime / scrap reason codes: **N**.
  - Timestamp resolution: seconds (ms field, always `.000`).
  - Products: 3–18 per machine (8, 14, 18, 14, 3).
  - Ground-truth example cycles: `scamp_patterns.csv` (one expert-picked cycle per machine). Mapping: `scamp_devices.csv`.
- **Combining:** machine IDs are mapped by `scamp_devices.csv` (e.g. B827EB8D8E0C ↔ 170, "Hydroforming 8"). Clocks align after the −3 h shift; there is no measurable drift at hour scale.

### Injection-moulding plant, Hungary (Zenodo 20338544; MES template only)

- Lakatos (Eötvös Loránd University), published 2026-05-22, CC BY 4.0. Theme: energy losses from tempering units in an injection-moulding plant, via MES integration plus Shelly Pro 3EM meters.
- Files: `feb_production.csv` (255 MB, Feb 2026), `mar_production.csv` (142 MB, Mar 2026), `test_dataset.csv` (5 h, Jul 2025). Inspected Mar (452,962 rows) and Feb (816,925 rows): **only machine FGP085**. Feb has two meters (`…5048`, `…408c`); March has one.
- Raw signal: 3-phase active/apparent power, current, PF, voltage. Median interval ≈ 5–6 s, uneven.
- MES columns per row: ORDERNAME, CAVITY (16 or 4), MACHINENAME, PRODUCTIONSTATUS (production / no production / setup / QA), DEVSTATUS (auto / manual / off / setup / maintenance), PRODNAME, MOLD_NAME, MOLD_SPEED (≈ 12 s), ACTUALQUANTITY (cumulative, steps of cavity count), ACTUALSCRAP (cumulative), QUANTITY (target) and ERROR_REASON (Hungarian downtime reasons, e.g. "Nincs rendelés" = no order). It has 8 orders, 3 products and 3 moulds in March.
- Real, file, 2 months, continuous. Labels are in Hungarian.
- Useful as a **realistic schema for configured / simulated MES data** (status vocabulary, reason codes, cavities, cumulative counters).

### Others (short)

- **Pneumatic/current test station:** real; Jožef Stefan Institute; 1 end-of-line test station; 7 days; ≈ 150 units; 100 Hz current + pressure; pre-segmented by PLC state machine; CC BY 4.0 (Mendeley API). Good per-step ground truth but only one machine.
- **Future Factories V2:** University of South Carolina test-bed assembly line; one 8-hour run on 2024-08-13 (arXiv abstract). Other seed claims (93 cycles, no power, CC BY-SA) are *unverified*.
- **MTConnect demo:** live XML stream (MTConnect 2.8 agent). Devices OKUMA and Mazak. Data items include axis/spindle `Load`, `RotaryVelocity`, `Execution`, `PartCount` and `Program`. `PartCount` was 0 on both at 2026-12-22 13:06 UTC. No SLA or terms. Whether it replays a recording is *unverified*. Already covered by [#3](https://github.com/raadon96/factory-pulse/issues/3) as at most a secondary live demo.
- **SPARK:** real, file (`.csv.xz`), 5 s, TEC 2024 and EPI 2018–2024, up to 190 electrical quantities. The RADAR4KIT landing page timed out (2026-12-22), so the facts come from the *Scientific Data* paper as read in #2.
- **SME Company A:** see [#2 findings](https://github.com/raadon96/factory-pulse/blob/research/recorded-datasets/docs/research/recorded-datasets.md). 5-min aggregates with items, status, power and cycle time.
- **Zenodo 19180972:** 43 assets / 172 asset-phase streams, 15-min aggregates, 2025, Parquet + CSV, no production context.

## Hydroforming verification

Method: power (`sid 1`) and the digital channel (`sid 11`) were extracted for all 5 machines, and each report segment was shifted by −3 h. Two counts were compared with the report:

- **dig:** 1→0 edges of `sid 11`.
- **pwr:** a naive hysteresis counter on a 1 s rolling median of power. It counts a cycle when power rises above the 75th percentile, after falling below the 25th percentile, of power during production. No per-machine tuning.

The scripts and data stayed in `/tmp`, outside the repo.

**Visual check:** machine 170 shows a regular ~17 s cycle. Power rises to ≈ 1.6 kW during pressing and drops to ≈ 1.1 kW between parts, and `sid 11` drops to 0 once per cycle. On a working day, production blocks, breaks and idle stretches (≈ 0.7 kW) are obvious. Machine 321 shows ~25 s cycles with a mid-cycle dip.

**10 jobs (2 per machine, segments with ≥ 100 parts):**

| Machine (report ID / name) | JobID | Segment (local time) | Product | Produced | Scrap | Produced + scrap | Cycles (digital) | Cycles (power) |
|---|---|---|---|---|---|---|---|---|
| 170 / Hydroforming 8 | 13966 | 2023-06-01 03:52 – 05:49 | 297 | 297 | 5 | 302 | 302 | 277 |
| 170 / Hydroforming 8 | 14021 | 2023-06-07 06:00 – 10:05 | 297 | 629 | 21 | 650 | 652 | 617 |
| 168 / Hydroforming 9 | 13965 | 2023-06-01 03:52 – 05:48 | 332 | 261 | 2 | 263 | 263 | 245 |
| 168 / Hydroforming 9 | 14022 | 2023-06-06 17:51 – 19:52 | 332 | 256 | 4 | 260 | 259 | 255 |
| 169 / Hydroforming 5 | 14003 | 2023-06-01 04:00 – 05:47 | 332 | 117 | 0 | 117 | 117 | 117 |
| 169 / Hydroforming 5 | 14020 | 2023-06-06 22:00 – 00:01 | 332 | 313 | 1 | 314 | 315 | 316 |
| 172 / Hydroforming 4 | 14026 | 2023-06-06 14:00 – 17:58 | 333 | 509 | 7 | 516 | 515 | 513 |
| 172 / Hydroforming 4 | 14026 | 2023-06-07 06:00 – 09:58 | 333 | 519 | 4 | 523 | 523 | 521 |
| 321 / Hydroforming 12 | 13967 | 2023-06-01 03:53 – 05:10 | 382 | 153 | 0 | 153 | 153 | 215 |
| 321 / Hydroforming 12 | 14019 | 2023-06-06 17:53 – 19:56 | 382 | 298 | 3 | 301 | 303 | 484 |

**All segments** (≥ 20 parts, ≥ 98 % signal coverage), counted cycles vs produced + scrap:

| Machine | Segments | Digital: median abs. error | Digital: share within 5 % | Power: median abs. error | Power: share within 5 % |
|---|---|---|---|---|---|
| 170 | 457 | 0.3 % | 98 % | 0.7 % | 85 % |
| 168 (81E46E) | 522 | 0.4 % | 98 % | 5.7 % | 46 % |
| 169 (722606) | 433 | 0.3 % | 94 % | 0.7 % | 89 % |
| 172 (EE1A5E) | 329 | 0.2 % | 85 % | 1.6 % | 69 % |
| 321 (019C33) | 532 | 1.4 % | 82 % | 21 % | 14 % |

**Verdict: confirmed.** The signal visibly shows cycles. One cycle equals one part on every product seen, so no parts-per-cycle factor is needed here. Counts match reported quantities once scrap is added and the −3 h shift applied. The digital channel gives near-exact per-part timestamps for validation. A generic power threshold works out of the box on 3 machines. On 168 it undercounts, and on 321 it double-counts because of a mid-cycle dip; both need per-machine tuning (e.g. a minimum cycle duration). This is the expected small-scope algorithm work, not a blocker.

## Notes

- **SPARK conflict resolved:** both numbers are right. SPARK meters **22 machines** in total: the TEC workshop (9 machine tools: 5 mills/mill-turns, 3 lathes, 1 wire EDM, plus a chiller and a cooler) and the EPI electronics line. #2's "9" refers to the TEC machine tools. Neither part has cycles or quantity labels, so SPARK fails either way.
- **Seed corrections:** hydroforming is ≈ 3 Hz power (not 5 Hz; the 5/s counts all sensors). The signal runs to 2023-09-05 on 4 machines. The report has scrap, interruption minutes and job/product IDs, so it also fits **Full OEE**, which the seed did not note. The undocumented per-cycle digital channel is the key validation asset.
- **Full OEE from hydroforming:**
  - Availability: segment times, interruption minutes and signal states. No reason codes.
  - Performance: counts vs ideal cycle time. Configure the ideal cycle time, or derive it from the operator `CycleTime` (min) or observed cycle gaps.
  - Quality: QuantityScrap.
  - Shifts: derivable (06/14/22 local).
  - Orders: JobID / ProductID.
- **Volume:** 27.8 GB unzipped CSV. Dropping the InfluxDB artefact columns and keeping `sid 1` and `11` cuts it to ≈ 0.5–1 GB per machine as CSV (much less as Parquet).
- **Licence:** CC BY 4.0. Redistribution with attribution is allowed, but the files are too large for git; download them at build time.
