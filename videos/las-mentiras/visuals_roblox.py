"""Escenas de 'las mentiras': cuando alguien miente le caen piedritas al suelo."""
from roblox_style import *


def lluvia(w, at, t, n=7, spread=0.8, size=0.17, speed=2.2):
    """Piedritas que caen desde arriba en 'at' (x, y, altura) a partir de t."""
    r = rng('lluvia', w.scene['id'], at)
    g = empty('lluvia', at=(at[0], at[1], 0))
    for i in range(n):
        s = r.uniform(0.85, 1.15)
        o = w.prop('piedrita', (0, 0, 0), tone=i % 3, s=size * s)
        o.parent = g
        x, y = (r.random() - 0.5) * spread, (r.random() - 0.5) * spread * 0.7
        h = at[2] if len(at) > 2 else 2.4
        delay = i * 0.07 + r.uniform(0, 0.1)
        v = speed * r.uniform(0.85, 1.15)
        o.location = (x, y, -6)

        def fn(x_, o=o, x=x, y=y, h=h, d=delay, v=v):
            u = x_ - t - d
            if u < 0:
                o.location = (x, y, -6)
                return
            fall = (2 * h / v) ** 0.5
            if u < fall:
                o.location = (x, y, h - 0.5 * v * u * u)
            else:
                q = u - fall
                o.location = (x, y, abs(math.sin(q * 9)) * math.exp(-q * 5) * 0.22)
        w.animate(fn)
    return g


@scene('hook')
def hook(w):
    w.place('calle')
    m_k, c_k = w.K('mentiras'), w.K('caen')
    n = w.actor('nino', (-2.4, -0.3), 40, 'calm')
    n.walk((0.0, -0.3), 0.0, c_k + 0.2, yaw=25)
    n.face('worried', m_k + 0.2)
    n.look(0.25, -0.35, m_k + 0.3)
    n.face('surprise', c_k)
    n.look(0.4, -0.6, c_k)
    lluvia(w, (0.75, -0.9, 1.15), m_k + 0.05, n=5, spread=0.75)
    w.puff((0.75, -0.9, 0.0), c_k, n=7, size=0.28)
    w.shake(c_k, 0.4)
    w.cam(0, [n], 'full', az=8)
    w.cam(c_k - 0.2, [n, (0.75, -0.9, 0.9)], 'full', az=4, push=0.12)


@scene('regla')
def regla(w):
    w.place('calle')
    b_k, p_k, c_k = w.K('bolsillo'), w.K('piedrita'), w.K('caer')
    n = w.actor('nino', (0.25, -0.2), 20, 'calm')
    n.face('surprise', b_k)
    n.look(0.25, -0.5, b_k)
    v = w.actor('vecino', (-1.35, -0.1), -22, 'calm')
    v.face('surprise', b_k + 0.1)
    v.look(0.45, -0.35, b_k + 0.2)
    v.face('worried', c_k - 0.4)
    lluvia(w, (0.72, -0.5, 1.15), p_k, n=1, spread=0.05, speed=2.4)
    w.puff((0.72, -0.5, 0.0), c_k, n=8, size=0.3)
    w.shake(c_k, 0.35)
    w.cam(0, [n, v], 'full', az=6)
    w.cam(p_k - 0.3, [n, v], 'medium', az=4)
    w.cam(c_k - 0.5, [(0.45, -0.4, 0.55)], 'close', az=0, push=0.1)


@scene('panadera')
def panadera(w):
    w.place('panaderia')
    p_k, c_k, r_k, b_k = w.K('pan'), w.K('calentito'), w.K('piedras'), w.K('bandeja')
    pa = w.actor('panadera', (0.0, 2.85), 0, 'happy')
    pa.talk(p_k, c_k + 0.4)
    pa.face('calm', p_k)
    pa.face('happy', c_k)
    pa.pose(c_k - 0.1, 1.0, sh_l=70, sh_r=70, wing_l=20, wing_r=20)
    pa.face('surprise', r_k)
    pa.look(0.1, -0.5, r_k)
    pa.face('scared', b_k)
    pa.scare(r_k + 0.15, 0.9)
    w.prop('bandeja', (0.25, 2.2, 1.09))
    n = w.actor('nino', (0.7, 0.55), 8, 'happy')
    n.face('surprise', r_k)
    lluvia(w, (0.3, 2.2, 2.0), r_k, n=3, spread=0.55, speed=2.6)
    w.puff((0.3, 2.2, 1.12), b_k, n=7, size=0.22)
    w.shake(b_k, 0.4)
    w.cam(0, [pa, n], 'full', az=6)
    w.cam(p_k - 0.2, pa, 'medium', az=10)
    w.cam(r_k - 0.5, [(0.25, 2.2, 1.45)], 'medium', az=0, push=0.12)


@scene('hermano')
def hermano(w):
    w.place('sala')
    r_k, j_k, p_k, s_k = w.K('rompió'), w.K('jarrón'), w.K('piedra'), w.K('sandía')
    h = w.actor('hermano', (-0.55, 1.9), 0, 'sly')
    h.talk(0.0, r_k + 0.4)
    h.shrug(r_k - 0.1, 1.1)
    h.face('happy', r_k)
    h.point(j_k - 0.3, 0.9, yaw=-35, up=-18)
    h.face('surprise', p_k)
    h.scare(p_k + 0.1, 1.0)
    h.face('scared', s_k)
    w.prop('jarron-roto', (0.55, 1.75, 0.0))
    pe = w.prop('pedrusco', (0.95, 1.25, 3.4), scale=1.7)

    def cae(t):
        h, fall = 3.4, 0.62
        u = t - (p_k - fall)
        if u < 0:
            pe.location = (0.95, 1.25, h)
            return
        if u < fall:
            pe.location = (0.95, 1.25, h - 0.5 * (2 * h / fall ** 2) * u * u)
        else:
            q = u - fall
            pe.location = (0.95, 1.25, abs(math.sin(q * 10)) * math.exp(-q * 6) * 0.14)
    w.animate(cae)
    w.puff((0.95, 1.25, 0.0), p_k, n=10, size=0.4)
    w.shake(p_k, 0.7)
    w.shake(s_k, 0.4)
    w.cam(0, [h, (0.75, 1.5, 1.0)], 'full', az=6)
    w.cam(j_k - 0.2, [(0.3, 1.6, 0.7)], 'medium', az=-4)
    w.cam(p_k - 0.5, [(0.75, 1.45, 0.95)], 'close', az=4, push=0.1)
    w.cam(s_k - 1.0, [h, (0.95, 1.25, 1.0)], 'full', az=0, push=0.12)


@scene('ventana')
def ventana(w):
    w.place('patio')
    n_k, r_k, v_k = w.K('nunca'), w.K('rompí'), w.K('ventana')
    n = w.actor('nino', (0.8, 2.75), -12, 'calm')
    n.face('happy', n_k + 0.2)
    n.face('worried', r_k)
    n.look(0.35, 0.2, r_k)
    n.face('sad', v_k)
    n.look(0.4, 0.3, v_k - 0.2)
    n.pose(v_k - 0.3, 1.4, nod=16, sh_l=8, sh_r=8, lean=4)
    w.cam(0, [n, (1.28, 4.4, 1.7)], 'full', az=4)
    w.cam(r_k - 0.2, n, 'medium', az=12)
    w.cam(v_k - 0.9, [n, (1.28, 4.4, 1.9)], 'full', az=-6, push=0.1)


@scene('niego')
def niego(w):
    w.place('patio')
    q_k, d_k, f_k, c_k = w.K('preguntó'), w.K('dije'), w.K('fui'), w.K('cayó')
    v = w.actor('vecina', (-0.75, 2.95), 165, 'angry')
    v.talk(0.1, q_k + 0.3)
    v.point(q_k - 0.1, 2.0, yaw=22, up=4)
    v.face('angry', d_k)
    n = w.actor('nino', (0.75, 2.7), 190, 'worried')
    n.talk(d_k - 0.3, f_k + 0.4)
    n.face('worried', d_k)
    n.shrug(f_k - 0.5, 1.4)
    n.face('scared', c_k)
    n.look(0.2, -0.6, c_k)
    lluvia(w, (0.35, 2.4, 1.1), c_k, n=1, spread=0.05, speed=2.4)
    w.puff((0.35, 2.4, 0.0), c_k + 0.4, n=7, size=0.26)
    w.shake(c_k + 0.4, 0.3)
    w.cam(0, [v, n], 'full', az=4)
    w.cam(q_k, v, 'medium', az=-10)
    w.cam(f_k - 0.3, n, 'medium', az=10)
    w.cam(c_k - 0.3, [n, (0.35, 2.4, 0.45)], 'full', az=4, push=0.12)


@scene('gato')
def gato(w):
    w.place('patio')
    g_k, s_k, b_k = w.K('gato'), w.K('salieron'), w.K('barrerlas')
    n = w.actor('nino', (0.7, 2.55), 178, 'worried')
    n.face('sly', g_k)
    n.point(g_k - 0.2, 1.1, yaw=40, up=-10)
    n.face('scared', s_k)
    n.look(-0.4, -0.5, s_k)
    n.pose(b_k - 0.3, 0.9, lean=18, sh_l=52, sh_r=52, nod=12)
    m = w.prop('monton', (0.1, 2.2, 0.0), scale=0.001)

    def crece(t):
        u = clamp((t - (s_k - 0.1)) / 1.0)
        v = 0.18 + 1.05 * u
        m.scale = (max(0.001, v), max(0.001, v), v * (0.75 + 0.55 * u))
    w.animate(crece)
    g = w.prop('gato', (-2.7, 2.0, 0.0), scale=1.25)

    def pasea(t):
        u = clamp((t - 0.3) / 4.4)
        g.location = (-2.7 + 4.6 * u, 2.5 - 0.5 * math.sin(u * 6), abs(math.sin(t * 11)) * 0.04)
    w.animate(pasea)
    e = w.prop('escoba', (1.15, 2.25, 0.0), scale=1.15)

    def barre(t):
        k = math.sin((t - b_k + 0.2) * 9.0) if t > b_k - 0.5 else 0.0
        e.location = (1.1 + 0.16 * k, 2.2, 0.0)
        e.rotation_euler.z = math.radians(-28 + 38 * k)
    w.animate(barre)
    w.cam(0, [n, (-1.2, 2.2, 0.7)], 'full', az=4)
    w.cam(g_k - 0.4, lambda t: (g.location.x, g.location.y, 0.55), 'close', az=0, push=0.12)
    w.cam(s_k - 0.2, [n, lambda t: (0.25, 2.2, 0.6 + 0.95 * clamp((t - (s_k - 0.1)) / 1.0))], 'full', az=-6, push=0.12)
    w.cam(b_k - 0.3, [n, (0.35, 2.2, 0.85)], 'full', az=10, push=0.1)


@scene('abuela')
def abuela(w):
    w.place('cuarto-abuela')
    r_k, a_k, p_k, h_k = w.K('raro'), w.K('abuela'), w.K('piedra'), w.K('hoy')
    w.prop('silla', (0.35, 2.05, 0.0), yaw=8)
    a = w.actor('abuela', (0.35, 1.95), 8, 'calm')
    a.sit(0, 99, 0.55)
    a.face('sad', a_k + 0.3)
    a.pose(a_k, 2.6, nod=8, sh_l=6, sh_r=6)
    a.face('happy', h_k)
    n = w.actor('nino', (-1.25, 1.2), 32, 'calm')
    n.face('worried', r_k)
    n.look(0.35, 0.1, r_k + 0.1)
    n.face('sad', p_k)
    w.cam(0, [a, n], 'full', az=6)
    w.cam(a_k - 0.1, a, 'medium', az=10)
    w.cam(h_k - 0.2, [a, n], 'medium', az=-4, push=0.1)


@scene('bien')
def bien(w):
    w.place('cuarto-abuela')
    d_k, b_k, c_k = w.K('dijo'), w.K('bien'), w.K('cayeron')
    w.prop('silla', (0.1, 2.05, 0.0), yaw=4)
    a = w.actor('abuela', (0.1, 1.95), 4, 'calm')
    a.sit(0, 99, 0.55)
    a.talk(d_k - 0.2, b_k + 0.3)
    a.face('sad', b_k)
    a.pose(b_k, 1.8, nod=14, sh_l=10, sh_r=10, lean=4)
    a.face('scared', c_k + 0.2)
    a.look(0.3, 0.5, c_k)
    m = w.prop('monton', (1.15, 2.55, 0.0), scale=0.001)

    def sube(t):
        u = clamp((t - c_k + 0.1) / 1.25)
        s = max(0.001, u)
        m.scale = (0.75 + 0.3 * u, 0.75 + 0.3 * u, 3.15 * s)
    w.animate(sube)
    n = w.actor('nino', (-1.35, 1.1), 34, 'worried')
    n.face('scared', c_k + 0.3)
    n.look(0.3, 0.4, c_k)
    w.shake(c_k + 1.25, 0.6)
    w.cam(0, [a, n], 'full', az=4)
    w.cam(d_k, a, 'medium', az=8)
    w.cam(c_k - 0.4, [a, lambda t: (1.15, 2.55, 0.9 + 2.1 * clamp((t - (c_k - 0.1)) / 1.25))], 'full', az=-4, push=0.06)


@scene('cierre')
def cierre(w):
    w.place('cuarto-abuela')
    b_k, n_k, p_k, j_k = w.K('barrí'), w.K('ninguna'), w.K('piedritas'), w.K('juntos')
    w.prop('silla', (-0.2, 2.15, 0.0), yaw=10)
    m = w.prop('monton', (0.55, 2.3, 0.0), scale=0.6)

    def baja(t):
        u = clamp((t - (b_k + 0.2)) / 3.0)
        s = 0.6 * (1 - u)
        if t > n_k + 0.2:
            s = 0.0
        m.scale = (max(0.001, s), max(0.001, s), max(0.001, s))
    w.animate(baja)
    n = w.actor('nino', (0.55, 1.55), 170, 'calm')
    n.talk(b_k, n_k - 0.1)
    n.pose(b_k - 0.2, 2.6, lean=14, sh_l=46, sh_r=46, nod=10)
    n.face('happy', n_k + 0.2)
    e = w.prop('escoba', (0.25, 2.2, 0.0), scale=1.1)

    def barre(t):
        k = math.sin((t - b_k) * 8.5) if t < n_k + 0.2 else 0.0
        e.location = (0.25 + 0.18 * k, 2.25, 0.0)
        e.rotation_euler.z = math.radians(-30 + 40 * k)
    w.animate(barre)
    a = w.actor('abuela', (-0.2, 2.05), 10, 'sad')
    a.sit(0, 99, 0.55)
    a.face('calm', b_k)
    a.face('happy', n_k + 0.3)
    w.cam(0, [n, a], 'full', az=4)
    w.cam(b_k - 0.2, n, 'medium', az=10)
    w.cam(n_k - 0.1, [n, a], 'full', az=-4, push=0.1)
    w.cam(p_k - 0.3, [n, a], 'medium', az=6, push=0.08)
    w.cam(j_k - 0.6, [n, a], 'medium', az=0, push=0.06)
