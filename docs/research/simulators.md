# Published simulators for discrete machine and MES/ERP data

Research for issue #4 (map #1). Checked on 2026-12-22 against project repos,
READMEs, licence files, PyPI metadata and official docs. "Last activity" is the
GitHub `pushed_at` or latest release from the GitHub API unless stated.
Anything not checked against a source is marked **(unverified)**.

## Answer in brief

- **No published tool covers the whole need.** Nothing found emits a
  machine signal with repeating cycles *and* links it to orders, products,
  worksteps and ideal cycle times with ground-truth part counts.
- **The closest off-the-shelf stream is the PackML MQTT Simulator**
  (libremfg, MIT, v2.1.1, Dec 2025). It gives a PackML state machine, speed,
  and produced/defective counters over MQTT. United Manufacturing Hub ships it
  as its own packaging simulator. It has no master data, no shifts, no product
  or order link, and no raw cycle waveform. Its randomness is "dice rolls".
- **Microsoft OPC PLC** (MIT, v2.16.1, Dec 2026, very active) is a good OPC UA
  *transport* but its data is generic (sine, spikes, random nodes, boilers). It
  does not model manufacturing cycles.
- **SimPy** (MIT, 4.1.2, May 2026) is the best fit for the *core* of a
  self-written simulator. It is a discrete-event engine. Its official "Machine
  Shop" example already models 10 machines with normal-distributed processing
  times, random breakdowns and repair, and counts parts per machine.
- **For master data templates**, Odoo's MRP demo data (LGPL-3) and frePPLe's
  manufacturing demo fixtures (MIT) show realistic work centres, routings or
  operations, BoMs and orders. Use them as a structural reference, not a feed.
- **Generic time-series generators** (TimeSynth, mockseries, Nike's
  timeseries-generator, tsgm) do not model discrete cycles, and most are barely
  maintained. A cycle template plus noise in NumPy is simpler.

**Recommendation.** If (a) recorded data and (b) live streams fall through,
write option (c) as a thin layer on SimPy, configured from master data. Reuse
PackML state names and counter semantics (and optionally the PackML simulator
itself as an early stand-in stream). Publish over MQTT, or over OPC UA through
a Python OPC UA server. The effort sits in the master-data model and the
variability rules, not in the event engine.

## Candidates

### 1. PackML MQTT Simulator (libremfg, formerly Spruik)

- Repo: https://github.com/libremfg/PackML-MQTT-Simulator (`Spruik/...` redirects here)
- Licence: MIT (GitHub API). Last release v2.1.1, 2025-12-08. 96 stars. Node.js.
- **Emits:** MQTT topics `<SITE>/<AREA>/<LINE>/Status/*` and `/Admin/*`, in a
  basic topic structure or Sparkplug B. Status covers the PackML state
  (`StateCurrent`, `StateCurrentStr`), unit mode (Production / Manual /
  Maintenance) and machine speed (setpoint, current, design speed). Admin
  covers the counters `ProdConsumedCount`, `ProdProcessedCount` and
  `ProdDefectiveCount`, each with `Count` (since reset) and `AccCount` (total).
  It also echoes product and parameter commands. Source: README.
- **Behaviour:** speed ramps up and down with "flicker", and the machine
  suspends and unsuspends itself in Execute. "The simulation uses probability
  dice rolls to determine actions" (README). It starts in Stopped and needs
  `Command/Reset` then `Command/Start` over MQTT before it produces.
- **Configurability:** environment variables for site, area, line, broker and
  client type. One container per line; the README runs it with `-m 30m`, so
  10–12 machines are cheap. You can command speed and send products and
  parameters, but the README documents no failure rate, scrap rate, shift or
  cycle-time configuration.
- **Ground truth:** only the counters it publishes. There is no separate MES
  record and no link to orders or products.
- **Adoption effort:** low. `docker run` plus an MQTT broker.
- **Fit:** good for state and counter monitoring (Availability, a rough
  Performance from speed, Quality from defective/processed). It has no raw
  cyclic signal, so it can't feed a cycle counter. Shift and order semantics
  would have to be added outside it.

### 2. United Manufacturing Hub (UMH) simulators

- Repo: https://github.com/united-manufacturing-hub/united-manufacturing-hub
  (Apache-2.0, v0.45.14 released 2026-12-21, very active). Related:
  https://github.com/united-manufacturing-hub/benthos-umh (Apache-2.0, v0.23.0, 2026-12-21).
- The Helm chart under `deployment/united-manufacturing-hub/templates/` has
  four simulators. Image references come from the template files:
  - `packmlmqttsimulator`: the Spruik/libremfg PackML simulator above (`spruiktec/packml-simulator`).
  - `opcuasimulatorv2`: Microsoft OPC PLC (`iotedge/opc-plc:2.12.29`), whose
    nodes file has IoT sensor values (NH3/N2/H2 concentrations, pressure…).
  - `opcuasimulator`: an older UMH image (`opcuasimulator:0.1.0`).
  - `modbussimulator`.
- **Fit:** UMH has no simulator of its own beyond these. It is a packaging of
  #1 and #3 inside a Kubernetes platform, which is far heavier than the
  project needs. Its value is as a reference: a real Industry 4.0 platform uses
  PackML as its packaging-machine simulator.

### 3. Microsoft OPC PLC server (`iot-edge-opc-plc`)

- Repo: https://github.com/Azure-Samples/iot-edge-opc-plc
- Licence: MIT. Latest release 2.16.1, 2026-12-17. 307 stars. .NET, Docker image.
- **Emits (OPC UA):** sine waves with spike and dip anomalies, configurable counts of "slow" and "fast" nodes (UInt,
  Double, Bool or array, with rate, bounds, step and randomisation). It also
  has two boiler models (one with DI companion-spec health alarms), simple
  `SystemCycleStarted` events every 3000 ms (the step data is hard-coded),
  and the OPC Foundation alarms-and-conditions sample. Source: README.
- **User nodes:** a `--nodesfile` JSON defines extra nodes. The README warns
  that these "are NOT part of the simulation". They stay static until a client
  writes them.
- **Fit:** a reliable OPC UA endpoint, but it has no notion of parts, products,
  shifts or changeovers. To get realistic values, our own simulator would have
  to write them into user nodes. At that point, a Python OPC UA server
  (`asyncua`, LGPL-3.0, v3.0.0 2026-12-21) is simpler.

### 4. SimPy (discrete-event simulation)

- Source: https://gitlab.com/team-simpy/simpy. Docs: https://simpy.readthedocs.io
- Licence: MIT (PyPI). Version 4.1.2 uploaded 2026-05-24. GitLab activity 2026-07-14.
- **What it is:** a process-based discrete-event engine. It does not generate
  any data by itself; you model the process in Python.
- **Machine Shop example** (official docs): 10 identical machines over 4
  weeks. Processing time is Normal(10, 2) minutes, time-to-failure is
  exponential with MTTF 300 min, and one repairman takes 30 min per repair and
  is preempted for breakdowns. Output is parts made per machine (about
  3,185–3,387 with seed 42). This is very close to the event layer FactoryPulse
  would need.
- **Configurability:** whatever you code. Cycle times, shifts (as a process
  that blocks machines), changeovers, warm-up, scrap probability and orders
  are all straightforward. It can run faster than real time for batch history,
  or with `simpy.rt.RealtimeEnvironment` for a live stream (the real-time mode
  is documented in the SimPy API; its use here is **unverified** for
  long-running streaming).
- **Ground truth:** complete, because the simulator knows every event it
  generates.
- **Adoption effort:** moderate. The engine is small and well documented; the
  modelling is our work.

### 5. salabim (discrete-event simulation)

- Repo: https://github.com/salabim/salabim. PyPI: MIT (classifier), 26.0.9 uploaded 2026-11-03.
- Like SimPy, with built-in animation and monitors (statistics collection). It
  has no licence file the GitHub API can detect; the licence comes from PyPI
  metadata.
- **Fit:** a viable alternative to SimPy. SimPy has more tutorials and
  examples, but salabim has built-in monitors. Neither changes the conclusion.

### 6. Simantha (discrete manufacturing simulation)

- Repo: https://github.com/m-hoff/simantha (MIT-0). There is a NIST fork,
  `usnistgov/simantha`. PyPI 0.1.1 from 2021-07-10. Last push 2022.
- Models Source, Machine (cycle time, degradation, failure, repair), Buffer,
  Sink and Maintainer for asynchronous lines with finite buffers (README).
- **Fit:** the domain is right, but it is unmaintained and aimed at
  maintenance-policy research rather than data emission. It has no orders,
  products, shifts or streaming. Use it as a reference only.

### 7. Cumulocity OEE simulators

- Repo: https://github.com/Cumulocity-IoT/oee-simulators. Last push 2024-12-05.
  **No licence file** (the API returns none; the repo root holds only README,
  simulators and test).
- `simulators/simulators.md` defines machine profiles that emit OEE events.
  For example: `Availability` up/down 5–10 times per hour at 90 % up;
  `Piece_Produced` about 25 per hour; `Piece_Ok` about 20 per hour; short
  shutdowns; ideal producers with Q80 or A80; downtime categories (planned
  maintenance, manual stop).
- **Fit:** it needs a Cumulocity tenant (commercial) and has no licence, so
  the code can't be reused. Its machine profiles are a good **design
  reference** for parameterising availability, performance and quality
  variability in our own simulator.

### 8. MTConnect demo (`mtconnect/cppagent`)

- Repo: https://github.com/mtconnect/cppagent (Apache-2.0, v2.8.0.7 2026-12-07, active).
- `demo/` runs the agent with adapters that **replay recorded SHDR logs**
  from a Mazak (`demo/agent/mazak.txt`, 5.9 MB, about 2.7 h on 2022-02-02) and
  an Okuma (`okuma.txt`, about 7 min on 2022-08-08). It also has Docker
  Compose and MQTT variants.
- A quick count of the Mazak log showed few `execution` state changes and a
  single `PartCountAct` value of 0. So it shows little part-level activity.
- **Fit:** real machine semantics (execution, program, part count, conditions)
  but too short and too few parts for OEE. Relevant to issue #2 (recorded
  data) and as an example of a replay architecture.

### 9. MES / ERP master-data references (not streams)

- **Odoo Community MRP demo data:** https://github.com/odoo/odoo, branch 19.0,
  `addons/mrp/data/mrp_demo.xml`. Licence LGPL-3 (repo LICENSE). The file
  has 3 `mrp.workcenter`, 9 `mrp.routing.workcenter` (operations, which carry
  a cycle time), 8 `mrp.bom` with 18 lines, 8 `mrp.production` (orders) and 6
  `mrp.workcenter.productivity` (loss records). These are counts of record
  tags in the file.
- **frePPLe:** https://github.com/frePPLe/frepple. `COPYING` says the
  software is MIT, with a commercial licence also on offer. Latest release
  9.19.0, 2026-10-09. `freppledb/input/fixtures/manufacturing_demo.json` has
  220 demands, 9 operations, 7 resources, 12 items, 13 operation-resource
  links, 21 calendar buckets and 7 operation plans.
- **Fit:** these show how real ERP/APS systems structure work centres,
  operations, routings, BoMs, orders and calendars. That helps the glossary
  (issue #5) and the shape of our configured master data. Neither generates
  execution data.

### 10. Generic time-series generators

| Library | Licence | Latest | Notes |
|---|---|---|---|
| TimeSynth (https://github.com/TimeSynth/TimeSynth) | MIT | PyPI 0.2.4, 2019; last push 2023 | Sinusoids, GP, CAR/AR, pseudo-periodic signals with noise. Unmaintained. |
| mockseries | BSD (PyPI) | 0.3.1, 2024-05 | Trend, seasonality and noise composition. |
| Nike timeseries-generator (https://github.com/Nike-Inc/timeseries-generator) | Apache-2.0 | v0.1.0, 2021 | Business-style factor series (trend, holidays). Not sub-second. |
| tsgm (https://github.com/AlexanderVNikitin/tsgm) | Apache-2.0 | v0.1.0, 2025-11; active | ML generative models (GAN/VAE). Needs training data; overkill. |
| DamascenoRafael/mqtt-simulator | MIT | last push 2025-12 | Publishes JSON sensor values to MQTT with random-walk parameters (`RETAIN_PROBABILITY`, `INCREASE_PROBABILITY`). No cycles. |

**Fit:** none of these models a discrete cycle (a repeated waveform per part
with idle gaps). A per-workstep waveform template, time-stretched by the actual
cycle time and with Gaussian noise added in NumPy, is a few dozen lines and
easier to explain in a capstone.

### Searched, nothing usable

GitHub searches for "oee simulator", "mes simulator", "manufacturing data
generator" and "factory simulator mqtt" found only #7 and small or abandoned
repos. Examples: `IntelliSenseIoT/MES-Simulator-for-test` has no licence, C#,
last push 2020. `aws-samples/amazon-bedrock-synthetic-manufacturing-data-generator`
is MIT-0, last push 2024, and LLM-based. Node-RED factory flows: no maintained
published flow was found. Node-RED itself is a generic tool; using it means
writing the simulation logic in flows, which is option (c) again.

## What a self-written simulator would still need

No candidate provides these, so they are the scope of option (c):

1. **Master data input:** shift calendar, products, routings and worksteps
   with ideal cycle times, machines, and orders (quantity, due date, assigned
   machine). The structure can borrow from Odoo `mrp.routing.workcenter` and
   frePPLe `operation`/`resource`.
2. **Execution model** (SimPy): machines pull orders. Each cycle's actual time
   is drawn around the ideal cycle time (Performance loss). The model also
   needs warm-up after a start, changeover between products, micro-stops and
   breakdowns with MTTF/MTTR (Availability loss), scrap with probability or
   drift (Quality loss), and shift boundaries and breaks (planned time).
3. **MES ground truth output:** order start and end, state intervals (PackML
   state names are a ready vocabulary), and per-cycle records (machine, order,
   workstep, start, end, good or scrap). The batch pipeline and the
   cycle-counter evaluation would both validate against this.
4. **Signal renderer**, only if the cycle-counter idea stays in scope: turn
   each simulated cycle into a sampled waveform (template × stretch + noise +
   baseline drift, with an idle signal between cycles) at a fixed sample rate.
5. **Publisher:** MQTT topics per machine (cheapest; a public or local broker),
   and optionally OPC UA through `asyncua`. Include a replay or catch-up mode,
   so the same code produces history for batch and a live stream.
6. **Reproducibility:** seeded randomness and versioned configuration, so the
   ground truth can be regenerated.

Off-the-shelf shortcut: for a state and counter-level OEE scope without cycle
counting, run N copies of the PackML simulator (one per machine) and keep
orders and shifts in configured tables. It works quickly, but variability
can't be tuned and nothing ties counts to orders.

## Sources

- https://github.com/libremfg/PackML-MQTT-Simulator (README, licence, releases)
- https://github.com/united-manufacturing-hub/united-manufacturing-hub (`deployment/united-manufacturing-hub/templates/*simulator*`)
- https://github.com/united-manufacturing-hub/benthos-umh
- https://github.com/Azure-Samples/iot-edge-opc-plc (README)
- https://gitlab.com/team-simpy/simpy, https://pypi.org/project/simpy/, https://simpy.readthedocs.io/en/latest/examples/machine_shop.html
- https://github.com/salabim/salabim, https://pypi.org/project/salabim/
- https://github.com/m-hoff/simantha, https://pypi.org/project/simantha/
- https://github.com/Cumulocity-IoT/oee-simulators (`simulators/simulators.md`)
- https://github.com/mtconnect/cppagent (`demo/`)
- https://github.com/odoo/odoo (`LICENSE`, `addons/mrp/data/mrp_demo.xml` on 19.0)
- https://github.com/frePPLe/frepple (`COPYING`, `freppledb/input/fixtures/manufacturing_demo.json`)
- https://github.com/FreeOpcUa/opcua-asyncio
- https://github.com/TimeSynth/TimeSynth, https://pypi.org/project/mockseries/, https://github.com/Nike-Inc/timeseries-generator, https://github.com/AlexanderVNikitin/tsgm, https://github.com/DamascenoRafael/mqtt-simulator
