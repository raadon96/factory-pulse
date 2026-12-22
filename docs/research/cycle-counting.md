# Research: is unsupervised cycle counting from a machine signal feasible?

Ticket: [#6](https://github.com/raadon96/factory-pulse/issues/6) · Map: [#1](https://github.com/raadon96/factory-pulse/issues/1) · Researched 2026-12-22

## Question

Can a 4-week data engineering capstone count production cycles (and so parts) from a single machine signal (power, current, load) **without knowing the cycle time in advance**? Is a simple, robust-enough approach available off the shelf, and what are the main risks to the schedule?

## Answer (short)

**Yes, with a narrow scope. It is not an off-the-shelf, configuration-free feature.**

- **Simplest robust approach:** a **state-based threshold counter with hysteresis**: idle, running, and one count per active pulse (sketch below). This is what industry retrofit counters actually do. It needs **no cycle time**, only two amplitude levels per machine. Those can be estimated automatically (Otsu / multi-Otsu, already in PatternDetector) or set once per machine as configuration. It runs naturally on a stream (constant state per machine).
- **Recovering the cycle time unsupervised** (for performance / ideal-vs-actual) is cheap to do **afterwards**: the median spacing between counted cycle starts, or the first autocorrelation peak of a running segment. Both are a few lines of NumPy/SciPy.
- **Matrix-profile motif discovery (STUMPY)** is the right tool when a cycle has no clean "low between parts" (the signal never drops between cycles), but STUMPY's core API **still needs a window length `m`**. Making it unsupervised means adding a period estimate (autocorrelation) or a pan matrix profile (`stimp`) in front, plus a match-distance threshold that has to be tuned. That is signal-processing work with an open-ended tuning tail: **out of proportion for a data engineering capstone** and should not be on the critical path.
- **Main schedule risk:** not the algorithm, but **ground truth**. Without an independent part count (MES log or simulator), accuracy can't be shown. Use a simulator that emits both the signal and the true count (map option (c)), or a real dataset with a logged count.

Recommendation for the map: **treat the cycle detector as a small, swappable transform (threshold/state-machine counter + period-from-spacing), validate it against simulator ground truth, and keep STUMPY/PatternDetector as an optional stretch goal.**

## 1. How industry does retrofit part counting

| Source | Signal | How it counts | Needs cycle time? |
|---|---|---|---|
| NCD wireless production counter ([docs](https://ncd.io/blog/iot-wireless-production-counter-oee/)) | Digital pulse: photo eyes, break-beam, proximity switches, dry/wet contacts | "Each input counts pulses — a part passing a photo eye, a press cycle…"; configurable rising/falling edge; 10 ms debounce. Also tracks active seconds. "Counter and uptime data are the two raw inputs behind OEE." | No |
| MachineMetrics AC current transducer ([support article](https://support.machinemetrics.com/hc/en-us/articles/360041432894)) | CT on spindle drive | Threshold: active vs idle. **Unverified**: page returned HTTP 403 to fetch; summary is from the search-result snippet only | No |
| Banner Engineering, "value of a single current transformer" ([page](https://www.bannerengineering.com/es/es/lp/campaigns/value-of-a-single-current-transformer.html)) | CT | "Current monitoring can be used for equipment that runs continuously or in cycle counts"; method not described | — |
| ifm moneo, knuckle-joint press cycle counting ([use case](https://www.ifm.com/ca/en/shared/moneo-iiot-platform/usecases/counting-of-cycles-on-a-knuckle-joint-press-using-moneo-rtm)) | Unspecified IoT sensors | Method not described on the page | — |
| US patent 5,029,188 "Apparatus for monitoring operation cycles of an electrically actuated device" ([PDF](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5029188)) | Clamp-on CT on the supply conductor | Counts a cycle when current exceeds a set threshold. **Partly verified**: from the search-result summary, PDF not read | No |

**Takeaway:** commercial retrofit counting is overwhelmingly **edge/threshold counting** of a dedicated pulse (sensor or contact), or threshold on a current signal for **machine state**. None of the vendor pages found claims pattern/motif-based counting from current. Pattern-based counting from current shows up in **research**, not products (section 2).

## 2. Research on counting from current / power

- Saha et al., **"Part fingerprinting-based productivity monitoring of CNC machines with low-cost current sensors"**, *Int. J. Adv. Manuf. Technol.*, 2025, [doi:10.1007/s00170-025-15406-0](https://doi.org/10.1007/s00170-025-15406-0). Abstract (via Crossref): ~$40/machine; extracts part-level metrics "from its total current consumption alone"; a part "fingerprint"; over 3 months of production data, "96.2% overall accuracy" against **manually logged production data**. Whether fingerprints need a labelled example per part is **unverified** (full text paywalled). Shows: feasible, but a research-grade effort, and validation used a manual log.
- Wächter, Ioshchikhes, Kolb, Weigold, **"Data mining approach for production order identification in load profiles of machine tools: A change-point and clustering based analysis"**, *Procedia CIRP*, 2023, [doi:10.1016/j.procir.2023.09.104](https://doi.org/10.1016/j.procir.2023.09.104). Search snippet (abstract not read): cycle timestamps from power series via change points, clusters matched to **known order quantities**. So the schedule is used to label, which is what #1 forbids for the detector.
- Wächter, Uzunov, Weigold, **"Change point-based segmentation of machining cycles in electrical load curves of machine tools for data pre-processing"**, *Procedia CIRP*, 2026, [doi:10.1016/j.procir.2026.01.055](https://doi.org/10.1016/j.procir.2026.01.055). Title only verified.
- Ishizone, Higuchi, Nakamura, **"Online Anomaly Detection and Cycle-time Estimation System for Production Lines"**, *Trans. SICE* 59(7):342–352, 2023 ([J-STAGE](https://www.jstage.jst.go.jp/article/sicetr/59/7/59_342/_article/-char/en)). Convolution + attention to identify individual cycles in quasi-periodic energy series. Whether the period must be known is **unverified**.

**Takeaway:** unsupervised cycle segmentation from current is an **active research topic** (2023–2026 papers). That is a signal that it is not solved off the shelf for arbitrary machines.

## 3. Algorithmic options (unsupervised period / boundaries)

| Approach | Library (verified) | Needs period? | Handles no-drop-between-cycles? | Streaming? | Effort / risk |
|---|---|---|---|---|---|
| **Hysteresis threshold state machine** (idle ↔ running, count on rising edge) | Plain Python/NumPy; thresholds via `skimage.filters.threshold_multiotsu` (as in PatternDetector) | No | **No**: needs the signal to drop between parts | Yes, O(1) state | Low |
| **Autocorrelation / periodogram** to estimate period of a running segment | `scipy.signal.find_peaks(x, height, threshold, distance, prominence, width, …)`, `scipy.signal.periodogram` (SciPy 1.18.1 signatures checked locally) | No (outputs it) | Gives the period only, not boundaries | Batch per window | Low |
| **Matrix profile motif + match** | `stumpy.stump(T_A, m, …)`: `m` is required. `stumpy.motifs(T, P, min_neighbors=1, max_distance=None, cutoff=None, max_matches=10, max_motifs=1, …)`; `stumpy.match(Q, T, max_distance=None, max_matches=None, …)` (STUMPY 1.14.1, signatures checked locally) | **Yes** (`m`) | Yes (shape-based) | `stumpy.stumpi(T, m, egress=True)` updates the matrix profile incrementally | Medium-high: `m` and `max_distance` tuning |
| **Pan matrix profile** (all window lengths) | `stumpy.stimp(T, min_m=3, max_m=None, step=1, percentage=0.01, pre_scrump=True)`, SKIMP algorithm; Madrid et al., *Matrix Profile XX*, ICBK 2019, [doi:10.1109/ICBK.2019.00031](https://doi.org/10.1109/ICBK.2019.00031) (from `stumpy/stimp.py` docstring) | No (searches a range) | Yes | Batch only | High compute plus interpretation; still need to pick m from the pan profile |
| **Semantic segmentation** (regime changes, e.g. changeovers) | `stumpy.fluss(I, L, n_regimes, excl_factor=5)` (batch) and `stumpy.floss(mp, T, m, L, …)` (streaming); `L` is "roughly … one period length"; Gharghabi et al., *Matrix Profile VIII*, ICDM 2017, [doi:10.1109/ICDM.2017.21](https://doi.org/10.1109/ICDM.2017.21) | Needs `L` ≈ period; FLUSS needs `n_regimes` | n/a (finds regime boundaries, not cycles) | FLOSS yes | Medium |
| **Change-point detection** | [`ruptures`](https://centre-borelli.github.io/ruptures-docs/): Pelt, Binseg, BottomUp, Window, Dynp, KernelCPD; "a Python library for off-line change point detection"; e.g. `predict(pen=10)` | No (penalty instead) | Partly | **Offline only** | Medium; penalty tuning |

Sources: STUMPY API docs <https://stumpy.readthedocs.io/en/latest/api.html>; STUMPY source <https://github.com/TDAmeritrade/stumpy> (`stumpy/stimp.py`, `motifs.py`, `floss.py`, `stumpi.py`; latest release v1.14.1, 2026-02-08); SciPy signatures from an installed SciPy 1.18.1.

### Toy spike (illustrative, not evidence on real data)

A synthetic signal: 40 trapezoid cycles of 60 s, 10 min idle, then a changeover to 30 cycles of 90 s; 1 Hz, Gaussian noise σ=0.05; signal drops to 0.2 between cycles. Truth: 70.

- Hysteresis threshold (on > 0.6, off < 0.4): **70 / 70**.
- Autocorrelation period per active run + `stumpy.stump` motif + `stumpy.match` with PatternDetector's threshold rule (`max(mean(D) − 2·std(D), min(D))`): periods estimated correctly (59–60 and 88–90 s), but **66 / 70**. Errors came from run splitting and the match threshold.

So on signals that return to a low level between parts, the simple counter wins outright. The matrix-profile route only pays off when it doesn't, and then it needs tuning.

## 4. Changeovers, warm-ups, idle, drift

- **Idle / off:** handled by the state machine (low level for > N seconds is idle). PatternDetector already removes long low-amplitude stretches (`Preprocessor.filter_idle_segments`, multi-Otsu threshold), but its minimum idle length is derived from `cycle_time_seconds`.
- **Changeover (new product, new cycle time):** a threshold counter doesn't care. Motif matching does: a motif learned on product A won't match product B. It needs regime detection (FLOSS/FLUSS) or re-learning after each idle gap. This is the main reason motif approaches get complicated.
- **Warm-up:** first cycles are slower or different. The threshold counter still counts them (arguably correct: they are cycles). Motif matching may miss them.
- **Drift (tool wear, temperature):** amplitude drift moves fixed thresholds; mitigate with re-estimated thresholds per day or shift (multi-Otsu on a rolling window). STUMPY z-normalizes subsequences by default (`normalize=True`), which absorbs offset/scale drift for matching.
- **Multi-cavity tools / multi-part cycles:** one cycle ≠ one part anywhere. A configured "parts per cycle" factor is needed (master data), whatever the detector.

## 5. Streaming vs batch

- Threshold state machine: streaming-native (per-sample state, constant memory). Same code works in batch over history.
- Period from cycle-start spacing: trivially incremental (rolling median).
- STUMPY: `stumpi` and `floss` are incremental, but motif discovery (`stump`/`stimp`/`motifs`) is batch; PatternDetector's design (learn motif on a training slice, then match) is batch-learn / stream-match.
- `ruptures`: offline only.

## 6. Validation (ground truth)

- Industry and research validate against an **independent count**: a manual production log (Saha et al. 2025), or known order quantities (Wächter et al. 2023). A dedicated pulse counter is the industrial reference (NCD).
- Metrics to report: count error per shift/order (|detected − true| / true); for boundaries, precision/recall of detected cycle starts within a tolerance window (e.g. ±10 % of cycle time); cycle-time error (estimated vs ideal / true).
- **Implication for FactoryPulse:** if the signal comes from our own simulator (option (c)), the simulator **must emit the true cycle start times and counts** as MES-style ground truth. If real data is found without a count log, accuracy can only be shown by hand-labelling a sample. Budget a day for that.

## 7. PatternDetector today ([raadon96/PatternDetector](https://github.com/raadon96/PatternDetector), last commit 2025-09-06)

Read from source:

- `patterndetector/core.py`, `PatternDetector(window_size)`: **window size = expected cycle length is a required constructor argument**. `find_motif(T_train)` runs `stumpy.stump(T_train, m=window_size)`, takes the matrix profile minimum as the motif, and sets a distance threshold `max(mean(D) − 2·std(D), min(D))` from `stumpy.mass`. `find_matches` calls `stumpy.match` with that threshold and `max_matches = ceil(len/window)`. It sets `config.STUMPY_EXCL_ZONE_DENOM = 2`.
- `find_matches_stream`: hand-rolled MASS distance scan with skip-ahead. **Bug:** references `Params.MARGIN`, which isn't defined (`Params` has only `SAMPLE_RATE` and `FACTOR`), and compares `match_count <= max_matches` when `max_matches` may be `None`. It will raise if called with defaults.
- `preprocessing/preprocess.py`, `Preprocessor.preprocess`: low-pass denoise (cutoff derived from `cycle_time_seconds`; **raises if `denoise=True` and no cycle time**), optional idle-segment removal with multi-Otsu threshold.
- `generation/generate.py`, `ManufacturingTimeSeriesGenerator(cycle_time_seconds, sampling_rate_hz=10, …)`: synthetic cycles from shapes (trapezoid, triangular, pulse train, sinusoidal, saw-tooth, multi-step) plus machine states (manufacturing, setup, idle, error, off). It is a useful starting point for option (c) simulator.
- `main.py` is a stub; tests cover preprocessing and core only.

**Gap to "unsupervised":** replace `window_size` and `cycle_time_seconds` inputs with an estimated period (autocorrelation of a running segment) and fix `find_matches_stream`. Doable, but it is algorithm work, which the map lists as out of scope.

## 8. Schedule risks (4-week DE capstone)

1. **Ground truth missing** (high): no way to show accuracy without a logged count. Mitigation: simulator emits truth; or hand-label a sample.
2. **Algorithm tuning tail** (high if motif-based): `m`, `max_distance`, exclusion zone, changeover handling. Mitigation: threshold counter as baseline, motif matching only as stretch.
3. **Signal doesn't drop between cycles** (medium; depends on data): then the threshold counter fails and motif matching is needed. Check the chosen dataset/simulator early (day 1–2 spike).
4. **Parts-per-cycle ≠ 1** (low): handle as configured master data.
5. **Compute** (low): `stump` is O(n²); fine for hours/days per machine at 1 Hz, but run `stimp` on short slices only.

## Unverified / open

- MachineMetrics CT article content (403); US 5,029,188 claim text not read directly.
- Saha et al. 2025: whether fingerprints need labelled examples (paywalled).
- Ishizone et al. 2023: whether the period is supplied.
- Toy spike is synthetic and favours the threshold counter by construction (signal drops between cycles).
