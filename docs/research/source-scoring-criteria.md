# Criteria for evaluating datasets / data streams

Two profiles. A source qualifies for a profile if it passes all of that profile's **must-haves**.

- **Full OEE**: compute A × P × Q from the source (plus configured master data).
- **Cycle counter**: count cycles from a raw machine signal and validate the count.

OEE needs MES-like data; the cycle counter needs a raw signal plus MES-like labels. Ideal source: raw signal + time-aligned MES data on the same machines (serves both profiles).

## Scoring criteria

| # | Criterion | Values | Typical origin | Full OEE | Cycle counter |
|---|---|---|---|---|---|
| 1 | Discrete manufacturing | Y / N | – | Must | Must |
| 2 | Cost €0 | Y / N | – | Must | Must |
| 3 | Licence OK | Y / N | – | Must | Must |
| 4 | Machine count ≥ 3 | Y / N (+ count) | – | Must | Must |
| 5 | Raw signal shows cycles | Y / N | Raw signal | Nice | Must |
| 6 | Quantity labels per order / operation / workstep (P, Q; validation) | Timestamps / Count / Not available | MES / PLC | Must (Timestamps ideal or Count acceptable) | Must (Timestamps ideal or Count acceptable) |
| 7 | Time-resolved state (state tags / downtime events / per-part timestamps) (A) | Y / N | PLC / MES | Must | Nice (derivable from raw signal) |
| 8 | Scrap / quality labels (Q) | Y / N | MES / quality system | Must | Nice |
| 9 | Order / product / operation context (linking, ideal cycle time) | Y / N | MES / ERP / Config | Nice (configurable) | Nice |
| 10 | Shift calendar | Y / N | ERP / Config | Nice (configurable) | Nice |
| 11 | Comparable machines (same type) | Y / N | – | Nice | Nice |
| 12 | Quantity labels time-aligned with raw signal, same machines | Y / N | Raw signal + MES | n/a | Must |

Row 6: Count validates totals only; Timestamps validate each cycle.

## Additional info (record if available, not scored)

### Common (all sources)
- Real / test-bed / simulated
- Delivery: file / API / live stream
- Reliability (live: uptime, SLA)
- History length (daily trends need weeks)
- Continuous timeline vs snippets
- Known quality issues

### Raw signal
- Signal type (power / current / vibration / …)
- Interval between samples
- Channels per machine

### MES-like data
- Granularity: events / per-part / per-order totals
- Event types: state, downtime, count, scrap
- Downtime / scrap reason codes (Y/N)
- Timestamp resolution (s / min / day)

### If combining sources
- Shared machine IDs / timezone / clock alignment
