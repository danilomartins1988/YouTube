"""Clara e as Patinhas - biblioteca de EXPRESSOES e MOVIMENTOS v2 (rig v2).

Regras de animacao embutidas em todas as funcoes: antecipacao (agacha/recolhe antes da acao), easing (nada linear),
arcos, sobreposicao (orelhas, cauda e cabelo seguem molas amortecidas -> chegam depois do corpo), peso (achata ao
aterrissar, estica no ar) e idle vivo (respirar, piscar, olhar).
Todas as funcoes somam rotacoes (graus, eixos da armature) num acumulador Acc (v2lib). Tempos em segundos.

Convencoes (eixos da armature, personagem olhando para -Y):
  palpebra superior: +X fecha (lid 0..1 -> 0..150 graus) | inferior: -X sobe (sorriso)
  olhos: +Z olha para a esquerda do personagem (+X), +X olha para baixo
  perna/braco apontando para baixo: -X = para a frente | corpo do cachorro: +X = abaixa o focinho"""
import math
import numpy as np

# ------------------------------------------------------------------ easing / curves
def clamp01(u):
    return 0.0 if u < 0 else (1.0 if u > 1 else u)


def ease(u):
    u = clamp01(u); return u * u * (3 - 2 * u)


def ease_out_back(u, s=1.6):
    u = clamp01(u) - 1.0; return u * u * ((s + 1) * u + s) + 1.0


def bump(u):
    u = clamp01(u); return math.sin(math.pi * u) ** 2


def seg(t, a, b):
    return clamp01((t - a) / (b - a)) if b > a else float(t >= b)


def damped(t, t0, freq=3.0, zeta=0.35):
    """Unit impulse response after t0 (for settle/overshoot), 0 before."""
    if t < t0:
        return 0.0
    x = t - t0; w = 2 * math.pi * freq
    return math.exp(-zeta * w * x) * math.sin(w * math.sqrt(max(1e-6, 1 - zeta * zeta)) * x)


def spring_track(sig, dt, freq=2.5, zeta=0.3):
    """Second-order follower of an input signal (array) -> overlapping action (ears, tail, hair lag behind the body)."""
    w = 2 * math.pi * freq; x = sig[0]; v = 0.0; out = np.empty_like(sig)
    for i, u in enumerate(sig):
        for _ in range(4):
            a = w * w * (u - x) - 2 * zeta * w * v
            v += a * dt / 4; x += v * dt / 4
        out[i] = x
    return out


# ------------------------------------------------------------------ EXPRESSIONS
# Clara: 8 expressoes do Aditivo 04 (nomes pt-BR). Campos: lid (0 aberto..1 fechado, <0 arregala), lidlo (0..1 sobe),
# brow (sobe, m), brow_in (graus; + = interno desce/franze, - = interno sobe/preocupado), brow_L/brow_R (extra so de um lado),
# mouth {forma: peso}, gaze (graus lado, graus cima), head (rot x,y,z), spark (escala do brilho)
CLARA_EXPR = {
    'neutro':       dict(lid=0.05, lidlo=0.1, brow=0.0, brow_in=0, mouth={}, gaze=(0, 0), head=(0, 0, 0)),
    'alegria':      dict(lid=0.12, lidlo=0.55, brow=0.004, brow_in=-4, mouth={'smile': 1.0, 'open': 0.25}, gaze=(0, 0), head=(-3, 6, 0)),
    'curiosidade':  dict(lid=-0.05, lidlo=0.05, brow=0.002, brow_in=0, brow_L=0.01, mouth={'O': 0.35}, gaze=(14, 4), head=(0, 14, 4)),
    'surpresa':     dict(lid=-0.22, lidlo=-0.15, brow=0.014, brow_in=-6, mouth={'O': 1.0}, gaze=(0, 3), head=(-7, 0, 0), spark=1.15),
    'carinho':      dict(lid=0.38, lidlo=0.45, brow=0.004, brow_in=-10, mouth={'smile': 0.7}, gaze=(0, -6), head=(5, -11, 0)),
    'sonolencia':   dict(lid=0.64, lidlo=0.12, brow=-0.003, brow_in=-5, mouth={'press': 0.3}, gaze=(0, -8), head=(9, 5, 0)),
    'concentracao': dict(lid=0.25, lidlo=0.25, brow=-0.006, brow_in=14, mouth={'press': 1.0}, gaze=(-6, -12), head=(7, 0, 0)),
    'encantamento': dict(lid=-0.12, lidlo=0.2, brow=0.009, brow_in=-12, mouth={'aww': 1.0}, gaze=(0, 7), head=(-5, 8, 0), spark=1.6),
    'risada':       dict(lid=0.86, lidlo=0.85, brow=0.007, brow_in=-6, mouth={'laugh': 1.0}, gaze=(0, 0), head=(-11, 4, 0)),
}

PET_EXPR = {   # dogs + cat: lids, jaw (0..1), ears (rot x forward/back, spread), head tilt
    'feliz':      dict(lid=-0.05, lidlo=0.22, jaw=0.45, ears=(-8, 0), head=(0, 6, 0)),
    'curioso':    dict(lid=-0.05, lidlo=0.0, jaw=0.0, ears=(-18, -8), head=(0, 18, 4)),
    'surpreso':   dict(lid=-0.2, lidlo=-0.1, jaw=0.7, ears=(-22, 10), head=(-6, 0, 0)),
    'carinho':    dict(lid=0.45, lidlo=0.5, jaw=0.15, ears=(22, 15), head=(4, -10, 0)),
    'sono':       dict(lid=0.7, lidlo=0.1, jaw=0.0, ears=(18, 12), head=(10, 4, 0)),
    'risada':     dict(lid=0.8, lidlo=0.8, jaw=0.9, ears=(-6, 6), head=(-10, 0, 0)),
}


def mix_expr(table, a, b=None, k=0.0):
    """Blend two expressions (dicts) -> dict of numbers."""
    A = table[a]; B = table[b] if b else A
    out = {}
    for key in set(A) | set(B):
        va, vb = A.get(key, 0.0 if key != 'mouth' else {}), B.get(key, 0.0 if key != 'mouth' else {})
        if key == 'mouth':
            m = {}
            for s in set(va) | set(vb):
                m[s] = va.get(s, 0.0) * (1 - k) + vb.get(s, 0.0) * k
            out[key] = m
        elif isinstance(va, tuple) or isinstance(vb, tuple):
            va = va if isinstance(va, tuple) else (0.0,) * len(vb); vb = vb if isinstance(vb, tuple) else (0.0,) * len(va)
            out[key] = tuple(x * (1 - k) + y * k for x, y in zip(va, vb))
        else:
            out[key] = va * (1 - k) + vb * k
    return out


def apply_clara_expr(A, e, blink=0.0, sing=0.0, sing_o=0.0):
    """Clara face. sing = mouth opening from the vocal (0..1), sing_o = rounded-vowel share."""
    lid = e.get('lid', 0.0); lid = lid + (1.0 - lid) * blink
    for s, x in (('L', 1), ('R', -1)):
        A.rot(f'lid_{s}', 150 * lid, 0, 0)
        A.rot(f'lidlo_{s}', -45 * e.get('lidlo', 0.0) * (1 - blink * 0.5), 0, 0)
        A.loc(f'brow_{s}', 0, 0, e.get('brow', 0.0) + e.get(f'brow_{s}', 0.0))
        A.rot(f'brow_{s}', 0, e.get('brow_in', 0.0) * x, 0)
        gx, gz = e.get('gaze', (0, 0))
        A.rot(f'eye_{s}', -gz, 0, gx)
    hx, hy, hz = e.get('head', (0, 0, 0)); A.rot('head', hx, hy, hz)
    m = dict(e.get('mouth', {}))
    if sing > 0:   # singing opens the mouth; a smile stays underneath
        m['open'] = max(m.get('open', 0.0), sing * (1 - sing_o))
        m['O'] = max(m.get('O', 0.0), sing * sing_o)
        m['laugh'] = m.get('laugh', 0.0) * (1 - 0.6 * sing)
    for k in ('smile', 'open', 'O', 'laugh', 'press', 'aww', 'yawn'):
        A.prop(k, m.get(k, 0.0))
    A.prop('spark', e.get('spark', 1.0))


def apply_pet_expr(A, e, blink=0.0, jaw_extra=0.0):
    lid = e.get('lid', 0.0); lid = lid + (1.0 - lid) * blink
    for s, x in (('L', 1), ('R', -1)):
        A.rot(f'lid_{s}', 150 * lid, 0, 0)
        A.rot(f'lidlo_{s}', -40 * e.get('lidlo', 0.0) * (1 - blink * 0.5), 0, 0)
        ex, es = e.get('ears', (0, 0)); A.rot(f'ear_{s}', ex, 0, -es * x)
    hx, hy, hz = e.get('head', (0, 0, 0)); A.rot('head', hx, hy, hz)
    j = min(1.0, e.get('jaw', 0.0) + jaw_extra); A.rot('jaw', -22 * j, 0, 0)


# ------------------------------------------------------------------ IDLE (vivo)
def breathe(A, t, dog, rate=0.3, amp=1.0, seed=0.0):
    ph = math.sin(2 * math.pi * rate * t + seed)
    if dog:
        A.rot('body', 1.4 * amp * ph, 0, 0); A.scale('body', 1.0 + 0.012 * amp * ph, 1.0, 1.0 + 0.012 * amp * ph)
        A.rot('head', -1.0 * amp * ph, 0, 0)
    else:
        A.rot('chest', 1.6 * amp * ph, 0, 0); A.scale('chest', 1.0 + 0.01 * amp * ph)
        A.rot('head', -1.0 * amp * ph, 0, 0)
        A.rot('upperarm_L', 0, -1.4 * amp * ph, 0); A.rot('upperarm_R', 0, 1.4 * amp * ph, 0)


def blink(t, seed=0.0, mean=3.4, dur=0.17):
    """Deterministic, irregular blinks (sometimes a double blink). Returns 0..1 closure."""
    rng = np.random.default_rng(int(seed * 1000) + 7)
    times = np.cumsum(rng.uniform(mean * 0.55, mean * 1.45, 400)) - 1.0
    k = 0.0
    i = np.searchsorted(times, t) - 1
    for j in (i, i - 1):
        if 0 <= j < len(times):
            u = (t - times[j]) / dur
            if 0 <= u <= 1:
                k = max(k, math.sin(math.pi * u) ** 0.7)
            if j % 7 == 3:   # double blink
                u2 = (t - times[j] - dur * 1.3) / dur
                if 0 <= u2 <= 1:
                    k = max(k, math.sin(math.pi * u2) ** 0.7)
    return k


def saccade_gaze(t, seed=0.0, every=1.6, amp=8.0):
    """Small look-arounds: the eyes jump (fast ease), the head follows later (see head_follow)."""
    rng = np.random.default_rng(int(seed * 1000) + 3)
    n = int(t / every) + 2; pts = rng.uniform(-amp, amp, (n + 1, 2)) * np.array([1.0, 0.5])
    i = int(t / every); u = ease(seg(t, i * every, i * every + 0.09))
    return tuple(pts[i] * (1 - u) + pts[i + 1] * u)


# ------------------------------------------------------------------ ACTIONS (dancas / gestos)
def hop_profile(t, t_land, air=0.36, h=0.06, crouch=0.35, land=0.22):
    """Jump that LANDS on t_land (the accent). Returns (z, squash) - squash < 1 compresses, > 1 stretches.
    Anticipation: crouch over 0.18 s before take-off; landing: squash then damped settle."""
    t_off = t_land - air; t_ant = t_off - 0.18
    if t < t_ant or t > t_land + 0.6:
        return 0.0, 1.0
    if t < t_off:                       # crouch (anticipation)
        k = ease(seg(t, t_ant, t_off)); return -h * crouch * k, 1.0 - 0.10 * k
    if t < t_land:                      # airborne: parabola, stretch going up, round at apex
        u = seg(t, t_off, t_land); z = h * 4 * u * (1 - u) - h * crouch * (1 - ease(u * 4))
        return z, 1.0 + 0.10 * (1 - u) * (1 - 2 * u if u < 0.5 else 0)
    k = damped(t, t_land, freq=3.2, zeta=0.45)  # landing squash + settle
    return -h * land * max(0.0, k), 1.0 - 0.12 * max(0.0, k) + 0.04 * min(0.0, k)


def dog_hop(A, t, t_land, h=0.05, air=0.34):
    z, sq = hop_profile(t, t_land, air, h)
    A.loc('root', 0, 0, z); A.scale('hips', 1.0 / max(sq, 0.5) ** 0.5, 1.0, sq)
    k_air = bump(seg(t, t_land - air, t_land))
    k_cr = ease(seg(t, t_land - air - 0.18, t_land - air)) * (1 - ease(seg(t, t_land - air, t_land - air + 0.08)))
    k_land = max(0.0, damped(t, t_land, 3.2, 0.45))
    for s in ('L', 'R'):   # tuck in the air, bend on crouch/landing
        A.rot(f'leg_F{s}', -28 * k_air + 22 * (k_cr + k_land), 0, 0); A.rot(f'leg_F{s}_lo', 30 * k_air - 34 * (k_cr + k_land), 0, 0)
        A.rot(f'leg_B{s}', 26 * k_air - 18 * (k_cr + k_land), 0, 0); A.rot(f'leg_B{s}_lo', -24 * k_air + 30 * (k_cr + k_land), 0, 0)
    A.rot('hips', -6 * k_air + 4 * k_cr, 0, 0); A.rot('head', -6 * k_air + 5 * k_land, 0, 0)
    return z


def dog_stamp(A, t, t_hit, side='L', front=True, dur=0.3):
    """Paw stamp landing on t_hit: lift with ease-in (anticipation), fast down, tiny body recoil on contact."""
    u = seg(t, t_hit - dur, t_hit); k = math.sin(math.pi * ease(u) * 0.999) if u < 1 else 0.0
    leg = f"leg_{'F' if front else 'B'}{side}"
    A.rot(leg, -30 * k, 0, 0); A.rot(leg + '_lo', 42 * k, 0, 0)
    A.rot('body', 3 * k * (1 if front else -1), 0, (4 if side == 'L' else -4) * k)
    rec = max(0.0, damped(t, t_hit, 4.0, 0.5)); A.loc('root', 0, 0, -0.004 * rec)


def play_bow(A, k):
    """Cachorro 'convidando para brincar': frente abaixa, quadril alto (usado em 'bate palma')."""
    A.rot('body', 18 * k, 0, 0); A.rot('hips', -4 * k, 0, 0); A.loc('root', 0, 0, -0.02 * k)
    for s in ('L', 'R'):
        A.rot(f'leg_F{s}', -40 * k, 0, 0); A.rot(f'leg_F{s}_lo', 30 * k, 0, 0)
    A.rot('head', -22 * k, 0, 0)


def spin_angle(t, t0, dur, turns=1.0):
    """Spin with anticipation (counter-turn) and overshoot settle -> degrees about Z."""
    if t < t0 - 0.2:
        return 0.0
    if t < t0:
        return -18 * ease(seg(t, t0 - 0.2, t0))
    if t < t0 + dur:
        u = seg(t, t0, t0 + dur); return -18 * (1 - ease(u * 3)) + 360 * turns * ease_out_back(u, 1.2)
    return 360 * turns + 10 * damped(t, t0 + dur, 2.5, 0.4)


def tail_wag(A, t, nbones, freq=2.8, amp=26, lift=10, seed=0.0, intensity=1.0):
    """Chain wag: each bone lags the previous one (wave travels to the tip)."""
    for i in range(nbones):
        ph = 2 * math.pi * freq * t - 0.9 * i + seed
        A.rot(f'tail_{i}', -lift * intensity / nbones, 0, amp * intensity * math.sin(ph) / (1 + 0.3 * i))


def clara_stamp(A, t, t_hit, side='L', dur=0.32):
    u = seg(t, t_hit - dur, t_hit); k = math.sin(math.pi * ease(u)) if u < 1 else 0.0
    A.rot(f'thigh_{side}', -32 * k, 0, 0); A.rot(f'shin_{side}', 38 * k, 0, 0); A.rot(f'foot_{side}', -10 * k, 0, 0)
    A.rot('hips', 0, (4 if side == 'L' else -4) * k, 0); A.rot('chest', 0, (-3 if side == 'L' else 3) * k, 0)
    rec = max(0.0, damped(t, t_hit, 4.0, 0.5)); A.loc('root', 0, 0, -0.008 * rec); A.rot('head', 3 * rec, 0, 0)


def clara_clap(A, t, t_hit, open_t=0.22):
    """Hands open wide (anticipation) then meet exactly at t_hit, small rebound."""
    if t < t_hit - open_t - 0.1 or t > t_hit + 0.35:
        return 0.0
    if t < t_hit:
        u = seg(t, t_hit - open_t - 0.1, t_hit); spread = 1.0 - 2.0 * max(0.0, ease((u - 0.35) / 0.65)) + (1 - ease(u * 3)) * 0
        spread = 1.0 - ease((u - 0.35) / 0.65) if u > 0.35 else ease(u / 0.35)
        sp = spread
    else:
        sp = 0.18 * max(0.0, math.sin(min(1.0, (t - t_hit) / 0.35) * math.pi))
    return sp


def clara_arms_clap(A, k_pose, spread):
    """Arms forward at chest height (k_pose 0..1); spread 0 = palms together, 1 = wide open."""
    for s, x in (('L', 1), ('R', -1)):
        A.rot(f'upperarm_{s}', -58 * k_pose, 0, (-12 + 26 * spread) * x * k_pose)
        A.rot(f'forearm_{s}', -42 * k_pose, 0, (-30 + 30 * spread) * x * k_pose)
        A.rot(f'hand_{s}', 0, (-25 + 15 * spread) * x * k_pose, 0)


def clara_tada(A, k):
    """'Ta-da!' arms out and up, palms open (on the 'tá')."""
    for s, x in (('L', 1), ('R', -1)):
        A.rot(f'upperarm_{s}', -15 * k, -115 * x * k, 0); A.rot(f'forearm_{s}', 0, -20 * x * k, 0)
        A.rot(f'hand_{s}', 0, 0, 0)
    A.rot('chest', -5 * k, 0, 0); A.rot('head', -6 * k, 0, 0)


def clara_wave(A, t, side='R', k=1.0):
    x = 1 if side == 'L' else -1
    A.rot(f'upperarm_{side}', -20 * k, -150 * x * k, 0)
    A.rot(f'forearm_{side}', 0, (-15 + 25 * math.sin(2 * math.pi * 2.2 * t)) * x * k, 0)
    A.rot(f'hand_{side}', 0, 10 * math.sin(2 * math.pi * 2.2 * t - 0.8) * x * k, 0)


def clara_groove(A, t, beat, amp=1.0):
    """Bounce on every beat (knees), shoulders/hips counter-sway, head lags (overlap)."""
    b = t / beat
    bounce = abs(math.sin(math.pi * b)) ** 1.5
    A.loc('root', 0, 0, -0.012 * amp * bounce)
    A.rot('thigh_L', -6 * amp * bounce, 0, 0); A.rot('thigh_R', -6 * amp * bounce, 0, 0)
    A.rot('shin_L', 10 * amp * bounce, 0, 0); A.rot('shin_R', 10 * amp * bounce, 0, 0)
    A.rot('hips', 0, 3 * amp * math.sin(math.pi * b), 0); A.rot('chest', 0, -4 * amp * math.sin(math.pi * b), 0)
    A.rot('head', 0, 5 * amp * math.sin(math.pi * b - 0.7), 2 * amp * math.sin(math.pi * b - 0.9))


def dog_groove(A, t, beat, amp=1.0, seed=0.0):
    b = t / beat
    bounce = abs(math.sin(math.pi * b + seed)) ** 1.5
    A.loc('root', 0, 0, 0.006 * amp * bounce)
    A.rot('body', 0, 4 * amp * math.sin(math.pi * b + seed), 0)
    A.rot('head', 0, 7 * amp * math.sin(math.pi * b + seed - 0.7), 3 * amp * math.sin(math.pi * b + seed - 1.0))


# ------------------------------------------------------------------ poses da biblioteca (estaticas, mistura por k)
def dog_sit(A, k):
    A.rot('hips', 30 * k, 0, 0); A.rot('body', -38 * k, 0, 0); A.loc('root', 0, 0.02 * k, -0.03 * k)
    for s in ('L', 'R'):
        A.rot(f'leg_B{s}', -70 * k, 0, 0); A.rot(f'leg_B{s}_lo', 100 * k, 0, 0)
        A.rot(f'leg_F{s}', 8 * k, 0, 0)
    A.rot('head', 10 * k, 0, 0)


def dog_lie(A, k):
    A.loc('root', 0, 0.0, -0.075 * k)
    for s in ('L', 'R'):
        A.rot(f'leg_F{s}', -75 * k, 0, 0); A.rot(f'leg_F{s}_lo', 10 * k, 0, 0)
        A.rot(f'leg_B{s}', 60 * k, 0, 0); A.rot(f'leg_B{s}_lo', 20 * k, 0, 0)
    A.rot('head', 12 * k, 0, 0)


def dog_walk(A, t, speed=1.0, amp=1.0):
    """Diagonal-pair walk cycle (FL+BR / FR+BL), body bob twice per cycle, head counter-bob."""
    ph = 2 * math.pi * 1.6 * speed * t
    for s, off in (('FL', 0), ('BR', 0), ('FR', math.pi), ('BL', math.pi)):
        sw = math.sin(ph + off); lift = max(0.0, math.cos(ph + off))
        f = s[0] == 'F'
        A.rot(f'leg_{s}', -22 * amp * sw, 0, 0); A.rot(f'leg_{s}_lo', (30 if f else -26) * amp * lift, 0, 0)
    A.loc('root', 0, 0, 0.005 * amp * abs(math.sin(ph))); A.rot('head', 3 * amp * math.sin(2 * ph + 0.8), 0, 0)
    A.rot('body', 0, 2 * amp * math.sin(ph), 0)


def clara_walk(A, t, speed=1.0, amp=1.0):
    ph = 2 * math.pi * 1.0 * speed * t
    for s, off, x in (('L', 0, 1), ('R', math.pi, -1)):
        sw = math.sin(ph + off); lift = max(0.0, math.cos(ph + off))
        A.rot(f'thigh_{s}', -24 * amp * sw, 0, 0); A.rot(f'shin_{s}', 34 * amp * lift, 0, 0)
        A.rot(f'upperarm_{s}', 18 * amp * sw, 0, 0); A.rot(f'forearm_{s}', -12 * amp, 0, 0)
    A.loc('root', 0, 0, 0.01 * amp * abs(math.sin(ph))); A.rot('hips', 0, 0, 4 * amp * math.sin(ph))
    A.rot('chest', 0, 0, -6 * amp * math.sin(ph)); A.rot('head', 0, 0, 3 * amp * math.sin(ph))


def clara_hug(A, k):
    for s, x in (('L', 1), ('R', -1)):
        A.rot(f'upperarm_{s}', -70 * k, 0, -12 * x * k); A.rot(f'forearm_{s}', -10 * k, 0, -60 * x * k)
    A.rot('chest', 8 * k, 0, 0); A.rot('head', 8 * k, -8 * k, 0)


def clara_stretch(A, k):
    """Espreguicar: bracos para cima, peito para tras, na ponta dos pes."""
    for s, x in (('L', 1), ('R', -1)):
        A.rot(f'upperarm_{s}', 0, -165 * x * k, 0); A.rot(f'forearm_{s}', 0, -10 * x * k, 0)
    A.rot('chest', -10 * k, 0, 0); A.rot('head', -12 * k, 0, 0); A.loc('root', 0, 0, 0.01 * k)
    A.rot('foot_L', 15 * k, 0, 0); A.rot('foot_R', 15 * k, 0, 0)


def clara_hide(A, k):
    """Esconder (cade?): maos cobrem os olhos."""
    for s, x in (('L', 1), ('R', -1)):
        A.rot(f'upperarm_{s}', -80 * k, 0, -10 * x * k); A.rot(f'forearm_{s}', -95 * k, 0, -28 * x * k)
        A.rot(f'hand_{s}', -20 * k, 0, 0)
    A.rot('head', 10 * k, 0, 0); A.rot('chest', 6 * k, 0, 0)


def clara_sit(A, k):
    A.loc('root', 0, 0.02 * k, -0.24 * k)
    for s in ('L', 'R'):
        A.rot(f'thigh_{s}', -85 * k, 0, 0); A.rot(f'shin_{s}', 0, 0, 0)
    A.rot('chest', 4 * k, 0, 0)
