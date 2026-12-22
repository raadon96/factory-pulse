# Domain terminology: OEE, cycles, parts and worksteps

Research for issue #5 (map #1). Question: what is the standard vocabulary for
FactoryPulse's concepts according to ISO 22400-2, ISA-95 / IEC 62264 and
common MES/ERP practice?

Researched 2026-12-22.

## Evidence labels

Every claim carries one label:

- **[Q]** quoted verbatim from the source named.
- **[P]** paraphrased from the source named.
- **[I]** my inference or background knowledge. No primary source was read for it in this research.

ISO, IEC and ISA texts are paywalled. The ISO OBP returned HTTP 403 to automated
fetches, and the IEC and ANSI preview PDFs returned HTML. The ISO wording
below therefore comes from the **official publisher sample PDFs** hosted by iTeh
Standards. These are the free preview pages: foreword, scope, terms, symbols and
clause 5.1 of ISO 22400-2, and the whole worked example of ISO/TR 22400-10.
ISA-95 wording comes from OPC Foundation companion specifications that restate
ISA-95 (OPC 10030, OPC 10031-4).

## Sources

| # | Source | Kind |
|---|--------|------|
| S1 | ISO 22400-2:2014 sample (cl. 1–5.1): <https://cdn.standards.iteh.ai/samples/54497/10e33d2a34c144558b5e3024ee5e1cb0/ISO-22400-2-2014.pdf> | Standard, official preview |
| S2 | ISO/TR 22400-10:2018 sample (full worked KPI example): <https://cdn.standards.iteh.ai/samples/71283/acd7ce5fb34e4e5e8757bc0485e132e9/ISO-TR-22400-10-2018.pdf> | Standard (TR), official preview |
| S3 | OPC 40501-1 (Machine Tools) Annex C.2.4 *Calculation of the OEE*: <https://reference.opcfoundation.org/specs/OPC-40501-1/c-2-4> | Industry companion spec |
| S4 | OPC 40001-1 (Machinery) Annex C.2 *Example interpretation for ISO 22400*: <https://reference.opcfoundation.org/specs/OPC-40001-1/c-2> | Industry companion spec |
| S5 | OPC 10030 (ISA-95 common object model), 7.4.1 ISA95EquipmentElementLevelEnum: <https://reference.opcfoundation.org/specs/OPC-10030/7.4.1> | Restates ISA-95 / IEC 62264 |
| S6 | OPC 10031-4 (ISA-95 Job Control), cl. 4 ISA-95 Overview: <https://reference.opcfoundation.org/specs/OPC-10031-4/4> | Restates ISA-95 Part 4 |
| S7 | OPC 40083 (Plastics & Rubber general types), 18.4.7 ActiveCyclicJobValuesType: <https://reference.opcfoundation.org/specs/OPC-40083/18.4.7> | Industry companion spec (EUROMAP) |
| S8 | Vorne, *Calculating OEE*: <https://www.oee.com/calculating-oee/> | Vendor; the de-facto "industry practice" OEE vocabulary |
| S9 | SAP Help, routing operations and confirmations, e.g. <https://help.sap.com/doc/6297d7531a4d414de10000000a174cb4/1610%20002/en-US/c894d7531a4d414de10000000a174cb4.html> | ERP vendor documentation |

## 1. How ISO 22400 actually defines OEE

ISO/TR 22400-10 computes it this way, using the elements defined in ISO 22400-2 [Q, S2]:

```
Availability   = APT / PBT
Effectiveness  = (PRI × PQ) / APT        (summed per production order sequence)
Quality ratio  = GQ / PQ
OEE            = Availability × Effectiveness × Quality ratio
NEE            = AUPT / PBT × Effectiveness × Quality ratio
```

OPC 40501-1 gives the same thing: "The OEE (Overall Equipment Effectiveness) is the product of
Availability, Effectiveness and Quality Rate" with "Availability = APT / PBT,
Effectiveness = PRI x PQ / APT, Quality rate = GQ / PQ" [Q, S3]. S3 also notes that PBT and PRI
"usually [come] from an MES or ERP and not from the machine" [Q, S3].

So **A×P×Q is correct in shape**, but the standard's factors differ from the
popular (Vorne/Nakajima-style) shorthand in three ways:

1. **Names.** ISO uses *Availability*, *Effectiveness* (not "Performance") and
   *Quality ratio* (S3 says "Quality rate"). The KPI is listed as "Overall equipment
   effectiveness index (OEE)" [Q, S2 §4.2].
2. **Where minor stops go.** ISO's numerator for availability is **APT** (actual
   production time), which "includes only the value-adding functions" [Q, S1
   5.1.3.6]. APT excludes setup (AUST) and **delay time (ADET)**. ADET is defined as
   "malfunction-caused interruptions, minor stoppages, and other unplanned time
   intervals" [Q, S1 5.1.3.9]. In ISO, **minor stops therefore lower
   Availability**, while Vorne counts "Small Stops" under Performance [Q, S8].
   ISO's Effectiveness only captures speed loss while producing [I].
3. **Denominator.** ISO's base is **PBT** (planned busy time) = POT − planned
   downtime [Q, S1 5.1.2.4]. Vorne's base is *Planned Production Time* = "Shift
   Length − Breaks" [Q, S8]. The two are equivalent in intent if breaks and planned
   maintenance are modelled as planned downtime [I].

Both standards treat setup and changeover as a loss inside the denominator, not as
planned downtime. ISO puts AUST inside AUBT, which is part of PBT [P, S1/S2]. Vorne lists
"Planned Stops (e.g., Changeovers)" as Stop Time that reduces Run Time [Q, S8].
Changeovers therefore lower Availability in both.

ISO also defines **NEE** (net equipment effectiveness), which credits setup time:
AUPT/PBT instead of APT/PBT [Q, S2]. It is a useful secondary KPI if changeovers
dominate [I].

Worked numbers from S2 (work unit 1, one day): PBT 900 min, APT 390, AUST 120,
ADET 150; PQ 508, GQ 456, SQ 42, RQ 10. Result: A = 43.33 %, E = 100 %, Q = 89.76 %,
OEE = 38.89 %. Note that **PQ = GQ + SQ + RQ** (500 = 450 + 40 + 10 for POS 1/1).
Rework is therefore *not* good quantity [P, S2].

## 2. ISO 22400-2 time model (quoted definitions)

All from S1 clause 5.1 unless noted. "The term 'time' in the element specifications
refers to a duration of time" [Q, S1 5.1.1 Note 4].

| Element | Abbr. | Definition |
|---|---|---|
| Planned operation time | POT | "the planned time in which a work unit can be used. The operation time is a scheduled time." [Q] |
| Planned shut down time | PSDT | "time in which the work unit is planned to be out of operation" [Q, S2 3.1] (e.g. no shift) |
| Planned down time | PDOT | "time, included in the planned operation time, in which the work unit is planned for no operations within the operation time period" [Q, S2 3.2] |
| Planned busy time | PBT | "the planned operation time minus the planned downtime." Note: "The planned down time can be used for planned maintenance work." [Q] |
| Planned run time per item | PRI | "the planned time for producing one quantity unit." [Q] |
| Planned unit setup time | PUST | "the planned time for the setup of a work unit for an order." [Q] |
| Planned order execution time | POET | "the planned time for executing an order. It is often calculated from the planned run time per item multiplied by the order quantity plus the planned setup time." [Q] |
| Actual production time | APT | "the actual time during which a work unit is producing. It includes only the value-adding functions." [Q] |
| Actual unit setup time | AUST | "the time consumed for the preparation of an order at a work unit." [Q] |
| Actual unit delay time | ADET | "the actual time associated with malfunction-caused interruptions, minor stoppages, and other unplanned time intervals that occur while tasks are being completed that lead to unwanted extension of the order processing time." [Q] |
| Actual unit down time | ADOT | "the actual time when the work unit is not executing order production although it is available." [Q] |
| Actual unit processing time | AUPT | "the actual production time plus the actual unit setup time." [Q] |
| Actual unit busy time | AUBT | "the actual unit processing time plus the actual unit delay time." [Q] |
| Actual order execution time | AOET | "the time from the start of the order until the time of the completion of the order." [Q] |
| Time to repair | TTR | "the actual time during which a work unit is unavailable due to a failure." [Q] |

The worked example uses PBT = reference time (1 440 min) − PSDT − PDOT [Q, S2].
Breaks (12:00–12:30) are modelled as **PDOT** and night hours as **PSDT** [P, S2].

Quantity elements (abbreviations [Q, S1 cl. 3]; their meaning [P, S2]): **PQ** produced
quantity, **GQ** good quantity, **SQ** scrap quantity, **RQ** rework quantity,
**PSQ** planned scrap quantity, **POQ** planned order quantity. S1 clause 3 also
lists Nakajima-style terms (*LT loading time, OPT operating time, NOT net
operating time*) [Q, S1]. Their definitions sit outside the free preview.

S4 maps these elements onto machine states. APT is the machine "Executing" in
"Processing" mode while an order is registered. AUST is the machine in "Setup" mode with
an order registered. If value-adding work happens during setup, setup is split
retrogradely with APT = PQ × PRI [P/Q, S4]. **Without an order context (MES/ERP)
the machine state alone cannot separate APT, AUST, ADET and ADOT** [P, S3/S4].

## 3. Recommended term table for FactoryPulse

"Use" is the recommended glossary term. ISO abbreviations are kept for formulas.

| Concept | Use | Standard basis | Definition (short) | Avoid / synonyms | Conflicts |
|---|---|---|---|---|---|
| Time the machine is scheduled to be usable | **Planned operation time (POT)** | ISO 22400-2 [Q, S1] | Scheduled window, e.g. the shift(s) | "shift time" (OK informally) | Vorne: "Shift Length" [S8] |
| Planned non-production inside POT | **Planned downtime (PDOT)** | ISO/TR 22400-10 [Q, S2] | Breaks, planned maintenance | "planned stop" (Vorne uses that for changeovers!) | Vorne: breaks are excluded from the base and changeovers are "Planned Stops" that still count as losses [S8] |
| OEE base time | **Planned busy time (PBT)** = POT − PDOT | ISO 22400-2 [Q, S1] | Time available for production orders | "Planned production time" (Vorne), "loading time" (Nakajima/JIPM) | Same intent, different name [I] |
| Value-adding run time | **Actual production time (APT)** | ISO [Q, S1] | Producing; excludes setup and delays | "Run time", "uptime" | Vorne Run Time *includes* small stops; ISO APT excludes them (ADET) [Q, S1/S8] |
| Setup / changeover | **Setup time (AUST)**; "changeover" is the event | ISO [Q, S1] | Preparing a work unit for an order | — | Vorne treats changeover as a stop (A loss), as ISO does [S8] |
| Unplanned stops | **Delay time (ADET)** for stops during an order; **down time (ADOT)** when idle without order | ISO [Q, S1] | See section 2 | "Downtime" used loosely for both | Vorne: breakdowns → A, small stops → P [S8] |
| Availability | **Availability** = APT / PBT | ISO [Q, S2/S3] | | "Uptime %" | See section 1 |
| Speed factor | **Effectiveness** = PRI × PQ / APT | ISO [Q, S2/S3] | | "Performance" (Vorne/common) | Name and scope (small stops) [S8] |
| Quality factor | **Quality ratio** = GQ / PQ | ISO [Q, S2] | | "Quality rate" (S3), "Quality" (Vorne), "yield" | — |
| Overall | **OEE** (ISO: "OEE index") | ISO [Q, S2] | A × E × Q | — | — |
| Ideal time per part | **Planned run time per item (PRI)**; informal alias **ideal cycle time** if per *cycle* | ISO [Q, S1]; Vorne [Q, S8] | "planned time for producing one quantity unit" | "Standard time", "target cycle time", "takt time" (a demand rate, not a capability [I]) | ISO PRI is *per item*. Vorne's Ideal Cycle Time is "the fastest cycle time that your process can achieve" and is used per piece in formulas [Q, S8] |
| One machine repetition | **Cycle** (shot / stroke) | OPC 40083: "JobCycleCounter … number of finished cycles", "LastCycleTime" [Q, S7] | One repetition of the machine's working motion | Using "part" for it | ISO 22400 has no cycle element; it counts *quantity units* [P, S1] |
| Output unit | **Part** (ISO: item / quantity unit; counts PQ, GQ, SQ, RQ) | ISO [Q, S1]; OPC 40083 "JobPartsCounter, JobGoodPartsCounter, JobBadPartsCounter" [Q, S7] | | "piece" (fine), "unit" (clashes with *work unit*) | — |
| Parts per cycle | **Cavities / parts per cycle** | OPC 40083 lists `NumCavities` alongside separate cycle and part counters [P, S7] | Parts produced per cycle | — | Not in ISO 22400. PRI = ideal cycle time ÷ parts per cycle [I] |
| Bad, unrecoverable | **Scrap (SQ)** | ISO [Q, S1/S2]; SAP confirmations: yield/scrap/rework [P, S9] | | "reject", "bad parts" (OPC 40083) | — |
| Bad, recoverable | **Rework (RQ)** | ISO [Q, S1/S2] | Counted in PQ, not in GQ [P, S2] | — | Vorne also counts reworked parts as quality loss [Q, S8] |
| Good output | **Good quantity (GQ)** | ISO [Q, S1] | | "yield" (SAP term for confirmed good quantity [P, S9]) | — |
| What is produced | **Product** (ERP: material) | ISA-95 product definition [I] | | "article", "SKU" | — |
| Sequence of steps for a product | **Routing** | SAP/ERP practice [P, S9]; ISA-95: product segments / operations definition [I] | Ordered list of operations | "process plan", "work plan" (German *Arbeitsplan*) | ISA-95 has no "routing" term; it uses product/operations segments [I] |
| One step of a routing at one work centre | **Operation** | SAP routing "operation" with standard values [P, S9]; ISO/TR 22400-10's **production order sequence (POS)** is the executed instance of one on one work unit [P, S2]; ISA-95 **segment** [I] | Carries PRI and PUST | **"Workstep"**: not a term in ISO 22400 or ISA-95 [P, S1/S5/S6]. In German practice *Arbeitsschritt* is a sub-step *within* an operation (*Arbeitsgang*) [I] | Recommend **Operation**, not Workstep |
| Machine | **Work unit** in ISO/ISA-95. For discrete production the ISA-95 work-unit type is **work cell**. "Machine" is fine in prose | ISA-95 via OPC 10030: "A work unit is any element of the equipment hierarchy under a work centre." [Q, S5] | | "asset", "station", "resource" | SAP "work center" ≈ machine or machine group. ISA-95 "work centre" is the *grouping* above it [I] |
| Group of machines | **Work centre**; for discrete production a **production line** | OPC 10030: "Work centres are typically the grouping of equipment scheduled by the Level 4 or Level 3 functions." [Q, S5] | | — | Collides with SAP's "work center" [I] |
| Order to make N of a product | **Production order** (ISO 22400 abbreviation PO [Q, S1]) | ISO; ISA-95 production request ("production request (or production order)") [Q, S6] | | "work order" (common in US/maintenance), "job" | ISA-95 splits it: production request → work schedule → work request → **job order** ("a request for a unit of work to be executed") [Q, S6] |
| Execution of one operation of an order | **Production order sequence**/operation, or ISA-95 **job order** | [P, S2]; [Q, S6] | | — | Pick one. Recommend "operation" (of an order) |
| Calendar shift | **Shift** (common practice) | Not defined in ISO 22400; modelled as POT windows [P, S1/S2] | | — | — |
| Break | **Break** → part of **planned downtime** | [P, S2 example] | | — | Vorne excludes breaks from Planned Production Time [Q, S8]; same effect |

## 4. Notable conflicts, summarised

1. **"Performance" vs "Effectiveness"**, and where small stops go (section 1). FactoryPulse
   must pick one model and state it. Recommendation: use ISO factor names and ISO
   placement (APT excludes delays), and mention the Vorne mapping in docs [I].
2. **"Work center"**: ISA-95 means a grouping (line or area level), while SAP means the
   resource an operation runs on, usually a machine [I]. Use **work unit**/machine
   for the single machine.
3. **"Workstep"** has no standard backing. **Operation** is the ERP/MES term.
   ISO/TR 22400-10 calls an order's operation on a work unit a **production
   order sequence** [P, S2].
4. **Cycle vs part**: ISO 22400 counts only items. Cycles appear in machine-level
   specs (OPC 40083 cycle counters next to part counters and `NumCavities`) [P, S7].
   A cycle counter measures cycles. Parts = cycles × parts per cycle, minus empty or
   aborted cycles [I].
5. **Ideal cycle time**: ISO's PRI is per item. Vorne's "Ideal Cycle Time" is used per
   piece in formulas but described as a cycle time [S8]. For multi-cavity tools,
   store the ideal **cycle** time and parts per cycle, and derive PRI [I].
6. **Work order vs production order vs job**: ISO uses production order. ISA-95 has the
   chain production request → work request → job order [Q, S6]. "Work order" is
   common colloquially and in maintenance (CMMS) [I].

## 5. Open points (not verifiable from free sources)

- Exact ISO 22400-2 clause-6 KPI table entries (e.g. the OEE "Notes" field and
  range) and the definitions of LT/OPT/NOT. They sit outside the free preview.
- Whether ISO 22400-2:2014/Amd 1:2017 changed any of the above. The TR-10 example
  (2018), which already includes energy KPIs, is consistent with the 2014 formulas [I].
- Normative ISA-95 / IEC 62264 wording for process segment, product segment and
  operations segment. The ISA and IEC previews were not retrievable.
- VDMA 66412-1, the German MES KPI guideline that predates ISO 22400, was not checked [I].
