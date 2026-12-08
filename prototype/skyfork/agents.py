"""Gemini agents: the chaos agent picks the next crisis, three rescue agents each write a plan with a different
priority, and an explainer turns the verified results into plain language for the controller.

The agents only ever *propose*. Every plan goes to the physics referee (BlueSky) before anyone sees it.
"""
import json, os, time
from typing import List, Literal, Optional
from pydantic import BaseModel, Field

MODEL = os.environ.get('SKYFORK_MODEL', 'gemini-2.5-flash')


class Instruction(BaseModel):
    callsign: str
    action: Literal['LAND', 'VECTOR_THEN_LAND', 'DIVERT', 'HOLD']
    release_min: float = Field(description='Minutes from now when the aircraft leaves the hold (0 = now).')
    join: Optional[Literal['FAF', 'SHORT']] = Field(None, description='FAF: 5 nm final from the south-west. SHORT: 2.5 nm final joined from the east.')
    heading_deg: Optional[int] = Field(None, description='VECTOR_THEN_LAND only: heading flown after release.')
    vector_min: Optional[float] = Field(None, description='VECTOR_THEN_LAND only: minutes on that heading before turning to the final.')
    altitude_ft: Optional[int] = Field(None, description='Altitude for the vector or the diversion.')


class Plan(BaseModel):
    name: str
    priority: str
    rationale: str = Field(description='Two sentences, plain language.')
    instructions: List[Instruction]


class Crisis(BaseModel):
    crisis: str
    likelihood: float = Field(description='0..1, how plausible in the next 20 minutes')
    why: str


class ChaosPick(BaseModel):
    candidates: List[Crisis]
    chosen: str


PRIORITIES = [
    ('A', 'least total delay: land everyone as soon as possible'),
    ('B', 'fuel safety first: protect the aircraft with the least fuel, keep everyone clear of the storm'),
    ('C', 'lowest controller workload: simple, few instructions, diversions are acceptable'),
]


def _client():
    from google import genai
    key = os.environ.get('GEMINI_API_KEY') or os.environ.get('GOOGLE_API_KEY')
    if not key:
        raise RuntimeError('GEMINI_API_KEY is not set. Put it in prototype/.env (see .env.example).')
    return genai.Client(api_key=key)


def _ask(prompt, schema, temperature=0.4, retries=2):
    from google.genai import types
    client = _client()
    last = None
    for k in range(retries + 1):
        try:
            r = client.models.generate_content(
                model=MODEL, contents=prompt,
                config=types.GenerateContentConfig(response_mime_type='application/json', response_schema=schema, temperature=temperature))
            if r.parsed is not None:
                return r.parsed
            return schema.model_validate(json.loads(r.text))
        except Exception as e:     # rate limits / transient errors: wait and retry
            last = e; time.sleep(4 * (k + 1))
    raise last


def situation(sc, weather):
    a = '\n'.join(f"- {x['callsign']} ({x['type']}), holding at {x['alt_ft']} ft, {x['fuel_min']} min of fuel" for x in sc['aircraft'])
    return f"""You are part of SKYFORK, an advisory tool for air traffic controllers at Newark (KEWR). It never transmits; a human decides.
Arrivals land on runway {sc['runway']['name']} (final approach course {sc['runway']['heading']} degrees, from the south-west).
Five arrivals are holding at the {sc['hold_fix']['name']} fix, about 15 nm north-west of the airport:
{a}
Weather agent: a thunderstorm cell ({sc['storm']['max_dbz']} dBZ, tops {sc['storm']['tops_ft']} ft, radius {sc['storm']['radius_nm']} nm) is
south-west of the airport, moving towards {sc['storm']['moving_to_deg']} degrees at {sc['storm']['speed_kt']} kt. {weather}
Rules: keep 3 nm or 1,000 ft between aircraft, never fly into the cell, keep {sc['minima']['fuel_reserve_min']} min of fuel reserve.
A landing from the hold takes about 5-6 minutes. Diversion airport: {sc['divert']['icao']} (Philadelphia), about 70 nm south-west."""


def chaos_agent(sc, weather):
    p = situation(sc, weather) + f"""
You are the CHAOS agent. Your job is to find the next crisis before it happens, so the team can rehearse it.
From these candidates, give each a likelihood for the next 20 minutes and choose the most dangerous plausible one:
{json.dumps(sc['chaos_candidates'])}"""
    return _ask(p, ChaosPick, temperature=0.6)


def rescue_agent(sc, weather, crisis, letter, priority):
    p = situation(sc, weather) + f"""
NEW CRISIS (injected by the chaos agent): {crisis}.
You are RESCUE agent {letter}. Your priority: {priority}.
Write one plan: an instruction for every one of the five aircraft. Actions:
- LAND: leave the hold at release_min and fly the final (join FAF = 5 nm final from the south-west, or SHORT = 2.5 nm final joined from the east).
- VECTOR_THEN_LAND: leave the hold at release_min on heading_deg at altitude_ft for vector_min minutes, then join the final (usually SHORT).
- DIVERT: leave at release_min for Philadelphia at altitude_ft.
- HOLD: stay in the hold.
Name the plan "Plan {letter}". Space releases so aircraft stay 3 nm apart."""
    plan = _ask(p, Plan, temperature=0.5)
    plan.name = f'Plan {letter}'; plan.priority = priority
    return plan


class Advice(BaseModel):
    headline: str
    steps: List[str]
    why: str


def explainer(sc, verified):
    p = f"""You are SKYFORK's explainer. A physics simulator (BlueSky) flew each plan across nine versions of the storm.
Verified results (JSON): {json.dumps(verified)}
Write the advice for the controller: a one-line headline, 3-4 short imperative steps from the best plan, and one sentence on why,
citing the measured numbers. If no plan passed, say so and recommend holding plus a fresh plan. Do not invent numbers."""
    return _ask(p, Advice, temperature=0.2)


# ---- offline fallback (no API key): clearly labelled canned plans, for testing the pipeline only
def offline_plans():
    I = Instruction
    return [
        Plan(name='Plan A', priority=PRIORITIES[0][1], rationale='[OFFLINE SAMPLE] Release everyone 1 minute apart via the 5 nm final.',
             instructions=[I(callsign=c, action='LAND', release_min=m, join='FAF') for c, m in [('ORION1204', 0), ('SKY214', 1), ('NOVA412', 2), ('KESTREL88', 3), ('VEGA31', 4)]]),
        Plan(name='Plan B', priority=PRIORITIES[1][1], rationale='[OFFLINE SAMPLE] ORION first, then vectors east to a short final; VEGA holds.',
             instructions=[I(callsign='ORION1204', action='LAND', release_min=0, join='FAF'), I(callsign='SKY214', action='LAND', release_min=2.5, join='FAF'),
                           I(callsign='NOVA412', action='VECTOR_THEN_LAND', release_min=4, heading_deg=100, vector_min=4, altitude_ft=5000, join='SHORT'),
                           I(callsign='KESTREL88', action='HOLD', release_min=0), I(callsign='VEGA31', action='HOLD', release_min=0)]),
        Plan(name='Plan C', priority=PRIORITIES[2][1], rationale='[OFFLINE SAMPLE] Land three, divert the two with the most fuel.',
             instructions=[I(callsign='ORION1204', action='LAND', release_min=0, join='FAF'), I(callsign='SKY214', action='LAND', release_min=3, join='FAF'),
                           I(callsign='NOVA412', action='LAND', release_min=6, join='FAF'), I(callsign='KESTREL88', action='DIVERT', release_min=1, altitude_ft=8000),
                           I(callsign='VEGA31', action='DIVERT', release_min=3, altitude_ft=9000)]),
    ]
