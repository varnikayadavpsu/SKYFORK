<div align="center">

# ✈️ SKYFORK

### See every future. Then fly the safe one.

**Agentic AI for air traffic control: it watches the airspace in 3D, invents the next crisis on purpose, proves every rescue plan in a physics simulator, and turns the result into plain-language advice for controllers and scored practice for trainees.**

![Stage](https://img.shields.io/badge/Nittany%20AI%20Challenge-Prototype%20Round-1E407C)
![School](https://img.shields.io/badge/Penn%20State-2026-041E42)
![Simulator](https://img.shields.io/badge/physics%20referee-BlueSky%20(TU%20Delft)-2ea44f)
![Agents](https://img.shields.io/badge/agents-Gemini-8E75B2)
![Status](https://img.shields.io/badge/status-prototype-orange)

</div>

> **The AI is the adversary and the coach, never the controller.**
> SKYFORK advises. It never transmits. A human controller makes every call.

---

## Contents

1. [TL;DR](#tldr)
2. [The problem](#the-problem)
3. [The idea](#the-idea)
4. [How it works, step by step](#how-it-works-step-by-step)
5. [System architecture](#system-architecture)
6. [The agent team](#the-agent-team)
7. [The physics referee and forked futures](#the-physics-referee-and-forked-futures)
8. [Two modes: advisory and training](#two-modes-advisory-and-training)
9. [Walkthrough: the demo scenario](#walkthrough-the-demo-scenario)
10. [The prototype video](#the-prototype-video)
11. [How the video was made](#how-the-video-was-made)
12. [What is real and what is demo](#what-is-real-and-what-is-demo)
13. [Safety principles](#safety-principles)
14. [Roadmap](#roadmap)
15. [Submission details](#submission-details)
16. [Sources](#sources)
17. [Team](#team)
18. [Credits](#credits)

---

## TL;DR

| | |
|---|---|
| **What** | A team of AI agents around one shared 3D picture of the airspace, with a physics simulator as referee |
| **Who it helps** | Air traffic controllers (live advice) and controller trainees (realistic, scored practice) |
| **Core trick** | Agents *propose* rescue plans; a physics simulator *decides* which ones are actually safe, across many possible futures |
| **Key promise** | No plan reaches a human unless it survived the physics. And SKYFORK never talks to a pilot. |
| **Competition** | Nittany AI Challenge (Penn State), prototype round |
| **Deliverable** | A 5-minute video plus documentation |

---

## The problem

U.S. airspace crises rarely arrive one at a time. Storms, failing equipment, closed runways and vehicles in the wrong place **stack up**, and controllers get seconds to untangle them with decades-old tools.

| Fact | Detail | Source |
|---|---|---|
| 🌩️ **Weather causes ~¾ of system-impacting delays** | 74.26% of delays over 15 min, June 2017 to May 2023 (OPSNET) | FAA, Weather Delay FAQ |
| 🛫 **7,000+ flights delayed in one day** | Sun Nov 29, 2026, post-Thanksgiving storms + record crowds: 7,803 delays | AirlineGeeks |
| 🛑 **Nationwide ground stop, 4 h 39 m** | Nov 13, 2026: all departures held 3:36 to 8:15 p.m. ET after a telecom upgrade failed | Fast Company; NPR / KUOW |
| 🚒 **LaGuardia runway collision** | Mar 22, 2026: Air Canada Express 8646 (CRJ-900) struck an airport fire truck crossing runway 4; both pilots were killed | NTSB DCA26MA161 |

Other context from earlier research:

- **Controller shortage:** a target of 12,563 certified controllers, with about 11,000 working.
- **Training is hard:** only about 2% of applicants complete it.
- **Equipment fragility:** the April 28, 2025 Newark radar/comms outage (~90 s).
- **The stakes:** the January 29, 2025 midair collision near DCA (67 killed).

```mermaid
flowchart LR
    W[🌩️ Storm cell<br/>on final approach] --> S((Controller<br/>has seconds))
    R[🚧 Runway<br/>closure] --> S
    V[🚒 Vehicle crossing<br/>active runway] --> S
    F[⛽ Low-fuel<br/>aircraft in stack] --> S
    E[📡 Equipment<br/>failure] --> S
    S --> X[⚠️ Decisions made<br/>under stacked pressure<br/>with decades-old tools]

    style S fill:#7a1f1f,color:#fff,stroke:#ff6b6b
    style X fill:#3b1010,color:#fff,stroke:#ff6b6b
```

**The gap:** today's tools show controllers *what is happening now*. They don't show *what could happen next*, and they don't prove that a fix will actually work before someone commits to it. Trainees, meanwhile, rarely get to practise these stacked crises before they meet one for real.

---

## The idea

SKYFORK asks one question: **what if you could see the next crisis before it happens?**

It does three things that today's tools don't:

1. **Imagines trouble on purpose.** A *chaos agent* invents the next plausible crisis (with a likelihood, so scenarios stay realistic) instead of waiting for it.
2. **Proves every fix.** Rescue plans are never trusted on an AI's word. Each one is flown in **BlueSky**, an open-source air traffic simulator, and checked for separation, fuel and runway use.
3. **Tests against many futures.** Surviving plans are replayed across **9 variations** of the weather (faster, slower, stronger, shifted north or south), so the trade-offs are visible *before* anyone chooses.

The same engine serves two audiences:

```mermaid
flowchart LR
    CORE["SKYFORK core<br/>3D picture + agents + physics referee"]
    CORE --> ADV["🎧 Advisory mode<br/>live, for controllers<br/>plain-language recommendations"]
    CORE --> TRN["🎓 Training mode<br/>replayed crises, for trainees<br/>scored, adaptive practice"]

    style CORE fill:#0b3d5c,color:#fff,stroke:#4fc3f7
    style ADV fill:#12352a,color:#fff,stroke:#66bb6a
    style TRN fill:#3a2a0b,color:#fff,stroke:#ffb74d
```

---

## How it works, step by step

```mermaid
flowchart TD
    A["1️⃣ Shared 3D picture<br/>aircraft, weather, airport surface"] --> B["2️⃣ Specialist agents watch<br/>weather · traffic · surface"]
    B --> C["3️⃣ Chaos agent invents<br/>the next plausible crisis"]
    C --> D["4️⃣ Rescue agents propose plans<br/>A: least delay · B: fuel safety · C: lowest workload"]
    D --> E{"5️⃣ Physics referee<br/>BlueSky flies each plan"}
    E -- "breaks separation,<br/>fuel or runway rules" --> REJ["❌ Rejected"]
    E -- "passes" --> F["6️⃣ Forked futures<br/>replay across 9 storm variations"]
    F --> G["7️⃣ Recommendation<br/>plain-language steps, numbers one tap away"]
    G --> H["👤 Controller decides"]
    G --> T["🎓 Trainee is scored<br/>against the verified best"]

    style E fill:#5c3d0b,color:#fff,stroke:#ffb74d
    style REJ fill:#5c0b0b,color:#fff,stroke:#ff6b6b
    style H fill:#12352a,color:#fff,stroke:#66bb6a
```

### 1. Shared 3D picture

Live aircraft positions and weather are rebuilt as a 3D scene: the airport surface, aircraft at their real altitudes, and storms as radar-reflectivity volumes. A classic 2D radar scope stays alongside, so controllers keep the view they already trust.

Storm colour key:

| Colour | Meaning |
|---|---|
| 🟩 Green | Light rain |
| 🟨 Yellow | Heavy rain |
| 🟥 Red | A core no pilot flies through |

### 2. Specialist agents

Each agent watches one part of the problem (details in [The agent team](#the-agent-team)).

### 3. Physics referee

Every plan is flown in BlueSky and checked against hard numbers. In the demo, Plan A comes out at **2.1 nm** of separation, below the **3 nm** minimum, and is rejected automatically.

### 4. Forked futures

Each surviving plan is replayed across 9 storm variations. In the demo, **Plan B passes 8 of 9**; **Plan C passes 9 of 9 but costs two diversions**. The controller sees the trade-off, not just a single answer.

### 5. Recommendation

Plain-language steps, with the supporting numbers one tap away. For example:

> 1. Hold the fire truck short of 4R.
> 2. Land the fuel emergency first.
> 3. Vector the holding stack south of the cell.
> 4. Resume sequence by time.

### 6. Trainee mode

The same crisis, live in 3D with radio and clock. The trainee's clearances are flown in the same simulator, scored against the verified best plan, and the **next scenario is generated to target their weakest skill**.

---

## System architecture

Three live inputs build one shared 3D picture. Gemini agents propose; BlueSky decides; only plans that survive the physics reach a controller or a trainee.

```mermaid
flowchart LR
    subgraph IN["📥 Live inputs"]
        ADSB["ADS-B traffic<br/>(OpenSky Network API)"]
        NOAA["Weather radar + forecasts<br/>(NOAA aviationweather.gov)"]
        AIRPORT["Airport surface<br/>runways · vehicles · closures"]
    end

    PIC["🗺️ Shared 3D picture<br/>of the airspace"]

    subgraph AG["🤖 Gemini agents (propose)"]
        WX["Weather agent"]
        TR["Traffic agent"]
        SU["Surface agent"]
        CH["Chaos agent"]
        RS["Rescue agents ×3"]
    end

    subgraph REF["⚖️ Physics referee (decides)"]
        BS["BlueSky simulator<br/>separation · fuel · runway use"]
        FF["Forked futures<br/>9 storm variations"]
    end

    subgraph OUT["📤 Outputs"]
        ADV["🎧 Advisory card<br/>for the controller"]
        SCORE["🎓 Trainee score<br/>+ debrief"]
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
    FF --> SCORE
    SCORE -. "weakest skills" .-> CH

    style PIC fill:#0b3d5c,color:#fff,stroke:#4fc3f7
    style REF fill:#2a1f05,color:#fff,stroke:#ffb74d
    style OUT fill:#0d2a1f,color:#fff,stroke:#66bb6a
```

The dotted loop is the adaptive part: a trainee's weak skills feed the chaos agent, which generates the next scenario aimed at exactly that weakness.

> **Prototype note:** in this round the agents are Gemini prompts, and the scenario shown in the video is scripted to demonstrate the flow end to end.

### Data sources and tools

| Layer | Tool / data | Role |
|---|---|---|
| Traffic | [OpenSky Network REST API](https://openskynetwork.github.io/opensky-api/rest.html) | ADS-B aircraft positions, altitudes, speeds |
| Weather | [NOAA aviationweather.gov Data API](https://aviationweather.gov/data/api/) | Radar, forecasts, storm tops and motion |
| Reasoning | Google Gemini | Specialist, chaos and rescue agents |
| Physics | [BlueSky](https://github.com/TUDelft-CNS-ATM/bluesky) (TU Delft) | Open-source ATM simulator that flies and checks every plan |

---

## The agent team

| Agent | Watches | Example output |
|---|---|---|
| 🌩️ **Weather** | Radar and forecasts; builds the storm in 3D | "Cell on final approach 4R in 14 min, tops FL380, moving 25 kt" |
| 🛩️ **Traffic** | Every aircraft in the holding stack | Altitude, speed, fuel, and how long each can afford to wait |
| 🚧 **Surface** | Runways and ground vehicles | "Fire truck crossing 4R, jet on short final, conflict in 38 s" |
| 🎲 **Chaos** | All of the above | Invents the next plausible crisis, e.g. a fuel emergency at the bottom of the stack as the storm arrives, with a likelihood |
| 🛟 **Rescue ×3** | The crisis | Three plans, each with a different priority |

The three rescue agents deliberately disagree, so the controller sees real options:

| Plan | Priority | Demo idea |
|---|---|---|
| **A** | Least delay | Sequence by time |
| **B** | Fuel safety | Vector around the cell |
| **C** | Lowest controller workload | Divert two flights |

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
    W-->>C: cell on final 4R in 14 min
    P->>T: holding stack state
    T-->>C: fuel + wait budget per aircraft
    P->>S: runway + vehicle positions
    S-->>C: 4L closed, truck crossing 4R
    C->>R: "Mayday fuel at bottom of stack as storm arrives"
    R->>B: Plans A, B, C
    B-->>R: A rejected: 2.1 nm, below 3 nm min
    B->>B: replay B and C across 9 futures
    B-->>H: B 8/9 · C 9/9 (2 diversions)
    H->>H: decides and transmits
    Note over H: SKYFORK never transmits
```

---

## The physics referee and forked futures

Large language models are good at proposing ideas and bad at guaranteeing physics. SKYFORK separates the two jobs: **the AI proposes, the simulator disposes.**

```mermaid
flowchart LR
    A["Plan A<br/>least delay"] --> BS{"BlueSky"}
    B["Plan B<br/>fuel safety"] --> BS
    C["Plan C<br/>low workload"] --> BS
    BS -->|"2.1 nm, below 3 nm min"| AX["❌ A rejected"]
    BS -->|"3.7 nm ✔"| BF["B → 9 futures"]
    BS -->|"5.1 nm ✔"| CF["C → 9 futures"]
    BF --> BR["8 / 9 pass"]
    CF --> CR["9 / 9 pass<br/>costs 2 diversions"]

    style AX fill:#5c0b0b,color:#fff
    style BR fill:#5c4a0b,color:#fff
    style CR fill:#0d3a1f,color:#fff
```

**The nine futures** vary the storm so a plan that only works in the "expected" case is exposed:

| | Shifted north | On forecast | Shifted south |
|---|---|---|---|
| **Slower / weaker** | future 1 | future 2 | future 3 |
| **As forecast** | future 4 | future 5 | future 6 |
| **Faster / stronger** | future 7 | future 8 | future 9 |

In the video this is a 3×3 grid of 3D tiles, each coloured green/amber (pass) or red (fail).

**Why this matters:** Plan B is the better everyday choice (fewer diversions) but fails in one future. Plan C never fails but costs more. SKYFORK doesn't hide that trade-off; it puts it in front of the human who owns the decision.

---

## Two modes: advisory and training

| | 🎧 Advisory mode | 🎓 Training mode |
|---|---|---|
| **User** | Certified controller | Trainee |
| **Data** | Live traffic and weather | Replayed or generated crises |
| **Output** | Plain-language recommendation card | Score + debrief + next scenario |
| **Who acts** | The controller decides and transmits | The trainee issues clearances |
| **What the simulator does** | Verifies the AI's plans | Flies the trainee's clearances and compares them to the verified best |

### The training loop

```mermaid
flowchart LR
    S["🎬 Scenario<br/>live 3D, radio, clock"] --> I["🗣️ Trainee issues<br/>clearances"]
    I --> F["✈️ BlueSky flies<br/>the clearances"]
    F --> SC["📊 Scored vs verified best<br/>separation · delay · fuel · reaction time"]
    SC --> D["📝 Debrief<br/>e.g. 68 / 100"]
    D --> WK["🎯 Weakest skill found"]
    WK --> CH["🎲 Chaos agent builds<br/>the next scenario"]
    CH --> S

    style SC fill:#3a2a0b,color:#fff,stroke:#ffb74d
    style CH fill:#3b1040,color:#fff,stroke:#ce93d8
```

With only ~2% of applicants completing controller training, practice that adapts to each trainee's weak spots is where SKYFORK can help soonest, with no live-operations risk at all.

---

## Walkthrough: the demo scenario

*An illustrative Newark (EWR) crisis used in the prototype video.*

```mermaid
timeline
    title One stacked crisis at Newark
    Weather : Storm cell tracking onto final 4R : arrival in ~14 min, tops FL380, 25 kt
    Traffic : Five aircraft in a holding stack : 1,000 ft apart, fuel tracked per aircraft
    Surface : Runway 4L closes : fire truck crossing 4R with a jet on short final, flagged 38 s out, truck HELD
    Chaos : ORION 1204 declares a fuel MAYDAY : at the bottom of the stack as the storm arrives
    Rescue : Plans A, B, C proposed
    Referee : Plan A flown in BlueSky : 2.1 nm separation, REJECTED
    Futures : B passes 8 of 9 : C passes 9 of 9 with 2 diversions
    Decision : Plan B with ORION priority route : the controller decides
```

---

## The prototype video

**SKYFORK v3.1** · 4:50 · 1080p30 · about 730 words of narration with burned-in captions, dramatised radio calls and an original score.

| Time | Scene | What you see |
|---|---|---|
| 0:00–0:26 | **News cold open** | Six quick cuts from real broadcasts: severe weather and delays, the nationwide ground stop, the LaGuardia headline; ends on a 6-panel freeze grid |
| 0:26–1:05 | **The problem** | 3D airport under an approaching storm; stat cards; a GROUND STOP stamp; four hazard chips stacking up |
| 1:05–1:19 | **The turn** | "What if you could see the next crisis before it happens?" Camera rises into the storm; SKYFORK logo |
| 1:19–1:34 | **Newark in 3D** | Flyby past the tower and terminal; radar scope and agent sidebar slide in |
| 1:34–2:02 | **Weather agent** | Cloud scanned into nested reflectivity shells; tops line; projected track at +5/+10/+14 min |
| 2:02–2:24 | **Traffic agent** | Five aircraft on stacked racetracks with data tags; fuel table |
| 2:24–2:49 | **Surface agent** | 4L closed; low shot down 4R as the jet approaches; conflict countdown; "hold short"; HELD |
| 2:49–3:18 | **Chaos + rescue** | Mayday call; ORION 1204 turns red; three plan ribbons drawn in 3D |
| 3:18–3:32 | **Physics referee** | Two aircraft converge; separation meter falls to 2.1 nm; REJECTED |
| 3:32–3:51 | **Parallel futures** | 3×3 grid of 3D tiles; B 8/9, C 9/9 |
| 3:51–4:06 | **Recommendation** | Plan B with the ORION priority route; four-step card; the controller decides |
| 4:06–4:30 | **Trainee mode** | Typed clearance, debrief card (68/100), next scenario |
| 4:30–4:44 | **Under the hood** | ADS-B + NOAA → Gemini agents → BlueSky → advisory / scoring |
| 4:44–4:50 | **Close** | "See it early. Practice it often." SKYFORK · tagline · Nittany AI Challenge |

Video package: `SKYFORK v3.1.mp4`, `subtitles_en.srt`, `poster.jpg`, `FACTS.md` (every on-screen fact with its link).

---

## How the video was made

Everything is code. A web page draws each frame as a pure function of time, a headless browser screenshots it 30 times a second, and ffmpeg encodes the frames and joins them with the audio. Nothing was hand-animated or downloaded except the news clips.

```mermaid
flowchart LR
    SC["script.json<br/>narration"] --> PL["tools/plan.py"]
    PL --> TL["timeline.json"]
    TL --> W3D["w3d.js<br/>3D world"]
    TL --> DIR["dir3d.js<br/>camera + story"]
    TL --> F3["film3.js<br/>2D overlays"]
    TL --> MIX["mix.py<br/>score + SFX"]
    W3D & DIR & F3 --> HB["Headless browser<br/>30 screenshots / s"]
    TTS["Kokoro TTS<br/>narration + radio"] --> WH["Whisper check<br/>pronunciation"]
    WH --> MIX
    HB --> FF["ffmpeg<br/>1080p30"]
    MIX --> FF
    FF --> MP4["🎬 SKYFORK v3.1.mp4"]
```

| Part | Tool | Notes |
|---|---|---|
| 3D world | three.js r170 (WebGL) | Procedural airport (runways with real markings, taxiways, terminal, tower, hangars, fire station), city, bay, aircraft, fire truck; bloom |
| Storm | three.js MarchingCubes | A 3D reflectivity field (dBZ) turned into nested see-through shells at 20/35/48/56 dBZ; cloud puffs, rain shaft, lightning |
| Camera and story | `dir3d.js` | Camera shots keyed to narration times; holding racetracks, glide slope, rollout; plan ribbons |
| Overlays | HTML canvas 2D (`film3.js`) | News montage, data tags, radar scope, agent sidebar, stat cards, captions, architecture diagram |
| Narration and radio | Kokoro TTS (offline) | Synthetic voice; radio voices band-passed with squelch |
| Speech check | Whisper (sherpa-onnx) | Every line transcribed back to catch mispronunciations ("Plan A", "ADS-B", "NOAA" were fixed this way) |
| Music and sound | Python (`mix.py`) | 110 bpm score with sampled piano, strings, glockenspiel; thunder, alarm, static; ducking under speech; −14 LUFS master |
| Rendering | headless browser + ffmpeg | 1080p30 in 5 chunks, spliced; software WebGL, ~1.5–2 s per 3D frame (~2.5 h total) |

**Editing one scene:** change its camera keys in `dir3d.js` or its overlay in `film3.js`, re-render only that time range (`?t0=&t1=`), and splice it back in. A scene takes 15–40 minutes to render.

**Bug we hit:** a NaN in the storm shader produced random black rectangles through the bloom pass. It's fixed (clamped), and a frame checker now scans every render for them.

---

## What is real and what is demo

We want judges to know exactly what is evidence and what is illustration.

| ✅ Real and sourced | 🎭 Illustrative (prototype scenario) |
|---|---|
| The four facts in the problem table | The Newark storm scenario |
| The news clips (short, credited excerpts) | All callsigns (NOVA 412, SKY 214, KESTREL 88, VEGA 31, ORION 1204, LYRA 509, RESCUE 35) |
| BlueSky, OpenSky and NOAA as real tools and data sources | The LIBBY hold and the 14-minute projection |
| | Plan A 2.1 nm · Plan B 3.7 nm, 8/9 · Plan C 5.1 nm, 9/9 |
| | The recommendation and the trainee score (68/100) |
| | The 3D airport (a stylised model, not a survey of EWR) |
| | Radio calls (synthetic voices) |

The LaGuardia controller audio and wreck close-ups were left out of the video on purpose, out of respect for the two pilots who died.

---

## Safety principles

```mermaid
flowchart TD
    P1["🔇 Never transmits<br/>advice only; humans talk to pilots"]
    P2["⚖️ Physics before trust<br/>no plan shown unless BlueSky passed it"]
    P3["🔍 Numbers one tap away<br/>every recommendation is checkable"]
    P4["🌐 Tested across futures<br/>trade-offs shown, not hidden"]
    P5["🎓 Training first<br/>the lowest-risk place to deploy"]
```

1. **Advisory only.** SKYFORK has no path to the radio. The controller owns every clearance.
2. **The AI proposes, physics decides.** Separation, fuel and runway checks are done by a simulator, not by a language model.
3. **Transparent.** Plain-language steps, with the numbers behind them one tap away.
4. **Honest about uncertainty.** Showing 8/9 vs 9/9 is more useful than a single confident answer.
5. **Training as the first deployment.** Trainee mode delivers value with zero live-operations risk.

---

## Roadmap

Each idea fits the existing *agents + referee* design without changing the core. None are built yet.

```mermaid
mindmap
  root((SKYFORK<br/>next))
    New agents
      Equipment-failure agent
        lost radar, comms or NOTAM feeds
        rehearse handoffs and ground stops
      Winter ops
        de-icing queues
        braking-action reports
        runway snow removal
      Fatigue and workload model
    Scale
      Multi-airport NY metro view
        EWR, JFK, LGA share airspace
        rebalance arrival flows
    Trust
      Explainability panel
        top three factors
        counterfactual triggers
      Uncertainty band on storm track
      Hard safety guardrails
        separation and fuel minimums
    Training
      Voice in, voice out
        spoken clearances
        readback-error scoring
      After-action replays from public NTSB cases
      Instructor dashboard
        cohort heat map of weak skills
```

| Feature | What it adds |
|---|---|
| **Equipment-failure agent** | Models outages like Nov 13 and rehearses fallback procedures |
| **Voice in, voice out** | Trainees speak clearances; speech-to-text turns them into simulator commands and scores readbacks |
| **Fatigue and workload model** | Scenario difficulty and advisory pacing adapt to shift length and traffic |
| **Winter ops** | De-icing queues, braking-action reports and snow removal as new chaos inputs |
| **Multi-airport view** | One storm or closure ripples across EWR, JFK and LGA; flows rebalance across all three |
| **Explainability panel** | "Why this plan", plus the counterfactual: *if the cell speeds up past 32 kt, switch to Plan C* |
| **After-action replay** | Rebuild a public NTSB case as a training scenario, using public data only |
| **Instructor dashboard** | Cohort heat map of weak skills, scenario library, progress over time |
| **Uncertainty display** | Show the 9 futures as a band on the storm track instead of one line |
| **Safety guardrails** | Hard rules the AI can never recommend past, checked by the referee before display |

### Next prototype milestones

- [ ] A live, working loop: a real BlueSky run driven by a Gemini prompt (screen-recorded for the video)
- [ ] Pull a live OpenSky snapshot and a NOAA radar product into the 3D picture
- [ ] Separation check automated end to end for the three demo plans
- [ ] First trainee scoring rubric (separation, delay, fuel, reaction time)

---

## Submission details

| | |
|---|---|
| **Competition** | Nittany AI Challenge, Penn State |
| **Stage** | Prototype round |
| **Deliverable** | 5-minute video + documentation |
| **Due** | Friday, December 11, 2026, 5:00 p.m. ET |
| **Video** | SKYFORK v3.1 (4:50, 1080p30) |

---

## Sources

- FAA: [FAQ: Weather Delay](https://www.faa.gov/nextgen/programs/weather/faq)
- AirlineGeeks: Storms, Crowds Complicate Post-Thanksgiving Rush
- Fast Company: FAA ground stop coverage
- NPR / KUOW: FAA blames Friday's ground stop on equipment issue during telecoms upgrade
- Business Traveller: What caused the FAA shutdown in November
- NTSB DCA26MA161: Air Canada Express 8646 collides with fire truck at LaGuardia
- PBS / AP: LaGuardia collision kills pilot and copilot
- [BlueSky open ATM simulator (TU Delft)](https://github.com/TUDelft-CNS-ATM/bluesky)
- [OpenSky Network REST API](https://openskynetwork.github.io/opensky-api/rest.html)
- [NOAA aviationweather.gov Data API](https://aviationweather.gov/data/api/)

Full links for every on-screen fact are in `FACTS.md` in the video package.

---

## Team

| Name | |
|---|---|
| **Varnika Yadav** | [@varnikayadavpsu](https://github.com/varnikayadavpsu) |
| **Anant Patel** | Contributor |

Penn State · Nittany AI Challenge 2026

---

## Credits

- **News excerpts:** short, credited clips from National News Desk, BBC and Fox, used for commentary in a student competition.
- **Piano samples:** Salamander Grand Piano by Alexander Holm, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/).
- **Open-source tools:** BlueSky (TU Delft), three.js, Kokoro TTS, Whisper / sherpa-onnx, ffmpeg.
- **Data:** OpenSky Network, NOAA Aviation Weather Center.

<div align="center">

**Storms will keep coming. See it early. Practice it often.**

*SKYFORK · Nittany AI Challenge 2026*

</div>
