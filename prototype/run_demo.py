"""SKYFORK prototype, end to end:

  weather agent (code)  ->  chaos agent (Gemini)  ->  3 rescue agents (Gemini)  ->  BlueSky referee
  ->  9 storm futures per surviving plan (BlueSky)  ->  explainer (Gemini)  ->  advice for the controller

Run:   python run_demo.py            (needs GEMINI_API_KEY in .env)
       python run_demo.py --offline  (no key: canned sample plans, clearly labelled; tests the pipeline only)
"""
import argparse, json, os, sys, time, math
from pathlib import Path
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
try:
    from dotenv import load_dotenv; load_dotenv(HERE / '.env')
except ImportError:
    pass
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box
from skyfork import agents
from skyfork.referee import fly, FUTURES, dist_nm, offset

con = Console(width=110)


def weather_agent(sc):
    st, rw = sc['storm'], sc['runway']
    def edge_eta(pt):
        # minutes until the cell edge reaches a point, projecting the track forward minute by minute
        for m in range(0, 121):
            lat, lon = offset(st['center'][0], st['center'][1], st['moving_to_deg'], st['speed_kt'] * m / 60)
            if dist_nm(lat, lon, *pt) <= st['radius_nm']:
                return m
        return None
    faf, thr = edge_eta(rw['faf']), edge_eta(rw['threshold'])
    s = []
    if faf is not None: s.append(f'Projected: the cell edge reaches the 5 nm final approach fix in about {faf} minutes')
    if thr is not None: s.append(f'and the runway threshold in about {thr} minutes')
    return ' '.join(s) + '.', faf, thr


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--offline', action='store_true', help='no Gemini calls; canned sample plans')
    ap.add_argument('--no-futures', action='store_true')
    ap.add_argument('--plot', action='store_true', help='save a PNG of the recommended plan\'s tracks')
    a = ap.parse_args()
    sc = json.load(open(HERE / 'scenario.json'))
    t_start = time.time()
    con.rule('[bold cyan]SKYFORK[/] · live prototype run · KEWR · ' + ('[yellow]OFFLINE SAMPLE PLANS[/]' if a.offline else f'[green]Gemini: {agents.MODEL}[/]'))
    con.print(f"[dim]Scenario:[/] {sc['name']}  ·  [dim]referee:[/] BlueSky (TU Delft), OpenAP aircraft performance\n")

    # 1. weather agent
    wtxt, faf_eta, thr_eta = weather_agent(sc)
    con.print(Panel(f"Cell {sc['storm']['max_dbz']} dBZ · tops {sc['storm']['tops_ft']:,} ft · moving {sc['storm']['moving_to_deg']}° at {sc['storm']['speed_kt']} kt\n{wtxt}",
                    title='[green]WEATHER AGENT[/]', border_style='green', box=box.ROUNDED))

    # 2. chaos agent
    if a.offline:
        crisis = sc['chaos_candidates'][0]
        con.print(Panel(f'[yellow]offline:[/] using "{crisis}"', title='[red]CHAOS AGENT[/]', border_style='red'))
    else:
        with con.status('[red]Chaos agent (Gemini) is looking for the next crisis…'):
            pick = agents.chaos_agent(sc, wtxt)
        t = Table(box=box.SIMPLE, show_header=True, header_style='dim')
        t.add_column('candidate crisis'); t.add_column('likelihood', justify='right')
        for c in sorted(pick.candidates, key=lambda c: -c.likelihood):
            t.add_row(('[bold red]▶ ' if c.crisis == pick.chosen else '  ') + c.crisis, f'{c.likelihood:.2f}')
        con.print(Panel(t, title='[red]CHAOS AGENT · Gemini[/]', border_style='red'))
        crisis = pick.chosen

    # 3. rescue agents
    plans = []
    if a.offline:
        plans = agents.offline_plans()
    else:
        for letter, prio in agents.PRIORITIES:
            with con.status(f'[magenta]Rescue agent {letter} (Gemini) is writing a plan: {prio}…'):
                plans.append(agents.rescue_agent(sc, wtxt, crisis, letter, prio))
    for p in plans:
        t = Table(box=box.SIMPLE, header_style='dim'); [t.add_column(h) for h in ('flight', 'action', 'release', 'detail')]
        for i in p.instructions:
            det = ' · '.join(x for x in [f'join {i.join}' if i.join else '', f'hdg {i.heading_deg}' if i.heading_deg else '',
                                          f'{i.vector_min:g} min' if i.vector_min else '', f'{i.altitude_ft} ft' if i.altitude_ft else ''] if x)
            t.add_row(i.callsign, i.action, f'T+{i.release_min:g}', det)
        con.print(Panel(t, title=f'[magenta]{p.name}[/] · {p.priority}', subtitle=p.rationale[:100], border_style='magenta'))

    # 4. BlueSky referee, base forecast
    con.rule('[bold]PHYSICS REFEREE · BlueSky flies every plan')
    base = {}
    for p in plans:
        t0 = time.time(); r = fly(sc, p.model_dump()); base[p.name] = r
        sep = f'{r.min_sep_nm:.1f} nm' if r.min_sep_nm < 90 else 'always 1,000 ft+ vertical'
        verdict = '[bold green]PASS[/]' if r.passed else '[bold red]REJECTED[/]'
        con.print(f'  {p.name}: min separation {sep} · landed {len(r.landed)} · diverted {len(r.diverted)} · {verdict}  [dim]({time.time()-t0:.1f}s)[/]')
        for why in r.reasons: con.print(f'      [red]✗ {why}[/]')

    # 5. futures
    verified = []
    survivors = [p for p in plans if base[p.name].passed]
    if not a.no_futures:
        con.rule('[bold]PARALLEL FUTURES · each surviving plan × 9 versions of the storm')
        for p in survivors:
            marks, ok, worst = [], 0, 99
            for f in FUTURES:
                r = fly(sc, p.model_dump(), f); ok += r.passed; worst = min(worst, r.min_sep_nm)
                marks.append('[green]■[/]' if r.passed else '[red]■[/]')
            con.print(f'  {p.name}: ' + ' '.join(marks) + f'  [bold]{ok}/9[/]')
            verified.append(dict(plan=p.name, priority=p.priority, futures_passed=ok, base=base[p.name].summary(),
                                 instructions=[i.model_dump() for i in p.instructions]))
        if not survivors:
            con.print('  [red]No plan survived the base forecast.[/]')
    for p in plans:
        if not base[p.name].passed:
            verified.append(dict(plan=p.name, priority=p.priority, futures_passed=0, base=base[p.name].summary(), rejected=True))

    # 6. explainer
    con.rule('[bold green]RECOMMENDATION · advisory only, the controller decides')
    if a.offline:
        best = max(verified, key=lambda v: (v['futures_passed'], -len(v['base']['diverted'])))
        con.print(Panel(f"[yellow]offline:[/] best verified plan = {best['plan']} ({best['futures_passed']}/9 futures)", border_style='green'))
    else:
        with con.status('[green]Explainer (Gemini) is writing the advice from the verified numbers…'):
            adv = agents.explainer(sc, verified)
        body = f"[bold]{adv.headline}[/]\n" + '\n'.join(f'  {k+1}. {s}' for k, s in enumerate(adv.steps)) + f'\n[dim]{adv.why}[/]'
        con.print(Panel(body, border_style='green', title='[green]SKYFORK ADVICE[/]'))
    out = HERE / 'out'; out.mkdir(exist_ok=True)
    stamp = time.strftime('%Y%m%d-%H%M%S')
    json.dump(dict(scenario=sc['name'], model=None if a.offline else agents.MODEL, crisis=crisis, plans=[p.model_dump() for p in plans], verified=verified),
              open(out / f'run-{stamp}.json', 'w'), indent=2)
    con.print(f'\n[dim]Total {time.time()-t_start:.0f}s · saved out/run-{stamp}.json[/]')
    if a.plot and verified:
        best = max(verified, key=lambda v: v['futures_passed'])
        p = next(p for p in plans if p.name == best['plan'])
        plot(sc, p.model_dump(), out / f'tracks-{stamp}.png')


def plot(sc, plan, path):
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
    r = fly(sc, plan, keep_tracks=True)
    fig, ax = plt.subplots(figsize=(8, 8), dpi=120)
    st = sc['storm']
    for m, al in [(0, .25), (10, .15), (20, .08)]:
        lat, lon = offset(st['center'][0], st['center'][1], st['moving_to_deg'], st['speed_kt'] * m / 60)
        k = math.cos(math.radians(lat))
        ax.add_patch(plt.Circle((lon * k, lat), st['radius_nm'] / 60, color='red', alpha=al))
    for cs, tr in r.tracks.items():
        k = math.cos(math.radians(tr[0][1])); ax.plot([p[2] * k for p in tr], [p[1] for p in tr], label=cs)
    thr = sc['runway']['threshold']; k = math.cos(math.radians(thr[0])); ax.plot(thr[1] * k, thr[0], 'k^', ms=10)
    ax.set_aspect('equal'); ax.legend(); ax.set_title(f"{plan['name']} flown in BlueSky (storm at T+0/10/20 min)")
    fig.savefig(path, bbox_inches='tight'); con.print(f'[dim]saved {path}[/]')


if __name__ == '__main__':
    main()
