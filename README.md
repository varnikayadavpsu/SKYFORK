<div align="center">

# Skyfork

### See every future. Then fly the safe one.

**Agentic AI for air traffic control. Skyfork watches the airspace in 3D, invents the next crisis on purpose, proves every rescue plan in a physics simulator, and turns the result into plain-language advice for controllers and scored practice for trainees.**

![Stage](https://img.shields.io/badge/Nittany%20AI%20Challenge-Prototype%20Round-1E407C)
![School](https://img.shields.io/badge/Penn%20State-2026-041E42)
![Focus area](https://img.shields.io/badge/focus%20area-Other%3A%20aviation%20safety%20%2B%20ATC%20training-2ea44f)
![Simulator](https://img.shields.io/badge/physics%20referee-BlueSky%20(TU%20Delft)-0b7285)
![Agents](https://img.shields.io/badge/agents-Gemini-8E75B2)

<img src="docs/images/hero.jpg" alt="Skyfork end card: See every future. Then fly the safe one." width="820">

**[▶ Watch the prototype video on YouTube (4:23)](https://www.youtube.com/watch?v=-Xq9MSOe9V8)**

</div>

> **The AI is the adversary and the coach, never the controller.**
> Skyfork advises. It never transmits. A human controller makes every call.

<div align="center">
<img src="docs/images/demo.gif" alt="Animated demo: BlueSky rejects Plan C at 0.49 nm, Plan B passes all nine storm futures, then the recommendation appears" width="720">
<br><sub>From the video: BlueSky rejects Plan C at 0.49 nm separation, Plan B is flown across nine storm futures and passes all nine, and the controller gets the advice. The numbers come from a real prototype run.</sub>
</div>

---

## Contents

1. [At a glance](#at-a-glance)
2. [Submission summary](#submission-summary) (problem, MVP use case, data, technology)
3. [The problem](#the-problem)
4. [Who it serves and why it matters](#who-it-serves-and-why-it-matters)
5. [Run the prototype](#run-the-prototype) (Gemini agents + BlueSky, live)
6. [How it works](#how-it-works)
7. [System architecture](#system-architecture)
8. [The agent team](#the-agent-team)
9. [The physics referee and parallel futures](#the-physics-referee-and-parallel-futures)
10. [Two modes: advisory and training](#two-modes-advisory-and-training)
11. [Walkthrough: the demo scenario](#walkthrough-the-demo-scenario)
12. [How Skyfork differs from today's tools](#how-skyfork-differs-from-todays-tools)
13. [User experience and accessibility](#user-experience-and-accessibility)
14. [Ethics, safety and responsible use](#ethics-safety-and-responsible-use)
15. [Feasibility and roadmap](#feasibility-and-roadmap)
16. [Limitations and how we measure success](#limitations-and-how-we-measure-success)
17. [The prototype video](#the-prototype-video)
18. [What is real and what is demo](#what-is-real-and-what-is-demo)
19. [Team](#team)
20. [Sources and credits](#sources-and-credits)

---

## At a glance

| | |
|---|---|
| **What** | A team of AI agents around one shared 3D picture of the airspace, with a physics simulator as referee |
| **Who it helps** | Air traffic controllers (live advice) and controller trainees (realistic, scored, adaptive practice) |
| **Focus area** | **Other: aviation safety and air traffic controller training** (preventing runway and airborne conflicts, and realistic practice for trainees during a national controller shortage) |
| **Core idea** | Agents *propose* rescue plans; a physics simulator *decides* which are actually safe, across nine possible futures |
| **Key promise** | No plan reaches a human unless it survived the physics, and Skyfork never talks to a pilot |
| **Video** | [Skyfork prototype video on YouTube (4:23)](https://www.youtube.com/watch?v=-Xq9MSOe9V8) |
| **Competition** | Nittany AI Challenge (Penn State), prototype round · due Fri Dec 11, 2026, 12:00 p.m. ET |

---

## Submission summary

These four sections follow the Nittany AI Challenge prototype documentation fields and their word limits.

### Problem / opportunity statement

U.S. airspace crises rarely arrive one at a time. Storms, failing equipment, closed runways and vehicles in the wrong place stack up, and controllers get seconds to untangle them with tools built decades ago. Weather alone causes about three quarters of system-impacting delays. In fall 2026, more than 7,000 flights were delayed in a single day after Thanksgiving, a failed telecom upgrade halted every departure in the country for 4 hours 39 minutes, and at LaGuardia a landing jet struck a fire truck crossing the runway, killing both pilots. At the same time, the U.S. is short of certified controllers and only a small share of applicants complete training.

Today's tools show controllers *what is happening now*. They do not show *what could happen next*, and they cannot prove that a fix will work before someone commits to it. Trainees rarely get to practise these stacked crises before they meet one for real.

Skyfork uses AI in two complementary ways. **Gemini agents** reason over a shared 3D picture of traffic, weather and the airport surface: they forecast the storm, track fuel, watch for runway incursions, deliberately invent the next plausible crisis, and propose three rescue plans with different priorities. **BlueSky**, an open-source physics simulator from TU Delft, then flies every plan and rejects any that breaks separation, fuel or runway rules, and replays survivors across nine variations of the storm. The language model generates options; the physics decides what is safe.

### MVP use case

**Primary user: a controller trainee** (for example, a student in an FAA Collegiate Training Initiative program or a new hire in facility training).

The trainee opens a session. Skyfork loads a crisis, such as a storm cell approaching final while a low-fuel aircraft waits in the holding stack. The trainee works the scenario live in 3D with a radio and a clock, typing clearances such as *"NOVA 412, turn left heading 310, descend and maintain 4000."* Each clearance is flown in BlueSky. At the end, the trainee gets a debrief scored against the physics-verified best plan on separation, delay, fuel margin and reaction time, with one sentence of coaching ("Solid sequencing. Separation got tight near the cell."). The chaos agent then generates the next scenario aimed at the trainee's weakest skill.

**Secondary user: an instructor**, who sees which skills a cohort struggles with and assigns scenarios.

**Later user: a certified controller** in advisory mode, who receives a four-step recommendation with each step's proof one tap away, and chooses to accept, modify or ignore it.

**Benefit:** more realistic practice hours per trainee without a live airport, targeted at individual weak spots, at the moment the system is short of controllers. Training carries no live-operations risk, so it is the first place Skyfork can be deployed.

### Data availability

**Used in the prototype:**
- **Aircraft traffic:** [OpenSky Network REST API](https://openskynetwork.github.io/opensky-api/rest.html) (ADS-B positions, altitudes, speeds). Free for research and non-commercial use.
- **Weather:** [NOAA aviationweather.gov Data API](https://aviationweather.gov/data/api/) (radar, METAR, TAF). Free, U.S. public data.
- **Airport layout:** public airport diagrams (runways, taxiways). The prototype's 3D airport is a stylised model.
- **Problem facts:** FAA, NTSB and news sources listed under [Sources](#sources-and-credits).
- **Demo scenario:** illustrative and scripted to show the full flow.

**Needed for the MVP:**
- Recorded OpenSky state vectors and NOAA radar for real storm days (for example Nov 29, 2026) to replay as training scenarios.
- FAA NOTAMs (runway closures) through the FAA NOTAM API.
- Separation minima and procedures from the FAA's Air Traffic Control order (JO 7110.65), used as hard rules in the referee.
- Public NTSB docket data, to rebuild real incidents as after-action training scenarios.
- Anonymised trainee performance data from pilot users, collected with consent, to tune scoring.

All of these sources are public or can be gathered from consenting users. No live FAA operational feed is required for the training MVP.

### Technology

**Approach:** *Agents propose, physics decides.* A shared world state (traffic, weather, surface) is passed to specialised Gemini agents. Their outputs are structured JSON (forecasts, crisis candidates with likelihoods, rescue plans as clearance lists). Every plan is converted into BlueSky commands, flown, and checked for minimum separation, fuel reserve and runway use. Surviving plans are re-flown across nine perturbed storm futures. Only verified results are rendered as a recommendation or used to score a trainee.

**AI and platform components in the prototype:**
- Google **Gemini** (prompted agents: weather, traffic, surface, chaos, three rescue agents)
- **BlueSky** open ATM simulator (TU Delft) as the physics referee
- OpenSky Network and NOAA APIs for inputs
- three.js / WebGL 3D view, 2D radar scope and agent panels
- Video pipeline: Kokoro TTS, Whisper speech check, ffmpeg

**Planned for the MVP:**
- Gemini structured output and function calling, so agents emit BlueSky-ready commands
- Ensemble weather perturbation (nine futures) generated from NOAA forecast spread
- Speech-to-text for spoken trainee clearances and read-back scoring
- A scoring service and instructor dashboard backed by a database
- Hard-rule guardrail layer (separation and fuel minimums) checked before anything is displayed

**Other services:** cloud hosting for the simulator workers, authentication for trainees and instructors, and logging for every recommendation shown.

---

## The problem

<table>
<tr>
<td width="25%" align="center"><h3>74%</h3>of system-impacting delays are caused by weather<br><sub>FAA, OPSNET, Jun 2017 – May 2023</sub></td>
<td width="25%" align="center"><h3>7,000+</h3>flights delayed in one day<br><sub>Sun Nov 29, 2026 · AirlineGeeks counted 7,803</sub></td>
<td width="25%" align="center"><h3>4 h 39 m</h3>every U.S. departure held<br><sub>Nov 13, 2026 · 3:36 → 8:15 p.m. ET · failed telecom upgrade</sub></td>
<td width="25%" align="center"><h3>2 killed</h3>jet strikes fire truck crossing runway 4<br><sub>LaGuardia, Mar 22, 2026 · NTSB DCA26MA161</sub></td>
</tr>
</table>

Other context: a target of 12,563 certified controllers against about 11,000 working; only about 2% of applicants complete training; the April 28, 2025 Newark radar and communications outage (~90 s); and the January 29, 2025 midair collision near DCA (67 killed).

```mermaid
flowchart LR
    W[Storm cell<br/>on final approach] --> S((Controller<br/>has seconds))
    R[Runway<br/>closure] --> S
    V[Vehicle crossing<br/>active runway] --> S
    F[Low-fuel aircraft<br/>in the stack] --> S
    E[Equipment<br/>failure] --> S
    S --> X[Decisions under<br/>stacked pressure,<br/>with tools built decades ago]

    style S fill:#7a1f1f,color:#fff,stroke:#ff6b6b
    style X fill:#3b1010,color:#fff,stroke:#ff6b6b
```

<div align="center"><img src="docs/images/who-it-hits.jpg" alt="Who does this hit: 44,000 flights a day, millions of passengers, about 11,000 certified controllers against a target of 12,563" width="720"></div>

**They stack up.** And they are untangled with tools built decades ago.

---

## Who it serves and why it matters

| Area | How Skyfork helps |
|---|---|
| **Controller training** | Gives controller trainees unlimited, realistic, physics-scored practice on stacked crises, adapted to each person's weakest skill, during a national controller shortage |
| **Aviation safety** | Flags runway incursions and loss-of-separation risks early, and only shows plans that a simulator has proven safe |
| **Fuel and emissions (secondary)** | Comparing plans on added delay and diversions also exposes extra holding and fuel burn, which a future version can report directly |

**Users we are designing for:** controller trainees, training instructors, and (later) certified tower and approach controllers. **Who benefits downstream:** passengers and crews, through fewer conflicts and better-handled disruptions.

---

## Run the prototype

The working core lives in [`prototype/`](prototype/). Gemini agents write rescue plans, BlueSky flies every plan, the plans are re-flown across 9 storm futures, and Gemini explains the verified result. See [prototype/README.md](prototype/README.md) to run it in about 2 minutes.

<div align="center"><img src="docs/images/live-run.jpg" alt="Screen recording of the live prototype run: Plan A and Plan C rejected, Plan B 9/9, end to end in 83 seconds" width="820"><br><sub>The live run as shown in the video (<code>out/run-20261208-115824.json</code>, Gemini 3.5 Flash + BlueSky 1.1).</sub></div>

**What that run measured** (KEWR storm on final + fuel emergency, 25 simulated minutes per plan):

| Plan | Written by Gemini for | BlueSky result | Why |
|---|---|---|---|
| **A** | Minimum delay: land all five, 3 min apart | ✘ **Rejected** | Flies through the storm cell: SKY214 130 s, KESTREL88 40 s, VEGA31 100 s |
| **B** | Fuel first: ORION1204 lands now via the FAF, SKY214 vectored heading 120, the rest hold | ✔ **Pass, 9 / 9 futures** | 0 s in the storm, 1,000 ft+ vertical separation throughout; ORION1204 lands T+5.5 with 16.5 min of fuel, SKY214 lands T+9.1 |
| **C** | Lowest workload: ORION1204 lands, the other four divert to KPHL | ✘ **Rejected** | Separation falls to 0.49 nm (minimum 3 nm): NOVA412 and KESTREL88 at T+2 min, both climbing |

The whole run, from weather briefing to written advice, took **83 seconds**.

---

## How it works

```mermaid
flowchart TD
    A["1. Shared 3D picture<br/>aircraft, weather, airport surface"] --> B["2. Specialist agents watch<br/>weather · traffic · surface"]
    B --> C["3. Chaos agent invents<br/>the next plausible crisis"]
    C --> D["4. Rescue agents propose plans<br/>A: least delay · B: fuel safety · C: lowest workload"]
    D --> E{"5. Physics referee<br/>BlueSky flies each plan"}
    E -- "breaks separation,<br/>fuel or runway rules" --> REJ["Rejected"]
    E -- "passes" --> F["6. Parallel futures<br/>replay across 9 storm variations"]
    F --> G["7. Recommendation<br/>plain-language steps, proof one tap away"]
    G --> H["Controller decides"]
    G --> T["Trainee is scored<br/>against the verified best"]

    style E fill:#5c3d0b,color:#fff,stroke:#ffb74d
    style REJ fill:#5c0b0b,color:#fff,stroke:#ff6b6b
    style H fill:#12352a,color:#fff,stroke:#66bb6a
```

1. **Shared 3D picture.** Live aircraft positions and weather are rebuilt as one 3D scene: the airport surface, aircraft at their real altitudes, and storms as radar-reflectivity volumes (light rain, heavy rain, and a core no pilot flies through). A classic 2D radar scope stays alongside, so controllers keep the view they already trust.
2. **Specialist agents.** Each watches one part of the problem (see [The agent team](#the-agent-team)).
3. **Chaos agent.** Ranks the next plausible crises by likelihood and injects one.
4. **Rescue agents.** Three agents propose plans with deliberately different priorities.
5. **Physics referee.** Every plan is flown in BlueSky and checked against hard numbers.
6. **Parallel futures.** Survivors are replayed across nine storm variations.
7. **Recommendation.** Plain-language steps, each with its proof one tap away. The controller chooses **Accept**, **Modify** or **View proof**.

---

## System architecture

<div align="center">
<img src="docs/images/architecture.jpg" alt="Architecture: live ADS-B traffic, NOAA weather and airport surface feed a shared 3D picture; Gemini agents propose; BlueSky referee decides; outputs go to advisory and training" width="820">
</div>

```mermaid
flowchart LR
    subgraph IN["Live inputs"]
        ADSB["Live ADS-B traffic<br/>OpenSky Network REST"]
        NOAA["NOAA weather<br/>aviationweather.gov · radar, METAR, TAF"]
        AIRPORT["Airport surface<br/>runways · taxiways · vehicles"]
    end

    PIC["Shared 3D picture<br/>one airspace, every agent"]

    subgraph AG["Gemini agents (propose)"]
        WX["Weather"]
        TR["Traffic"]
        SU["Surface"]
        CH["Chaos"]
        RS["Rescue A · B · C"]
    end

    subgraph REF["BlueSky referee (decides)"]
        BS["TU Delft · separation · fuel · runway"]
        FF["9 storm futures"]
    end

    subgraph OUT["Outputs"]
        ADV["Advisory<br/>the controller decides"]
        TRN["Training<br/>trainee scored · next scenario"]
    end

    ADSB --> PIC
    NOAA --> PIC
    AIRPORT --> PIC
    PIC --> WX & TR & SU
    WX & TR & SU --> CH
    CH --> RS
    RS --> BS
    BS --> FF
    FF --> ADV
    FF --> TRN
    TRN -. "weakest skills" .-> CH

    style PIC fill:#0b3d5c,color:#fff,stroke:#4fc3f7
    style REF fill:#2a1f05,color:#fff,stroke:#ffb74d
    style OUT fill:#0d2a1f,color:#fff,stroke:#66bb6a
```

The dotted loop is the adaptive part: a trainee's weak skills feed the chaos agent, which generates the next scenario aimed at exactly that weakness.

> **Prototype note:** in this round the agents are Gemini prompts, and the scenario shown in the video is scripted to demonstrate the flow end to end.

---

## The agent team

Seven agents share one picture. In the interface each has a live activity line, the active one is highlighted, and an **agent bus** along the bottom shows the messages they pass to each other. Radio calls appear as a live waveform with a transcript.

| # | Agent | Watches | Example output from the demo |
|---|---|---|---|
| 01 | **Weather** | Radar → 3D cell, track, tops | Core 58 dBZ, tops FL380, moving 25 kt; *cell reaches final 4R in 14 min* |
| 02 | **Traffic** | Holding stack, fuel, time to wait | LIBBY hold, 5,000–9,000 ft: VEGA 31 at 9,000 ft with 63 min of fuel; ORION 1204 at 5,000 ft with 22 min, only 12 above reserve |
| 03 | **Surface** | Runways, vehicles, incursions | RWY 4L closed by NOTAM; arrivals on 4R only (44 → 26 per hour); RESCUE 35 crossing 4R with LYRA 509 on final |
| 04 | **Chaos** | Everything above | Ranks candidate crises by likelihood and injects the most plausible one |
| 05 | **Rescue ×3** | The crisis | Three plans: minimum delay, fuel first, lowest workload |
| 06 | **Referee** | Every plan | BlueSky physics check: separation, fuel reserve, runway use |

<table>
<tr>
<td width="50%"><img src="docs/images/weather-agent.jpg" alt="Weather agent: 58 dBZ core, tops FL380, 25 kt, reaching final 4R in 14 minutes"><br><sub><b>Weather agent:</b> the storm as radar returns and reflectivity shells, with tops, motion and a projected track onto final 4R.</sub></td>
<td width="50%"><img src="docs/images/radio-call.jpg" alt="Traffic agent with the LIBBY holding stack, fuel against reserve, and an ATC radio call with waveform"><br><sub><b>Traffic agent:</b> the LIBBY stack with fuel against the 10-minute reserve, while an approach radio call plays as a waveform with a transcript.</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/images/runway-incursion.jpg" alt="Surface agent counting down a runway incursion between LYRA 509 and RESCUE 35"><br><sub><b>Surface agent:</b> a fire truck crossing 4R while a jet is on final. The conflict is flagged with a countdown, and resolved when RESCUE 35 holds short with 38 s to spare.</sub></td>
<td width="50%"><img src="docs/images/chaos-agent.jpg" alt="Chaos agent listing candidate crises with likelihoods and injecting a fuel emergency"><br><sub><b>Chaos agent:</b> candidate crises ranked by likelihood; the top one is injected as a MAYDAY.</sub></td>
</tr>
</table>

**Chaos agent's candidate crises in the live run** (Gemini output):

| Candidate crisis | Likelihood |
|---|---|
| Fuel emergency at the bottom of the holding stack | 0.85 |
| Radio frequency congestion for 2 minutes | 0.65 |
| Storm cell speeds up to 35 kt | 0.40 |
| Second cell forms on the final approach | 0.30 |
| Runway 4R closes for debris | 0.15 |

It injects the top one: **ORION 1204 declares MAYDAY, minimum fuel, 22 minutes remaining.**

### How the agents talk to each other

```mermaid
sequenceDiagram
    autonumber
    participant P as 3D Picture
    participant W as Weather
    participant T as Traffic
    participant S as Surface
    participant C as Chaos
    participant R as Rescue ×3
    participant B as BlueSky referee
    participant H as Controller

    P->>W: radar + forecast
    W-->>C: cell reaches final 4R in 14 min
    P->>T: holding stack state
    T-->>C: fuel and wait budget per aircraft
    P->>S: runway and vehicle positions
    S-->>C: 4L closed, truck crossing 4R
    C->>R: inject "fuel emergency, bottom of stack" (0.85)
    R->>B: Plans A, B, C
    B-->>R: A rejected (storm cell), C rejected (0.49 nm)
    B->>B: re-fly B across 9 storm futures
    B-->>H: B passes 9/9, explained in plain language
    H->>H: accepts, modifies or ignores, then transmits
    Note over H: Skyfork never transmits
```

---

## The physics referee and parallel futures

Large language models are good at proposing ideas and bad at guaranteeing physics. Skyfork separates the two jobs: **Gemini agents propose. BlueSky decides.** Every number below is from the live run.

| Plan | Rescue agent priority | What Gemini wrote |
|---|---|---|
| **A** | Minimum delay | Land all five, released 3 minutes apart, joining a short final |
| **B** | Fuel first | ORION1204 lands now via the FAF at 5,000 ft; SKY214 at T+3 flies heading 120 for 2 min at 4,000 ft, then joins; NOVA412, KESTREL88 and VEGA31 hold at 7,000 / 8,000 / 9,000 ft |
| **C** | Lowest workload | ORION1204 lands; the other four divert to Philadelphia (KPHL), climbing to 12,000–18,000 ft |

<table>
<tr>
<td width="50%"><img src="docs/images/rescue-plans.jpg" alt="Three rescue agents propose Plans A, B and C, drawn over the airspace"><br><sub><b>Three rescue agents</b> answer the crisis at once, each with a different priority.</sub></td>
<td width="50%"><img src="docs/images/physics-referee.jpg" alt="Physics referee replaying Plan A: three jets inside the storm cell, 130 s, 40 s and 100 s; Plan A rejected"><br><sub><b>Plan A</b> lands everyone fast but flies three jets through the cell (130 s, 40 s, 100 s): <b>rejected</b>.</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/images/plan-c-rejected.jpg" alt="Physics referee replaying Plan C: NOVA 412 and KESTREL 88 diverting and climbing to 0.49 nm; Plan C rejected"><br><sub><b>Plan C</b> diverts four aircraft, and two of them climb within <b>0.49 nm</b> of each other (minimum 3 nm): <b>rejected</b>.</sub></td>
<td width="50%"><img src="docs/images/parallel-futures.jpg" alt="Nine storm futures grid with Plan B passing all nine"><br><sub><b>Parallel futures:</b> the survivor, Plan B, is flown again across nine versions of the storm and passes all nine.</sub></td>
</tr>
</table>

```mermaid
flowchart LR
    A["Plan A<br/>minimum delay"] --> BS{"BlueSky<br/>25 min each"}
    B["Plan B<br/>fuel first"] --> BS
    C["Plan C<br/>lowest workload"] --> BS
    BS -->|"storm cell 130 s / 40 s / 100 s"| AX["A rejected"]
    BS -->|"0.49 nm, below 3 nm"| CX["C rejected"]
    BS -->|"passes"| BF["B: 9 storm futures"]
    BF --> BR["9 / 9 hold<br/>0 s in storm"]

    style AX fill:#5c0b0b,color:#fff
    style CX fill:#5c0b0b,color:#fff
    style BR fill:#0d3a1f,color:#fff
```

**The nine futures** perturb the storm so a plan that only works in the expected case is exposed (labels from [`referee.py`](prototype/skyfork/referee.py)):

| # | Future | Plan B |
|---|---|---|
| 1 | Base forecast | ✔ |
| 2 | Cell 20% faster | ✔ |
| 3 | Cell 25% slower | ✔ |
| 4 | Stronger, 20% wider | ✔ |
| 5 | Shifted 2 nm north | ✔ |
| 6 | Shifted 2 nm south | ✔ |
| 7 | Faster and shifted east | ✔ |
| 8 | Weakening, 20% smaller | ✔ |
| 9 | Slower and shifted north | ✔ |

In every future Plan B spends 0 s in the storm and keeps at least 1,000 ft of vertical separation. ORION1204 lands at T+5.5 min with 16.5 min of fuel left, and SKY214 at T+9.1 with 38.9 min. When more than one plan survives, Skyfork puts the trade-offs (pass count, diversions, delay, workload) in front of the human who owns the decision.

---

## Two modes: advisory and training

<table>
<tr>
<td width="50%"><img src="docs/images/recommendation.jpg" alt="Recommendation card with three steps from the live run, ORION 1204 landing at T+5.5 with 16.5 min of fuel, and Accept, Modify, View proof buttons"><br><sub><b>Advisory mode:</b> the verified plan in three steps, written from the measured numbers. Every step links to its proof. The controller decides.</sub></td>
<td width="50%"><img src="docs/images/trainee-debrief.jpg" alt="Trainee debrief scoring 68 out of 100 with separation, delay, fuel margin and reaction time"><br><sub><b>Training mode (concept):</b> trainee #07 scores 68/100 against the verified best. The next scenario targets their weakest skill. Illustrative.</sub></td>
</tr>
</table>

**The advice from the live run** (Plan B, verified in 9 of 9 futures):

1. **ORION1204 lands now** via the FAF at 5,000 ft (lands T+5.5 with 16.5 min of fuel).
2. **At T+3, SKY214 flies heading 120** for 2 min at 4,000 ft, then joins a short final (lands T+9.1).
3. **NOVA412, KESTREL88 and VEGA31 hold** at 7,000, 8,000 and 9,000 ft.

Gemini's explainer adds why: Plan B passed all 9 storm futures with 0 storm seconds, whereas Plan A exposed SKY214 to 130 seconds of storm and Plan C breached separation down to 0.49 nm.

| | Advisory mode | Training mode |
|---|---|---|
| **User** | Certified controller | Trainee |
| **Data** | Live traffic and weather | Replayed or generated crises |
| **Output** | Recommendation card: Accept · Modify · View proof | Score, debrief and next scenario |
| **Who acts** | The controller decides and transmits | The trainee issues clearances |
| **What BlueSky does** | Verifies the AI's plans | Flies the trainee's clearances and compares them with the verified best |

### The training loop

```mermaid
flowchart LR
    S["Scenario<br/>live 3D, radio, clock"] --> I["Trainee issues clearances<br/>e.g. NOVA 412, turn left heading 310,<br/>descend and maintain 4000"]
    I --> F["BlueSky flies<br/>the clearances"]
    F --> SC["Scored vs verified best<br/>separation · delay · fuel · reaction time"]
    SC --> D["Debrief<br/>68 / 100"]
    D --> WK["Weakest skill:<br/>separation in weather"]
    WK --> CH["Chaos agent builds<br/>the next scenario"]
    CH --> S

    style SC fill:#3a2a0b,color:#fff,stroke:#ffb74d
    style CH fill:#3b1040,color:#fff,stroke:#ce93d8
```

**Trainee #07's debrief (storm + fuel emergency):** *"Solid sequencing. Separation got tight near the cell."*

| Skill | Result |
|---|---|
| Separation | 2.6 nm (below the 3.0 nm minimum) |
| Delay | +9 min |
| Fuel margin | 37 min |
| Reaction time | 6.2 s |

Next scenario, generated by the chaos agent from this weakest skill: **Separation in weather.**

---

## Walkthrough: the demo scenario

*The Newark (KEWR) crisis used in the prototype and the video. The scenario is illustrative; the plans, rejections and futures come from the live run.*

```mermaid
timeline
    title One stacked crisis at Newark
    Weather : Storm cell tracking onto final 4R : reaches final in 14 min, tops FL380, 25 kt
    Traffic : Five aircraft in the LIBBY hold, 5,000 to 9,000 ft : fuel tracked against reserve
    Surface : Runway 4L closed, arrivals on 4R only : RESCUE 35 crossing 4R with LYRA 509 on final, flagged 38 s out and held short
    Chaos : ORION 1204 declares MAYDAY : minimum fuel, 22 min remaining
    Rescue : Plans A, B, C proposed by Gemini
    Referee : A rejected, flies through the storm : C rejected, 0.49 nm separation
    Futures : B holds in 9 of 9 storm futures
    Decision : Plain-language advice : the controller decides
```

---

## How Skyfork differs from today's tools

| | Today | Skyfork |
|---|---|---|
| **Surface safety alerting** (e.g. ASDE-X / ASSC alerts, runway status lights) | Warns when a conflict is already forming | Also warns early, *and* proposes a verified fix as part of the whole-airspace plan |
| **Arrival and flow management tools** | Optimise sequencing for the expected case | Test each plan against nine possible futures and show the trade-offs |
| **Controller training simulators** | Instructor-scripted scenarios, scored by hand or with fixed rules | Scenarios generated around each trainee's weakest skill, scored by physics against the verified best plan |
| **General AI assistants** | Can suggest plans but cannot guarantee they are physically safe | A language model never has the last word; a simulator does |

**What is new:** an adversarial "chaos" agent that hunts for the next crisis, multiple rescue agents that deliberately disagree, a physics referee between the AI and the human, and the same engine serving both live advice and adaptive training.

---

## User experience and accessibility

**Built for people who already know the job:**
- A familiar 2D radar scope sits beside the 3D view; the 3D picture adds context rather than replacing the tools controllers trust.
- Recommendations are plain-language steps with numbers one tap away, plus **Accept**, **Modify** and **View proof**.
- Status chips are always visible: *Advisory only · never transmits* and *Illustrative scenario · prototype*.
- Live / Replay / Train modes share one interface, so skills learned in training carry over.

**Accessibility commitments for the MVP:**
- **Colour is never the only signal.** Storm intensity, pass/fail and alerts also carry text labels, numbers or icons, with a colour-blind-safe palette option.
- **Keyboard first.** Every action (accept, modify, issue a clearance) works without a mouse.
- **Screen-reader friendly** advisory and debrief cards, with large-text and high-contrast modes.
- **Captions** on all audio, including radio calls, in training mode.
- **Spoken clearances** as an alternative to typing, and typed clearances as an alternative to speaking.

**Feedback loop:**
- Controllers rate each recommendation (useful / not useful, with an optional reason).
- Trainees complete a one-minute survey after each session, and instructors can flag unfair scores.
- Feedback is reviewed every iteration and feeds both the agent prompts and the scoring rubric.

---

## Ethics, safety and responsible use

```mermaid
flowchart TD
    P1["Never transmits<br/>advice only; humans talk to pilots"]
    P2["Physics before trust<br/>no plan shown unless BlueSky passed it"]
    P3["Proof one tap away<br/>every step is checkable"]
    P4["Uncertainty shown<br/>pass counts across 9 futures, not 'safe'"]
    P5["Training first<br/>the lowest-risk place to deploy"]
```

| Concern | How Skyfork handles it |
|---|---|
| **AI errors and hallucination** | Gemini only proposes. BlueSky verifies separation, fuel and runway use, and hard-rule guardrails (separation and fuel minimums) are checked before anything is displayed. |
| **Over-reliance (automation bias)** | Advisory only, with no path to the radio. The interface shows confidence and the failing futures, and training includes scenarios where the AI's top plan is wrong, so people practise disagreeing with it. |
| **Transparency** | Every step links to its proof: the simulated tracks, the minimum separation and the futures it survived. Every recommendation shown is logged. |
| **Data privacy** | ADS-B positions are public broadcasts, but Skyfork will honour the FAA's aircraft privacy programs (LADD and PIA) and will not store personal data about pilots or passengers. Trainee data is collected with consent, kept private to the trainee and instructor, and never sold. |
| **Fairness in scoring** | Trainees are scored on objective physics outcomes against the verified best plan. Scores are for coaching, not hiring or firing, and instructors can review and override them. |
| **Misuse** | The chaos agent generates operational crises, not attacks. It is restricted to plausible operational events (weather, fuel, equipment, traffic), runs only inside the simulator, and is not exposed as an open-ended tool. |
| **Societal impact** | Skyfork is designed to support controllers, not replace them. Its first goal is to train more of them, faster and better. |

---

## Feasibility and roadmap

**Why it is buildable:** every core component already exists and is free or open source (Gemini API, BlueSky, OpenSky, NOAA). The training product needs no access to live FAA systems and no certification, because it never touches real traffic.

**Deployment path:**

```mermaid
flowchart LR
    P["Prototype<br/>Dec 2026<br/>scripted scenario,<br/>Gemini prompts, BlueSky"] --> M["MVP<br/>spring 2027<br/>working training tool<br/>on replayed real storm days"]
    M --> PI["Pilot<br/>with a collegiate ATC<br/>training program"]
    PI --> SH["Shadow mode<br/>runs beside controllers,<br/>advice not shown"]
    SH --> AD["Advisory<br/>subject to FAA<br/>approval"]
```

| Challenge | Plan |
|---|---|
| **Regulatory** | Start where no certification is required: training. Advisory use in live operations would require FAA approval and software assurance for air traffic systems (for example DO-278A), so it comes last, after shadow-mode evidence. |
| **Data licensing** | OpenSky is free for research and non-commercial use; a commercial product would need a data agreement or another ADS-B provider. NOAA data is public. |
| **Infrastructure** | Simulator runs are parallel and cheap; nine futures per plan can run on cloud workers in seconds. |
| **Cost** | Gemini API and cloud compute per training session; open-source simulator and data keep the base cost low. |
| **Partners we will approach** | Collegiate Training Initiative programs, Penn State aviation and engineering faculty, the BlueSky community at TU Delft, and local airport and tower staff for feedback. |

### Next features

| Feature | What it adds |
|---|---|
| **Equipment-failure agent** | Models outages like Nov 13 (lost radar, comms or NOTAM feeds) and rehearses fallback procedures |
| **Voice in, voice out** | Trainees speak clearances; speech-to-text turns them into simulator commands and scores read-back errors |
| **Fatigue and workload model** | Scenario difficulty and advisory pacing adapt to shift length and traffic |
| **Winter ops** | De-icing queues, braking-action reports and snow removal as new chaos inputs |
| **Multi-airport view** | One storm or closure ripples across EWR, JFK and LGA; flows rebalance across all three |
| **Explainability panel** | "Why this plan", plus the counterfactual: *if the cell speeds up past 32 kt, switch to Plan C* |
| **After-action replay** | Rebuild a public NTSB case as a training scenario, using public data only |
| **Instructor dashboard** | Cohort heat map of weak skills, scenario library, progress over time |
| **Uncertainty display** | Show the nine futures as a band on the storm track instead of one line |

---

## Limitations and how we measure success

**Current limitations (prototype):**
- The scenario in the video is scripted; the agents are Gemini prompts, not yet a fully automated loop.
- BlueSky's aircraft and weather models are simplified; results are only as good as those models.
- Nine futures is a small ensemble; real forecast uncertainty can be larger.
- The 3D airport is stylised, not a survey of Newark.
- Language-model output can be wrong or inconsistent, which is why it is never trusted without the referee.

**How we will measure success in the MVP:**

| Metric | Target direction |
|---|---|
| Unsafe plans caught by the referee before display | 100% of plans checked; zero unsafe plans shown |
| False alarms on runway incursions | As low as possible, measured on replayed real traffic |
| Trainee score improvement across sessions | Rising scores on each trainee's weakest skill |
| Instructor and trainee ratings | Usefulness and fairness ratings from pilot users |
| Time to a verified recommendation | Seconds, fast enough for a live crisis |

---

## The prototype video

**Skyfork v6** · 4:23 · 1080p · fast narration, ATC radio calls, an original score and English subtitles.

**Watch:** [youtube.com/watch?v=-Xq9MSOe9V8](https://www.youtube.com/watch?v=-Xq9MSOe9V8)

<a href="https://www.youtube.com/watch?v=-Xq9MSOe9V8"><img src="docs/images/video-thumbnail.jpg" alt="Skyfork prototype video on YouTube: See every future. Then fly the safe one." width="720"></a>

| Time | Scene | What you see |
|---|---|---|
| 0:00–0:19 | **News cold open** | Fall 2026 in headlines, fast cuts: storms, 7,200+ delays, a nationwide ground stop, an aging system, LaGuardia (short, credited excerpts) |
| 0:19–0:59 | **The problem** | 74% of delays from weather; 7,000+ flights delayed in a day; 4 h 39 m ground stop; LaGuardia; who it hits (44,000 flights a day, ~11,000 controllers, 1,500 short); *"They stack."* |
| 0:59–1:10 | **Skyfork** | *See the next crisis before it happens. Prove the fix before anyone has to choose.* |
| 1:10–1:19 | **One shared picture** | The 3D airport builds; radar on the left, the Gemini agent team on the right |
| 1:19–1:35 | **Weather agent** | 58 dBZ, tops FL380, 040° at 25 kt; 14 minutes to final 4R |
| 1:35–1:53 | **Traffic agent** | The LIBBY stack with fuel against reserve; an approach radio call with live waveform |
| 1:53–2:10 | **Surface agent** | 4L closed; fire truck crossing 4R with a jet on final; flagged 38 s out; *"Rescue 35, hold short!"* |
| 2:10–2:25 | **Chaos agent** | Real candidate crises (0.85 … 0.15); fuel emergency injected; MAYDAY call |
| 2:25–2:33 | **Rescue agents** | Plans A, B, C drawn over the airspace |
| 2:33–2:52 | **Physics referee** | BlueSky: A rejected (storm cell 130 s / 40 s / 100 s), C rejected (0.49 nm) |
| 2:52–3:00 | **Parallel futures** | Plan B flown in nine storm futures: 9 / 9 |
| 3:00–3:12 | **Recommendation** | ORION1204 lands T+5.5 with 16.5 min of fuel; *"The controller decides."* |
| 3:12–3:30 | **The real run** | Screen recording of `run_demo.py`, sped up, with the result lines highlighted; 83 s end to end |
| 3:30–3:43 | **Training mode** | Trainee clears NOVA 412 in the same crisis; debrief 68/100; next scenario from the weakest skill (concept) |
| 3:43–3:59 | **What is new + impact** | Today's tools warn; Skyfork proves the fix. Fewer delays, safer runways, faster training |
| 3:59–4:08 | **Under the hood** | *Gemini agents propose. BlueSky decides.* |
| 4:08–4:23 | **Close** | *See it early. Practice it often.* Skyfork · See every future. Then fly the safe one. |

**How it was made:** everything is code. Two web pages draw each frame as a function of time on an HTML canvas (an editorial page for the problem and the run, and Varnika's illustrated 3D airport with a dark controller interface for the demo); a headless browser captures 30 frames a second; ffmpeg joins them with the narration (Kokoro TTS, checked with Whisper speech recognition), synthetic radio calls and an original score. Only the news excerpts and the screen recording were not generated.

---

## What is real and what is demo

| Real and sourced | Illustrative (prototype scenario) |
|---|---|
| The live run in [`prototype/`](prototype/) and everything the video shows from it: the chaos likelihoods, Plans A, B and C, both rejections, Plan B's 9 / 9, the landing times and fuel, the advice, the 83 s run | The Newark storm scenario and its geometry (a prototype scenario, not live data yet) |
| The facts in [The problem](#the-problem) | All callsigns (NOVA 412, SKY 214, KESTREL 88, VEGA 31, ORION 1204, LYRA 509, RESCUE 35) |
| The news excerpts (short and credited) | The runway-incursion beat (4L closure, RESCUE 35 and LYRA 509, the 38 s countdown) |
| BlueSky, OpenAP, OpenSky, NOAA and Gemini as real tools and data sources | Trainee #07, the 68/100 debrief and the training loop (a concept, not built yet) |
| | The 3D airport (stylised), the aircraft paths drawn on it, and the radio voices (synthetic) |

The LaGuardia controller audio and wreck close-ups were left out of the video on purpose, out of respect for the two pilots who died.

---

## Team

| Name | Role | What they own |
|---|---|---|
| **Anant Patel** | Team lead | Sets direction and keeps the team on schedule through each phase. Leads the problem research: aviation incident reports, FAA delay data and the controller-workload literature, and turns them into the facts the product is built on. Owns data analysis and the backend data pipeline (traffic and weather feeds into the scenario engine), and leads the pitch, the video and the presentation. |
| **Varnika Yadav** ([@varnikayadavpsu](https://github.com/varnikayadavpsu)) | Technical lead | Owns the build end to end: system design and planning, the AI engineering of the Gemini agent team, the simulation and separation algorithms with the BlueSky referee, full-stack development, the frontend layout of the controller and trainee views, and the GitHub repository. |

Penn State · Nittany AI Challenge 2026

---

## Sources and credits

**Problem facts**
- FAA: [FAQ: Weather Delay](https://www.faa.gov/nextgen/programs/weather/faq)
- AirlineGeeks: Storms, Crowds Complicate Post-Thanksgiving Rush
- Fast Company: FAA ground stop coverage
- NPR / KUOW: FAA blames Friday's ground stop on equipment issue during telecoms upgrade
- Business Traveller: What caused the FAA shutdown in November
- NTSB DCA26MA161: Air Canada Express 8646 collides with fire truck at LaGuardia
- PBS / AP: LaGuardia collision kills pilot and copilot

**Tools and data**
- [BlueSky open ATM simulator (TU Delft)](https://github.com/TUDelft-CNS-ATM/bluesky)
- [OpenSky Network REST API](https://openskynetwork.github.io/opensky-api/rest.html)
- [NOAA aviationweather.gov Data API](https://aviationweather.gov/data/api/)
- Google Gemini

**Video credits**
- News excerpts: The National News Desk, BBC News, CBS Evening News, Fox News; short, credited clips used for commentary in a student competition.
- Piano samples: Salamander Grand Piano by Alexander Holm, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
- Open-source tools: three.js, Kokoro TTS, Whisper / sherpa-onnx, ffmpeg.

<div align="center">

**Storms will keep coming. Equipment will keep aging.**
**See it early. Practice it often.**

*Skyfork · Nittany AI Challenge 2026 · Prototype*

</div>
