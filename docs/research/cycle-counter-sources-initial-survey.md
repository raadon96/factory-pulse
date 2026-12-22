# Data Sources for Counting Parts from Machine Signals

*Research summary, 22 December 2026*

**Recommendation:** use the Zenodo hydroforming dataset as the main source and replay it as a stream. Nothing else found combines real factory power data, reported quantities and an open license.

## Shortlist

| Role | Source | Why | Main limit | License |
|---|---|---|---|---|
| **Main** | [Zenodo hydroforming](https://zenodo.org/records/14215756) | Five real machines, about two months of power data at roughly 5 readings per second, plus quantities per job | No label for every cycle | CC BY 4.0 and Apache 2.0 both listed |
| **Cycle check** | [Electric drive test station](https://data.mendeley.com/datasets/ypzswhhzh9) | Real current and air pressure data at 100 Hz, with every processing step labelled | Only about 150 units over 7 days | CC BY 4.0 |
| **Backup** | [Future Factories](https://www.arxiv.org/pdf/2502.05020) | Exact cycle counter | Test bed, 93 full cycles, no power signal | CC BY-SA |
| **Live extra** | [MTConnect demo](https://demo.mtconnect.org/current) | Okuma feed with axis load and part count | No power data, repeats about every 25 minutes, may be a recording | Not checked |
| **Scale test** | [SPARK](https://doi.org/10.35097/bjdg3m3rg5jv3skk) | 22 machines, one to seven years of data | No part counts found | CC BY |

## Main findings

- **Live streams:** no public OPC UA or MQTT stream of real machine power data with known quantities was found. The public OPC UA servers found are simulated.
- **Licenses:** the four datasets allow public GitHub use with attribution. Future Factories also requires adapted data to be shared under the same license.
- **Feasibility:** a [2025 study](https://link.springer.com/article/10.1007/s00170-025-15406-0) counted CNC parts from current alone with 96.2% accuracy. Its data is available only on request.
- **Main risk:** one cycle doesn't always equal one part, so the pipeline needs a parts-per-cycle setting for each product.

## Still to verify

The Zenodo documentation has been read, but the data files have not been opened. Before committing:

1. Load one machine, keep sensor 1 (power), and plot the expert-marked cycles.
2. Compare the visible cycles with the reported quantity for about 10 jobs.
3. Go ahead if the ratio is stable for each product, even if it isn't 1:1. Otherwise, switch to the test station or Future Factories.
