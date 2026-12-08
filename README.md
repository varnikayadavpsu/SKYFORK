<div align="center">

# Skyfork

### See every future. Then fly the safe one.

**Agentic AI for air traffic control. Skyfork watches the airspace in 3D, invents the next crisis on purpose, proves every rescue plan in a physics simulator, and turns the result into plain-language advice for controllers and scored practice for trainees.**

![Stage](https://img.shields.io/badge/Nittany%20AI%20Challenge-Prototype%20Round-1E407C)
![School](https://img.shields.io/badge/Penn%20State-2026-041E42)
![AI for Good](https://img.shields.io/badge/AI%20for%20Good-Education%20%7C%20Public%20Safety-2ea44f)
![Simulator](https://img.shields.io/badge/physics%20referee-BlueSky%20(TU%20Delft)-0b7285)
![Agents](https://img.shields.io/badge/agents-Gemini-8E75B2)

<img src="docs/images/hero.jpg" alt="Skyfork title card: See every future. Then fly the safe one." width="820">

</div>

> **The AI is the adversary and the coach, never the controller.**
> Skyfork advises. It never transmits. A human controller makes every call.

<div align="center">
<img src="docs/images/demo.gif" alt="Animated demo: nine storm futures are simulated for Plans B and C, then the recommendation card appears" width="720">
<br><sub>Nine storm futures are flown for each surviving plan, then the controller gets a four-step recommendation. Illustrative prototype scenario.</sub>
</div>

---

## Contents

1. [At a glance](#at-a-glance)
2. [Submission summary](#submission-summary) (problem, MVP use case, data, technology)
3. [The problem](#the-problem)
4. [Who it serves and why it is AI for good](#who-it-serves-and-why-it-is-ai-for-good)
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
| **AI for good area** | **Education** (training controllers during a national shortage) and **public safety** (preventing runway and airborne conflicts) |
| **Core idea** | Agents *propose* rescue plans; a physics simulator *decides* which are actually safe, across nine possible futures |
| **Key promise** | No plan reaches a human unless it survived the physics, and Skyfork never talks to a pilot |
| **Competition** | Nittany AI Challenge (Penn State), prototype round · due Fri Dec 11, 2026, 5 p.m. ET |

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

**They stack up.** And they are untangled with tools built decades ago.

---

## Who it serves and why it is AI for good

| Area | How Skyfork helps |
|---|---|
| **Education** | Gives controller trainees unlimited, realistic, physics-scored practice on stacked crises, adapted to each person's weakest skill, during a national controller shortage |
| **Public safety (humanitarian)** | Flags runway incursions and loss-of-separation risks early, and only shows plans that a simulator has proven safe |
| **Environment (secondary)** | Comparing plans on added delay and diversions also exposes extra holding and fuel burn, which a future version can report directly |

**Users we are designing for:** controller trainees, training instructors, and (later) certified tower and approach controllers. **Who benefits downstream:** passengers and crews, through fewer conflicts and better-handled disruptions.

---

## Run the prototype

The working core lives in [`prototype/`](prototype/). Gemini agents write rescue plans, BlueSky flies every plan, the plans are re-flown across 9 storm futures, and Gemini explains the verified result. See [prototype/README.md](prototype/README.md) to run it in about 2 minutes.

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

Seven agents share one picture. In the interface each has a live activity line, and the active one is highlighted.

| # | Agent | Watches | Example output from the demo |
|---|---|---|---|
| 01 | **Weather** | Radar → 3D cell, track, tops | Core 58 dBZ, tops FL380, moving 25 kt; *cell reaches final 4R in 14 min* |
| 02 | **Traffic** | Holding stack, fuel, time to wait | LIBBY hold: VEGA 31 at 10,000 ft with 33 min of fuel; ORION 1204 at 6,000 ft with 22 min |
| 03 | **Surface** | Runways, vehicles, incursions | RWY 4L closed by NOTAM; arrivals on 4R only (44 → 26 per hour); RESCUE 35 crossing 4R with LYRA 509 on final |
| 04 | **Chaos** | Everything above | Ranks candidate crises by likelihood and injects the most plausible one |
| 05 | **Rescue ×3** | The crisis | Three plans: least delay, fuel safety, lowest workload |
| 06 | **Referee** | Every plan | BlueSky physics check: separation, fuel reserve, runway use |

<table>
<tr>
<td width="50%"><img src="docs/images/weather-agent.jpg" alt="Weather agent card with storm intensity, tops and projected arrival on final"><br><sub><b>Weather agent:</b> the storm as nested reflectivity shells, with tops and a projected track.</sub></td>
<td width="50%"><img src="docs/images/traffic-agent.jpg" alt="Traffic agent showing the LIBBY holding stack with fuel per aircraft"><br><sub><b>Traffic agent:</b> the LIBBY holding stack with altitude and fuel for each aircraft.</sub></td>
</tr>
<tr>
<td width="50%"><img src="docs/images/runway-incursion.jpg" alt="Surface agent counting down a runway incursion between LYRA 509 and RESCUE 35"><br><sub><b>Surface agent:</b> a fire truck crossing 4R while a jet is on final. The conflict is flagged with a countdown, and resolved when RESCUE 35 holds short with 38 s to spare.</sub></td>
<td width="50%"><img src="docs/images/chaos-agent.jpg" alt="Chaos agent listing candidate crises with likelihoods"><br><sub><b>Chaos agent:</b> candidate crises ranked by likelihood.</sub></td>
</tr>
</table>

**Chaos agent's candidate crises in the demo:**

| Candidate crisis | Likelihood |
|---|---|
| Fuel emergency, bottom of stack | 0.18 |
| Go-around into the cell | 0.12 |
| Second cell forms on final | 0.09 |
| Frequency congestion | 0.07 |
| Comms outage, sector 2 | 0.04 |
| Bird strike on departure | 0.03 |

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
    C->>R: inject "fuel emergency, bottom of stack" (0.18)
    R->>B: Plans A, B, C
    B-->>R: A rejected, 2.1 nm, below 3.0 nm
    B->>B: replay B and C across 9 futures
    B-->>H: B 8/9 · C 9/9 with 2 diversions
    H->>H: accepts, modifies or ignores, then transmits
    Note over H: Skyfork never transmits
```

---

## The physics referee and parallel futures

Large language models are good at proposing ideas and bad at guaranteeing physics. Skyfork separates the two jobs: **Gemini agents propose. BlueSky decides.**

| Plan | Rescue agent priority | Idea |
|---|---|---|
| **A** | Least delay | Sequence by time |
| **B** | Fuel safety | Vector south of the cell |
| **C** | Lowest workload | Divert two flights |

<table>
<tr>
<td width="50%"><img src="docs/images/physics-referee.jpg" alt="Physics referee showing Plan A minimum separation 2.1 nm against 3.0 nm required, rejected"><br><sub><b>Plan A</b> is replayed at 40× speed. Separation falls to <b>2.1 nm</b>, below the 3.0 nm required: <b>rejected</b>, even though fuel and runway checks pass.</sub></td>
<td width="50%"><img src="docs/images/parallel-futures.jpg" alt="Nine storm futures grid with Plan B passing 8 of 9 and Plan C passing 9 of 9"><br><sub><b>Parallel futures:</b> Plan B holds in 8 of 9, failing only if the cell shifts south. Plan C holds in 9 of 9 at the cost of two diversions.</sub></td>
</tr>
</table>

```mermaid
flowchart LR
    A["Plan A<br/>least delay"] --> BS{"BlueSky"}
    B["Plan B<br/>fuel safety"] --> BS
    C["Plan C<br/>low workload"] --> BS
    BS -->|"2.1 nm, below 3.0 nm"| AX["A rejected"]
    BS -->|"passes"| BF["B: 9 futures"]
    BS -->|"passes"| CF["C: 9 futures"]
    BF --> BR["8 / 9 hold<br/>min sep 3.7 nm"]
    CF --> CR["9 / 9 hold<br/>min sep 5.1 nm"]

    style AX fill:#5c0b0b,color:#fff
    style BR fill:#5c4a0b,color:#fff
    style CR fill:#0d3a1f,color:#fff
```

**The nine futures** perturb the storm so a plan that only works in the expected case is exposed:

| # | Future | Plan B (vector south) | Plan C (divert two) |
|---|---|---|---|
| 1 | Base forecast | ✔ 3.7 nm | ✔ 5.1 nm |
| 2 | Cell 20% faster | ✔ 3.7 nm | ✔ 5.1 nm |
| 3 | Cell 30% slower | ✔ 3.7 nm | ✔ 5.1 nm |
| 4 | Stronger core | ✔ 3.7 nm | ✔ 5.1 nm |
| 5 | Weaker core | ✔ 3.7 nm | ✔ 5.1 nm |
| 6 | Shifted north | ✔ 3.7 nm | ✔ 5.1 nm |
| 7 | Shifted south | ✘ 2.6 nm | ✔ 5.1 nm |
| 8 | Faster + north | ✔ 3.7 nm | ✔ 5.1 nm |
| 9 | New cell west | ✔ 3.7 nm | ✔ 5.1 nm |

**The trade-off, shown before anyone chooses:**

| | Plan B | Plan C |
|---|---|---|
| Robustness | 8/9 | 9/9 |
| Diversions | 0 | 2 |
| Added delay | +9 min | +4 min |
| Controller workload | Medium | Low |

Plan B keeps every flight landing at Newark but fails in one future. Plan C never fails but sends two flights elsewhere. Skyfork does not hide that trade-off; it puts it in front of the human who owns the decision, with a trigger for switching.

---

## Two modes: advisory and training

<table>
<tr>
<td width="50%"><img src="docs/images/recommendation.jpg" alt="Recommendation card with four steps, confidence 0.91, and Accept, Modify, View proof buttons"><br><sub><b>Advisory mode:</b> a four-step recommendation with confidence 0.91. Every step links to its proof. The controller decides.</sub></td>
<td width="50%"><img src="docs/images/trainee-debrief.jpg" alt="Trainee debrief scoring 68 out of 100 with separation, delay, fuel margin and reaction time"><br><sub><b>Training mode:</b> trainee #07 scores 68/100 against the verified best. The next scenario targets their weakest skill.</sub></td>
</tr>
</table>

**The recommendation in the demo** (confidence 0.91):

1. **Hold RESCUE 35 short of 4R.** Runway clears in 40 s.
2. **ORION 1204 lands first on 4R.** Priority; lands with 19 min of fuel.
3. **Vector the stack south of the cell.** Plan B, holds in 8 of 9 futures.
4. **Backup: divert KESTREL 88 and VEGA 31.** Switch to Plan C if the cell exceeds 32 kt.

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

*An illustrative Newark (KEWR) crisis used in the prototype video.*

```mermaid
timeline
    title One stacked crisis at Newark
    Weather : Storm cell tracking onto final 4R : reaches final in 14 min, tops FL380, 25 kt
    Traffic : Five aircraft in the LIBBY hold : fuel tracked per aircraft
    Surface : Runway 4L closed, arrivals on 4R only : RESCUE 35 crossing 4R with LYRA 509 on final, held short with 38 s to spare
    Chaos : ORION 1204 declares MAYDAY : minimum fuel, 22 min remaining
    Rescue : Plans A, B, C proposed
    Referee : Plan A flown in BlueSky : 2.1 nm separation, rejected
    Futures : B holds 8 of 9 : C holds 9 of 9 with 2 diversions
    Decision : Recommendation, confidence 0.91 : the controller decides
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
    P4["Uncertainty shown<br/>8 of 9 is more honest than 'safe'"]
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

**Skyfork v5** · 4:59 · 1080p (720p preview) · narration with burned-in captions, dramatised radio calls and an original score.

| Time (approx.) | Scene | What you see |
|---|---|---|
| 0:00–0:25 | **News cold open** | Fall 2026 in the headlines: weather, delays, equipment, aging system, runway safety (credited broadcast excerpts) |
| 0:25–1:20 | **The problem** | 74% of delays from weather; 4 h 39 m nationwide ground stop; 7,000+ flights delayed in a day; LaGuardia: *"A landing jet. A fire truck crossing. Both pilots were killed."* Then: *"They stack up."* |
| 1:20–1:35 | **The turn** | *"What if you could see the next crisis before it happens?"* over a storm cell |
| 1:35–2:00 | **Skyfork** | Title: *See every future · Prove every plan · Choose the safe one*; the airport and one shared picture |
| 2:00–2:18 | **Weather agent** | 58 dBZ core, tops FL380, 25 kt; reaches final 4R in 14 min |
| 2:18–2:28 | **Traffic agent** | LIBBY hold with fuel per aircraft |
| 2:28–2:43 | **Surface agent** | 4L closed; RESCUE 35 crossing 4R with LYRA 509 on final; held short with 38 s to spare |
| 2:43–3:00 | **Chaos agent** | Candidate crises with likelihoods; ORION 1204 MAYDAY, 22 min of fuel |
| 3:00–3:08 | **Rescue agents** | Plans A, B and C |
| 3:08–3:28 | **Physics referee** | Plan A replayed at 40×: 4.8 → 2.1 nm; rejected |
| 3:28–3:48 | **Parallel futures** | Nine storm futures: B 8/9, C 9/9; trade-off table |
| 3:48–3:58 | **Recommendation** | Four steps, confidence 0.91; *"The controller decides."* |
| 3:58–4:18 | **Training mode** | Trainee #07 clears NOVA 412; debrief 68/100; next scenario: separation in weather |
| 4:18–4:33 | **Under the hood** | *"Gemini agents propose. BlueSky decides."* |
| 4:33–4:59 | **Close** | *"Storms will keep coming. Equipment will keep aging. See it early. Practice it often."* Skyfork · See every future. Then fly the safe one. |

**How it was made:** everything is code. A web page draws each frame as a function of time (three.js for the 3D world, HTML canvas for the interface), a headless browser captures 30 frames a second, and ffmpeg joins them with narration (Kokoro TTS, checked with Whisper) and an original score. Only the news excerpts were not generated.

---

## What is real and what is demo

| Real and sourced | Illustrative (prototype scenario) |
|---|---|
| The live run in [`prototype/`](prototype/): Gemini plans flown and scored in BlueSky |  |
| The facts in [The problem](#the-problem) | The Newark storm scenario |
| The news excerpts (short and credited) | All callsigns (NOVA 412, SKY 214, KESTREL 88, VEGA 31, ORION 1204, LYRA 509, RESCUE 35) |
| BlueSky, OpenSky, NOAA and Gemini as real tools and data sources | The LIBBY hold and the 14-minute projection |
| | Plan A 2.1 nm · Plan B 3.7 nm, 8/9 · Plan C 5.1 nm, 9/9 |
| | The chaos likelihoods, the recommendation and its 0.91 confidence |
| | Trainee #07 and the 68/100 debrief |
| | The 3D airport (stylised) and the radio voices (synthetic) |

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
