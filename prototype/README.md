# Skyfork prototype: a live run

This folder is the working core of Skyfork:

1. **Weather agent** (code) projects the storm cell forward and works out when it reaches the final approach.
2. **Chaos agent** (Gemini) scores possible crises and picks the most dangerous plausible one.
3. **Three rescue agents** (Gemini) each write a full plan for five holding aircraft, each with a different priority: least delay, fuel safety, lowest workload.
4. **Physics referee** ([BlueSky](https://github.com/TUDelft-CNS-ATM/bluesky), TU Delft) flies every plan with OpenAP aircraft performance. It measures separation, storm penetration and fuel. Any plan under 3 nm separation, inside the cell, or below the fuel reserve is rejected.
5. **Parallel futures**: each surviving plan is flown again across 9 versions of the storm (faster, slower, wider, shifted).
6. **Explainer** (Gemini) turns the verified numbers into advice for the controller. It is advisory only and never transmits.

The language model only ever proposes. The simulator decides.

## Run it (Windows, macOS or Linux, Python 3.10+)

```bash
cd prototype
python -m venv .venv
# Windows:  .venv\Scripts\activate      macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
copy .env.example .env        # macOS/Linux: cp .env.example .env
# open .env and paste your Gemini API key (Google AI Studio)
python run_demo.py --plot
```

A run takes about 1–2 minutes: a few Gemini calls, then about 30 BlueSky simulations. Results are saved in `out/run-*.json`, and `--plot` also saves `out/tracks-*.png`, the recommended plan as flown.

- `python run_demo.py --offline` runs without a key. It uses canned sample plans, labelled OFFLINE, and only tests the pipeline.
- The first BlueSky start builds a navigation-data cache, which takes about a minute once.
- `.env` is git-ignored. Never commit your key.

## What is real here

- Real: the Gemini calls, BlueSky's flight simulation with OpenAP performance, and every number the referee prints. Each run differs because Gemini writes new plans each time.
- Illustrative: the scenario in `scenario.json`. The callsigns are fictional, the KEWR geometry is approximate, and the storm is a moving circle standing in for live radar. Next step: feed live ADS-B (OpenSky) and NOAA radar into the same pipeline.
