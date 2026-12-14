"""One function per scene of scenes.json. Local times = seconds from the scene's t0."""
import math

from roblox_style import *


def hanging(n, t0):
    """Arms up, legs kicking softly, stuck in the air (a pose driven by t)."""
    def fn(t):
        u = t - t0
        if u < 0:
            return
        root = n.b.root
        root.location.z = n.floor + 0.55 + 0.06 * math.sin(u * 3.2)
    # arms up via pose actions are layered by the engine; here the bob only
    n.pose(t0, 99.0, sh_l=168, sh_r=168, wing_l=16, wing_r=16, hip_l=18, hip_r=-14, lean=-4)
    wob = []
    return fn


@scene('hook')
def hook(w):
    w.place('plaza')
    suelo, pies = w.K('suelo'), w.K('pies')
    n = w.actor('nino', (-1.4, -0.4), -90, 'happy')
    n.walk((0.4, -0.4), 0, suelo, yaw=90)
    n.face('surprise', suelo)
    n.look(0, -1, suelo + 0.15)
    n.scare(suelo + 0.05, 1.0)
    chunk = w.prop('trozosuelo', (0.4, -0.4, 0.02), yaw=90)

    def shrink(t):
        k = clamp((t - (suelo - 0.4)) / 1.2)
        chunk.scale = (1 - 0.72 * k, 1 - 0.55 * k, 1)
        chunk.location.z = 0.02 - 0.1 * k
    w.animate(shrink)
    w.cam(0, n, 'full', az=35, room=0.3)
    w.cam(suelo, n, 'medium', az=25)
    w.cam(pies, n, 'full', az=40, push=0.15)


@scene('cartero')
def cartero(w):
    w.place('plaza')
    c, pecho = w.K('cartero'), w.K('pecho')
    p = w.actor('cartero', (-2.2, -0.3), 90, 'calm')
    p.walk((1.8, -0.3), 0, w.end - 0.4, yaw=90)
    p.hold('cartas', 0, 99.0, 'both')
    p.look(0, -0.7, c)
    p.face('calm', c)
    w.cam(c, p, 'full', az=30, glide=0.8)
    w.cam(pecho, p, 'medium', az=20)


@scene('abuela')
def abuela(w):
    w.place('plaza')
    a_k, g_k = w.K('abuela'), w.K('gallinas')
    ab = w.actor('abuela', (-1.6, 0.5), 35, 'angry')
    n = w.actor('nino', (0.2, -0.5), 120, 'worried')
    n.face('scared', a_k + 0.3)
    n.scare(a_k + 0.3, 0.9)
    ab.point(a_k, 1.6, yaw=-30, up=5)
    ab.talk(a_k, a_k + 1.6)
    hens = []
    for i, (x, y) in enumerate(((-2.4, -1.6), (-1.2, -2.0), (0.6, -1.8), (1.8, -2.1))):
        h = w.prop('gallina', (x, y, 0), yaw=80 - i * 18)
        hens.append(h)

        def run_h(t, h=h, x=x, y=y, i=i, t0=g_k - 0.4 + i * 0.15):
            u = clamp((t - t0) / 1.6)
            h.location.x = x + u * (3.4 - i * 0.3)
            h.location.y = y + 0.25 * math.sin(u * 9 + i)
            h.location.z = 0.03 * abs(math.sin(u * 16 + i * 2))
            h.rotation_euler.z = math.radians(80 - i * 18 + 18 * math.sin(u * 7 + i))
        w.animate(run_h)
    w.cam(0, [ab, n], 'full', az=32)
    w.cam(g_k - 0.3, n, 'full', az=45, glide=0.6)


@scene('foto')
def foto(w):
    w.place('plaza')
    e_k, cara = w.K('escuela'), w.K('cara')
    w.prop('puerta-escuela', (2.6, 2.9, 0), yaw=180)
    n = w.actor('nino', (-1.2, -0.5), 55, 'calm')
    n.walk((0.2, -0.4), 0.2, e_k, yaw=55)
    n.look(0.4, 0.4, e_k)
    n.face('worried', cara - 0.4)
    n.facepalm(cara - 0.2, 1.8)
    n.face('scared', cara)
    w.cam(0, n, 'full', az=30)
    w.cam(e_k, [n, (-0.2, 0, 1.2)], 'wide', az=20)
    w.cam(cara, n, 'close', az=15)


@scene('corre')
def corre(w):
    w.place('plaza')
    run_k, enc, puerta = w.K('corriendo'), w.K('encogio'), w.K('puerta')
    w.prop('letrero-pan', (-3.4, 1.9, 0), yaw=180)
    w.prop('puerta-escuela', (3.4, 2.9, 0), yaw=180)
    n = w.actor('nino', (-3.2, -0.5), 90, 'scared')
    n.face('worried', run_k)
    n.run((3.0, -0.5), 0, puerta - 0.6, panic=True, yaw=90)
    n.face('scared', enc)
    n.face('surprise', puerta - 0.15)
    n.stare(puerta - 0.2, 99.0)
    chunks = []
    for i in range(6):
        x = -2.5 + i * 1.05
        c = w.prop('trozosuelo', (x, -0.5, 0.02), yaw=90)
        chunks.append((c, x, i))

    def shrink(t):
        for c, x, i in chunks:
            k = clamp((t - (enc - 0.5 + i * 0.32)) / 1.4)
            c.scale = (max(0.05, 1 - 0.9 * k), 1, max(0.05, 1 - 0.8 * k))
            c.location.x = x + 0.45 * k
            c.location.z = 0.02 - 0.35 * k
    w.animate(shrink)
    w.puff((2.9, -0.5, 0), puerta - 0.55)
    w.shake(puerta - 0.4, 0.8)
    w.cam(0, n, 'full', az=42, room=0.3)
    w.cam(enc, n, 'full', az=35, glide=0.7)
    w.cam(puerta - 0.5, n, 'medium', az=25)


@scene('aire')
def aire(w):
    w.place('plaza')
    col, down = w.K('colgando'), w.K('abajo')
    w.prop('puerta-escuela', (2.8, 2.9, 0), yaw=180)
    cliff = w.prop('trozosuelo', (-0.3, -0.5, 0.02), yaw=90, scale=2.2)
    n = w.actor('nino', (-0.3, -0.5, 1.55), 20, 'scared')
    hanging(n, 0)
    n.face('scared', 0)
    n.look(0, -1, down - 0.4)
    n.face('surprise', down)
    n.talk(col, col + 1.2)
    w.cam(0, n, 'full', az=30, room=0.4)
    w.cam(down - 0.6, n, 'medium', az=18, glide=0.6)


@scene('fotografo')
def fotografo(w):
    w.place('plaza')
    tran, vec, hel = w.K('tranquilo'), w.K('vecino'), w.K('helado')
    w.prop('heladeria', (4.6, 2.6, 0), yaw=180)
    f = w.actor('fotografo', (1.9, 0.4), -35, 'calm')
    f.hold('camara', 0, 99.0, 'both')
    f.face('happy', tran)
    f.point(vec, 2.2, yaw=55, up=6)
    f.talk(tran, tran + 1.4)
    n = w.actor('nino', (-1.5, -0.5, 1.55), 35, 'scared')
    hanging(n, 0)
    w.cam(0, [n, f], 'full', az=28)
    w.cam(tran, f, 'medium', az=15)
    w.cam(vec, [(2.5, 0, 1.2), (4.2, 1.5, 1.4)], 'wide', az=10)
    w.cam(hel, f, 'full', az=38, glide=0.6)


@scene('vecinos')
def vecinos(w):
    w.place('plaza')
    perd, choc = w.K('perdidos'), w.K('chocolate')
    w.prop('heladeria', (0.4, 3.0, 0), yaw=180)
    spots = (('beto', -1.8, -0.3), ('lola', -0.5, -0.7), ('gus', 0.8, -0.4), ('ines', 2.0, -0.6))
    people = []
    for who, x, y in spots:
        a = w.actor(who, (x, y), 8, 'happy')
        a.hold('helado', 0, 99.0, 'r')
        a.face('laugh', choc - 0.4)
        a.cheer(perd + 0.2, 1.6)
        people.append(a)
    n = w.actor('nino', (-3.1, -0.5), 60, 'surprise')
    n.face('happy', perd)
    n.wave(perd, 1.6)
    w.cam(0, people, 'wide', az=22)
    w.cam(perd, [n, people[1], people[2]], 'full', az=30, glide=0.6)
    w.cam(choc, people[1], 'medium', az=12)


@scene('final')
def final(w):
    w.place('plaza')
    man, mad, bol = w.K('manana'), w.K('madre'), w.K('bolas')
    w.prop('heladeria', (3.2, 2.9, 0), yaw=180)
    n = w.actor('nino', (-2.8, -0.5), 70, 'happy')
    n.run((1.2, -0.3), 0, man + 1.6, yaw=70)
    n.face('laugh', man)
    n.jump(man + 1.7, 0.55)
    m = w.actor('madre', (2.3, 0.4), -25, 'happy')
    m.hold('helado', mad, 99.0, 'both')
    m.face('laugh', mad)
    m.cheer(bol, 1.8)
    m.hold('telefono', 0, mad, 'r')
    n.hold('helado', bol, 99.0, 'r')
    w.cam(0, n, 'full', az=38, room=0.3)
    w.cam(man + 1.5, [n, m], 'full', az=25, glide=0.6)
    w.cam(bol, [n, m], 'medium', az=15, push=0.12)
