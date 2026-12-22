# Live public machine streams (OPC UA / MQTT): what is usable?

Research for issue #3 (map #1). Checked on 2026-12-22.

## Answer

No free, live public stream is good enough to be FactoryPulse's **primary** source.

- The **umati public Sample-Server** (`opc.tcp://opcua.umati.app:4840`) is the best OPC UA option, and it works only as a **secondary "live" demo feed**. It is reachable and anonymous, and it exposes 6 simulated machine tools under the OPC 40501 Machine Tools model. The values are scripted or random, though, with no real process behind them.
- The **MTConnect public agents** (`demo.mtconnect.org`, Mazak's agents) are the only public feeds with recorded or real CNC data. They are not OPC UA or MQTT, they cover too few machines (or the machines were offline when probed), and they publish no terms.
- **Generic OPC UA demo servers** and **public MQTT brokers** carry no machine or production data. They are **unusable** as a data source.

For history and batch, every option means recording data ourselves. Nobody offers a backfill or history service (umati and Milo document none; MTConnect agents keep only a rolling buffer of about 131k observations).

## Sources compared

| Source | Protocol | Machines | Data | Part counter | Reliability / terms | Verdict |
|---|---|---|---|---|---|---|
| umati Sample-Server, public instance | OPC UA (anonymous, SecurityPolicy None) | 6 machine tools + 2 woodworking + 5 GMS + 2 AM (15 in total) | Synthetic, scripted / pseudo-random | `RunsCompleted` (job runs), static `PartsCompletedPerRun` | No SLA or terms published; runs the `develop` build | Secondary (live demo) |
| umati.app dashboard | Web app backed by a private MQTT broker | Partner machines (varies) | Real machines at partners and fairs | Depends on the machine | Broker for partners; no public data API | Unusable |
| Milo demo server, Unified Automation and Sterfive demo servers | OPC UA | none | Generic test variables | none | No terms or SLA | Unusable |
| HiveMQ / Mosquitto public brokers | MQTT | none (from any stable publisher) | Whatever strangers publish | none | "temporary testing", "not for production data" | Unusable |
| demo.mtconnect.org | MTConnect (HTTP/XML) | 2 (OKUMA, Mazak) | Looks like a replay of trade-show recordings (programs `IMTS-2022-…`), unverified | `PartCount` (OKUMA ticks 0→1→0 per program) | No terms or SLA; rolling buffer only | Out of the ticket's protocol scope; at most a secondary curiosity |
| mtconnect.mazakcorp.com:5609–5612 | MTConnect (HTTP/XML) | ≥4 agents | Real Mazak CNCs (per third-party docs) | `PartCount` | Every data item `UNAVAILABLE` since 2026-12-10 when probed | Unusable (not dependable) |

## Details

### umati public Sample-Server

- **Endpoint and access.** The README says: "The container image build by this repository is run public at `opc.tcp://opcua.umati.app:4840` (Security: none and higher / Authentication: anonymous) in the `develop` version." ([README, Codeberg](https://codeberg.org/umati/Sample-Server); GitHub is a mirror: [github.com/umati/Sample-Server](https://github.com/umati/Sample-Server)). I verified it with a TCP connect and an anonymous OPC UA browse on 2026-12-22.
- **Machines (verified by browsing `Objects/Machines`).** FullMachineTool, FullMachineToolDynamic, BasicMachineTool, MRMachineTool, ShowcaseMachineTool, CNShowcaseMachineTool, BasicWoodworking, FullWoodworking, Hexagon PMM Gold, Hexagon GLOBAL S, SmartScope CNC 500, Wenzel LH 87, FullGMS, BasicAMMachine, ShowcaseAMMachine. The same list is in `SampleServer.cpp`, lines 244–260, at commit `6b1b157` (2026-12-14).
- **How realistic it is.** The README says: "As no real machine simulation is done in the background, the values need not correlate with each other." The source code shows:
  - One `simulate()` loop for all machines, ticking every second (`SampleServer.cpp`, `sleep_for(std::chrono::seconds(1))`).
  - `FullMachineTool::Simulate()` steps the job state machine through Initializing → Running → Interrupted → Ended → Aborted on a fixed `m_simStep % 10` schedule, and toggles stack lights at random (`rnd() % 2`). `RunsCompleted` stays at 0, and `PartsCompletedPerRun = 3` is a constant.
  - `MRMachineTool` is the only machine that behaves like production. It runs job `VDJob` with `RunsPlanned = 7`. `RunsCompleted` goes up by 1 every ~20 s scripted step and resets to 0 after 7. Along the way it sets `IsWarmUp = true`, `OperationMode = SETUP` and `FeedOverride = 0` (`MRMachineTool.cpp`, lines ~180–240). A live read on 2026-12-22 showed `RunsCompleted=6`, then the job `Ended`, then a reset to 0 with `IsWarmUp=True` and `OperationMode=2`, which matches the code.
  - Feed overrides and channel values are random (`InstantiatedMachineTool.cpp`, `rnd()`).
- **What it publishes (OPC 40501 Machine Tools).** Stack light, operation mode, warm-up flag, feed override, spindle and channel monitoring, the active program and its state machine, the production plan (jobs with `RunsPlanned` / `RunsCompleted`, part sets with `PartQuality`), and alerts and prognoses as events.
- **Fit for FactoryPulse.** The machines are not comparable: each one shows a different spec extension level, not a fleet doing the same work. There is no shift pattern, no realistic cycle times, and no variability. Only one machine has a meaningful counter, and that counter is a deterministic ~20 s loop. It is good for showing "we speak OPC UA Machine Tools live", and bad as the factory's data.
- **Reliability and terms.** No uptime figures, SLA, rate limits or terms of use are published (I checked the README and umati.org). The instance runs the `develop` build, so the address space may change without notice. One closed outage report exists: [Codeberg issue #1266](https://codeberg.org/umati/Sample-Server/issues/1266), "Could not conntect with to umati sample server", 2024-04-05. The code is MPL-2.0. The same server runs locally from `ghcr.io/umati/sample-server:main`, which removes the uptime risk and costs nothing, but then the feed is no longer "public live".
- **History.** The server keeps none (writes are ignored, and no HistoryRead is documented). We would subscribe and store the data ourselves.

### umati.app dashboard

- The page describes itself as "umati OPC UA dashboard - showcase of connected machines" (HTML meta on umati.app). Machines get onto it through a gateway that "publishes them using MQTT in a JSON encoding format" to the umati.app broker ([Dashboard-OPCUA-Client](https://github.com/umati/Dashboard-OPCUA-Client); archived and replaced by `umati/umatiGateway`).
- The frontend config sets `MQTT_USERNAME: "umatiApp"` (`https://umati.app/api/Env.js`). The broker serves the umati web app; no third-party data API or terms allowing reuse are published. **Not verified** whether reading it is technically possible, and I did not try: reusing an undocumented backend without permission is out of bounds for this project.

### Generic OPC UA demo servers

- Eclipse Milo demo: "An internet-facing instance of this demo server is accessible at `opc.tcp://milo.digitalpetri.com:62541/milo`". It exposes static and dynamic test variables (`Demo.Static.*`, `Demo.Dynamic.*`) and no machine model ([digitalpetri/opc-ua-demo-server](https://github.com/digitalpetri/opc-ua-demo-server)). TCP port reachable on 2026-12-22.
- `opcuaserver.com:48010` and `opcuademo.sterfive.com:26543` were TCP-reachable. I did not verify their address spaces from primary docs. They are known as generic SDK demo servers, not machine simulations (**unverified**).
- None of these has part counters or machine states. Unusable.

### Public MQTT brokers

- HiveMQ public broker: "Choose this option for quick, temporary MQTT testing" and it "is public and shared, so it is not intended for private or production data" ([HiveMQ](https://www.hivemq.com/mqtt/public-mqtt-broker/)). I found no stable industrial publisher documented on HiveMQ or test.mosquitto.org. Unusable.

### MTConnect public agents (adjacent protocol, for completeness)

- `demo.mtconnect.org` (cppagent 2.8.0.7, probed 2026-12-22). It has two devices, `OKUMA` and `Mazak`, with `Execution`, `ControllerMode`, `Program` and `PartCount`. The OKUMA `PartCount` went 0→1→0 at a `PROGRAM_COMPLETED` (2026-12-22T00:22:27Z). Program names (`IMTS-2022-2-HOB.MIN`) suggest a replayed trade-show recording, but no primary doc confirms this (**unverified**). The buffer holds 131,072 observations, so history beyond the buffer means recording it ourselves. No terms published.
- `mtconnect.mazakcorp.com` ports 5609–5612 answered. Every machine's `Availability`, `Execution` and `PartCount` was `UNAVAILABLE` with a timestamp of 2026-12-10, so the machines are not dependable as a live source.
- MTConnect is HTTP polling or streaming, not OPC UA or MQTT. Too few machines for the ≥3 comparable-machine requirement (demo agent), or not dependable (Mazak).

## Cost note (for the replay question in the map)

- Consuming a public live feed costs only a small always-on collector process.
- Running the umati Sample-Server container locally or alongside the pipeline costs nothing extra beyond the same host.
- A replay or simulator source for the project does not need its own server: it can run as a container next to the pipeline. The cost difference between "live public feed" and "replay/simulator we run" is roughly zero, not a separate provisioned server. Hosting choices themselves are out of scope here and belong to the Architecture gate.

## Open / unverified

- Long-run uptime history of `opcua.umati.app`: none is published. Only one outage issue was found (2024).
- Whether `demo.mtconnect.org` replays a recording, and how long its loop is.
- Address spaces of the Unified Automation and Sterfive demo servers (not checked in primary docs).
