"""Physics referee: fly a plan in BlueSky (open-source ATM simulator, TU Delft) and measure what happens.

Each plan is a list of per-aircraft instructions (see agents.Plan). The referee builds the traffic in BlueSky,
flies the holding pattern, releases aircraft as the plan says, steps the simulation, and records:
  - minimum separation between any two airborne aircraft that are within 1,000 ft vertically
  - seconds any aircraft spends inside the storm cell
  - fuel left for every aircraft (landed, diverted or still airborne)
A plan passes only if separation >= 3 nm, no storm penetration, and every aircraft keeps its fuel reserve.
"""
import math
from dataclasses import dataclass, field

NM_PER_DEG = 60.0
_BS = None


def _bs():
    """Start BlueSky once, headless (no GUI, no network)."""
    global _BS
    if _BS is None:
        import bluesky as bs
        bs.init(mode='sim', detached=True)
        _BS = bs
    return _BS


def dist_nm(lat1, lon1, lat2, lon2):
    dlat = (lat2 - lat1) * NM_PER_DEG
    dlon = (lon2 - lon1) * NM_PER_DEG * math.cos(math.radians((lat1 + lat2) / 2))
    return math.hypot(dlat, dlon)


def offset(lat, lon, bearing_deg, d_nm):
    b = math.radians(bearing_deg)
    return (lat + d_nm * math.cos(b) / NM_PER_DEG,
            lon + d_nm * math.sin(b) / (NM_PER_DEG * math.cos(math.radians(lat))))


@dataclass
class Future:
    """One version of the storm: shifted (nm east/north), faster or slower, bigger or smaller."""
    label: str = 'Base forecast'
    shift_e_nm: float = 0.0
    shift_n_nm: float = 0.0
    speed_k: float = 1.0
    radius_k: float = 1.0


FUTURES = [
    Future('Base forecast'),
    Future('Cell 20% faster', speed_k=1.2),
    Future('Cell 25% slower', speed_k=0.75),
    Future('Stronger, 20% wider', radius_k=1.2),
    Future('Shifted 2 nm north', shift_n_nm=2.0),
    Future('Shifted 2 nm south', shift_n_nm=-2.0),
    Future('Faster and shifted east', speed_k=1.25, shift_e_nm=2.0),
    Future('Weakening, 20% smaller', radius_k=0.8),
    Future('Slower and shifted north', speed_k=0.8, shift_n_nm=1.5),
]


@dataclass
class Result:
    plan: str
    future: str
    min_sep_nm: float = 99.0
    min_sep_pair: tuple = ()
    min_sep_t_min: float = 0.0
    storm_seconds: dict = field(default_factory=dict)
    fuel_left_min: dict = field(default_factory=dict)
    landed: dict = field(default_factory=dict)
    diverted: list = field(default_factory=list)
    reasons: list = field(default_factory=list)
    tracks: dict = field(default_factory=dict)

    @property
    def passed(self):
        return not self.reasons

    def summary(self):
        return dict(plan=self.plan, future=self.future, passed=self.passed, min_sep_nm=round(self.min_sep_nm, 2),
                    min_sep_pair=list(self.min_sep_pair), min_sep_t_min=round(self.min_sep_t_min, 1),
                    storm_seconds={k: round(v) for k, v in self.storm_seconds.items() if v > 0},
                    fuel_left_min={k: round(v, 1) for k, v in self.fuel_left_min.items()},
                    landed_t_min={k: round(v, 1) for k, v in self.landed.items()}, diverted=self.diverted,
                    reasons=self.reasons)


def fly(sc, plan, future=Future(), dt=0.5, keep_tracks=False):
    """Fly one plan under one storm future. Returns a Result."""
    bs = _bs()
    stack = bs.stack.stack
    stack('RESET'); bs.sim.step()
    stack(f'DT {dt}'); bs.sim.step()
    rw, fix, st, mn = sc['runway'], sc['hold_fix'], sc['storm'], sc['minima']
    thr, faf = rw['threshold'], rw['faf']
    short = offset(thr[0], thr[1], (rw['heading'] + 180) % 360, 2.5)          # 2.5 nm short final, 900 ft
    east_join = offset(thr[0], thr[1], (rw['heading'] + 120) % 360, 4.0)      # base-leg point east of the final
    res = Result(plan=plan['name'], future=future.label)
    by_cs = {a['callsign']: a for a in sc['aircraft']}
    instr = {i['callsign']: i for i in plan['instructions'] if i['callsign'] in by_cs}
    # create the stack at the hold fix, spread along the inbound leg
    for k, a in enumerate(sc['aircraft']):
        lat, lon = offset(fix['lat'], fix['lon'], fix['inbound_heading'] + 180, 1.0 + 0.8 * k)
        stack(f"CRE {a['callsign']} {a['type']} {lat:.5f} {lon:.5f} {fix['inbound_heading']} {a['alt_ft']} {a['speed_kt']}")
    bs.sim.step()
    state = {cs: 'HOLD' for cs in by_cs}
    leg_t = {cs: 0.0 for cs in by_cs}
    leg_dir = {cs: 0 for cs in by_cs}
    res.storm_seconds = {cs: 0.0 for cs in by_cs}
    T = sc.get('sim_minutes', 25) * 60
    t = 0.0
    sample = 0.0
    # storm motion under this future
    s_speed = st['speed_kt'] * future.speed_k
    s_lat0, s_lon0 = offset(*offset(st['center'][0], st['center'][1], 90, future.shift_e_nm), 0, future.shift_n_nm)
    s_rad = st['radius_nm'] * future.radius_k
    def released(cs):
        i = instr.get(cs)
        return i is not None and i['action'] != 'HOLD' and t >= 60 * float(i.get('release_min') or 0)
    def route_to_final(cs, via):
        if via == 'SHORT':
            stack(f"ADDWPT {cs} {east_join[0]:.5f} {east_join[1]:.5f} 2500 190")
            stack(f"ADDWPT {cs} {short[0]:.5f} {short[1]:.5f} 900 160")
        else:
            stack(f"ADDWPT {cs} {faf[0]:.5f} {faf[1]:.5f} {rw['faf_alt_ft']} 180")
        stack(f"ADDWPT {cs} {thr[0]:.5f} {thr[1]:.5f} 50 140")
        stack(f"LNAV {cs} ON"); stack(f"VNAV {cs} ON")
    while t < T:
        for cs in list(state):
            i, s = instr.get(cs), state[cs]
            if s == 'HOLD':
                if released(cs):
                    act = i['action']
                    if act == 'LAND':
                        route_to_final(cs, i.get('join') or 'FAF'); state[cs] = 'FINAL'
                    elif act == 'VECTOR_THEN_LAND':
                        stack(f"HDG {cs} {int(i.get('heading_deg') or 160)}"); stack(f"ALT {cs} {int(i.get('altitude_ft') or 4000)}")
                        state[cs] = 'VECTOR'; leg_t[cs] = t
                    elif act == 'DIVERT':
                        d = sc['divert']; stack(f"ADDWPT {cs} {d['lat']:.4f} {d['lon']:.4f} {int(i.get('altitude_ft') or 10000)} 250"); stack(f"LNAV {cs} ON"); stack(f"VNAV {cs} ON")
                        state[cs] = 'DIVERT'
                elif t - leg_t[cs] >= 60:          # racetrack: 1-minute legs, turn 180
                    leg_dir[cs] ^= 1; leg_t[cs] = t
                    stack(f"HDG {cs} {(fix['inbound_heading'] + 180 * leg_dir[cs]) % 360}")
            elif s == 'VECTOR' and t - leg_t[cs] >= 60 * float(i.get('vector_min') or 4):
                route_to_final(cs, i.get('join') or 'SHORT'); state[cs] = 'FINAL'
        bs.sim.step(); t = bs.sim.simt
        if t - sample < 5:
            continue
        sample = t
        tr = bs.traf
        idx = {tr.id[k]: k for k in range(tr.ntraf)}
        # storm centre now
        s_lat, s_lon = offset(s_lat0, s_lon0, st['moving_to_deg'], s_speed * t / 3600)
        for cs, k in list(idx.items()):
            lat, lon, alt_ft = tr.lat[k], tr.lon[k], tr.alt[k] / 0.3048
            if keep_tracks: res.tracks.setdefault(cs, []).append((round(t), round(lat, 5), round(lon, 5), round(alt_ft)))
            if dist_nm(lat, lon, s_lat, s_lon) < s_rad and alt_ft < st['tops_ft']:
                res.storm_seconds[cs] += 5
            if state[cs] == 'FINAL' and dist_nm(lat, lon, *thr) < 0.8 and alt_ft < 800:
                res.landed[cs] = t / 60; state[cs] = 'LANDED'; stack(f'DEL {cs}')
            if state[cs] == 'DIVERT' and dist_nm(lat, lon, sc['airport']['lat'], sc['airport']['lon']) > 30:
                d = sc['divert']; rest = dist_nm(lat, lon, d['lat'], d['lon']) / 250 * 60
                res.diverted.append(cs); res.fuel_left_min[cs] = by_cs[cs]['fuel_min'] - t / 60 - rest
                state[cs] = 'GONE'; stack(f'DEL {cs}')
        # pairwise separation (airborne, within 1,000 ft vertically)
        live = [(cs, k) for cs, k in idx.items() if state[cs] not in ('LANDED', 'GONE')]
        for a in range(len(live)):
            for b in range(a + 1, len(live)):
                (ca, ka), (cb, kb) = live[a], live[b]
                if abs(tr.alt[ka] - tr.alt[kb]) / 0.3048 >= mn['vertical_ft'] - 50:   # 1,000 ft stack spacing counts as separated
                    continue
                d = dist_nm(tr.lat[ka], tr.lon[ka], tr.lat[kb], tr.lon[kb])
                if d < res.min_sep_nm:
                    res.min_sep_nm, res.min_sep_pair, res.min_sep_t_min = d, (ca, cb), t / 60
        if all(v in ('LANDED', 'GONE') for v in state.values()):
            break
    for cs, a in by_cs.items():
        if cs in res.landed: res.fuel_left_min[cs] = a['fuel_min'] - res.landed[cs]
        elif cs not in res.fuel_left_min: res.fuel_left_min[cs] = a['fuel_min'] - t / 60
    if res.min_sep_nm < mn['horizontal_nm']:
        res.reasons.append(f"separation {res.min_sep_nm:.1f} nm < {mn['horizontal_nm']:.0f} nm ({' / '.join(res.min_sep_pair)} at T+{res.min_sep_t_min:.0f} min)")
    inside = {k: v for k, v in res.storm_seconds.items() if v > 0}
    if inside:
        res.reasons.append('flies through the storm cell: ' + ', '.join(f'{k} {v:.0f}s' for k, v in inside.items()))
    low = {k: v for k, v in res.fuel_left_min.items() if v < mn['fuel_reserve_min']}
    if low:
        res.reasons.append('below fuel reserve: ' + ', '.join(f'{k} {v:.0f} min' for k, v in low.items()))
    return res
