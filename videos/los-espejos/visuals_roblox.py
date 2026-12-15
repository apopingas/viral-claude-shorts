"""Escenas de 'los espejos'. El reflejo es un personaje al otro lado del marco, girado como en un espejo real."""
from roblox_style import *

Y = 1.6          # el plano del espejo (y) en el cuarto
YC = 1.35        # y en la calle
X = -0.3         # donde esta plantado el espejo del cuarto
XC = -0.6        # el de la calle
KID = 158        # giro del nino delante del espejo: de espaldas a la camara, mirandose
REF = 22         # giro del reflejo: mirando a la camara


def reflejo(w, who, at, yaw, face='calm', plane=Y, uid=None):
    """El mismo personaje al otro lado del espejo: su sitio y su giro, reflejados."""
    return w.actor(who, (at[0], 2 * plane - at[1]), 180 - yaw, face, uid=uid)


def espejo(w, at=(X, Y)):
    return w.prop('espejo', (at[0], at[1], 0))


@scene('hook')
def hook(w):
    w.place('calle')
    e_k = w.K('espejos')
    espejo(w, (XC, YC))
    n = w.actor('nino', (-2.7, -0.3), 40, 'calm')
    n.walk((XC - 0.25, 0.05), 0, e_k, yaw=KID)
    n.face('surprise', e_k)
    r = reflejo(w, 'nino', (XC - 0.25, 0.05), KID, 'sleepy', YC)
    r.look(0.1, -0.4, 0)
    w.cam(0, [n, r], 'full', az=24)
    w.cam(e_k, [n, r], 'medium', az=18)


@scene('regla')
def regla(w):
    w.place('calle')
    h_k, v_k = w.K('haces'), w.K('vas')
    espejo(w, (XC, YC))
    n = w.actor('nino', (XC + 0.1, 0.05), KID, 'happy')
    n.wave(h_k - 0.15, 1.6)
    n.face('laugh', v_k)
    r = reflejo(w, 'nino', (XC + 0.1, 0.05), KID, 'bored', YC)
    r.stare(0, 99)
    w.cam(0, [n, r], 'full', az=22)
    w.cam(h_k, n, 'medium', az=8)
    w.cam(v_k, [n, r], 'full', az=22, push=0.14)


@scene('prueba')
def prueba(w):
    w.place('cuarto')
    m_k, d_k = w.K('mano'), w.K('dormido')
    espejo(w)
    n = w.actor('nino', (X + 0.1, 0.15), KID, 'calm')
    n.pose(m_k - 0.2, 3.0, sh_r=162, wing_r=10, lean=-2)
    n.face('surprise', m_k + 0.25)
    r = reflejo(w, 'nino', (X + 0.1, 0.15), KID, 'sleepy')
    r.pose(0, 99, nod=24, sh_l=6, sh_r=6, sq=0.98)
    r.look(0, -0.5, 0)
    w.cam(0, [n, r], 'full', az=18)
    w.cam(m_k - 0.1, n, 'medium', az=8)
    w.cam(d_k - 0.2, r, 'medium', az=2)


@scene('tarde')
def tarde(w):
    w.place('cuarto')
    r_k = w.K('reflejo')
    espejo(w)
    n = w.actor('nino', (X + 0.1, 0.15), KID, 'bored')
    n.hold('bread', 0, 99, 'r')
    n.face('happy', r_k + 0.2)
    r = reflejo(w, 'nino', (X + 0.1, 0.15), KID, 'sleepy')
    r.pose(r_k + 0.05, 2.2, sh_r=164, wing_r=12, nod=-4)
    r.face('surprise', r_k + 0.3)
    w.cam(0, [n, r], 'full', az=18)
    w.cam(r_k, [n, r], 'full', az=24, push=0.12)
    w.cam(r_k + 1.4, r, 'medium', az=0)


@scene('abuela')
def abuela(w):
    w.place('cuarto')
    a_k, e_k = w.K('abuela'), w.K('espejo')
    espejo(w)
    w.prop('taburete', (X + 0.05, 0.05, 0))
    a = w.actor('abuela', (X + 0.05, 0.05), KID, 'bored')
    a.sit(0, 99, 0.45)
    a.face('calm', a_k)
    a.talk(a_k, e_k)
    r = reflejo(w, 'abuela-peinada', (X + 0.05, 0.05), KID, 'happy')
    r.sit(0, 99, 0.45)
    r.face('sly', e_k)
    w.cam(0, [a, r], 'full', az=18)
    w.cam(a_k, a, 'medium', az=10)
    w.cam(e_k - 0.4, [a, r], 'full', az=22, push=0.14)


@scene('chaqueta')
def chaqueta(w):
    w.place('cuarto')
    r_k, c_k = w.K('reflejo'), w.K('chaqueta')
    espejo(w)
    n = w.actor('nino', (X + 0.1, 0.15), KID, 'calm')
    n.face('surprise', r_k + 0.2)
    n.face('worried', c_k)
    n.look(0.4, 0, c_k + 0.3)
    n.shrug(c_k + 0.5, 1.5)
    r = reflejo(w, 'nino-chaqueta', (X + 0.1, 0.15), KID, 'sly')

    def aparecer(t):                                  # el reflejo ya lleva la chaqueta
        hide = t < r_k - 0.2
        for o in [r.b.root, *r.b.root.children_recursive]:
            o.hide_render = hide
    w.animate(aparecer)
    w.cam(0, [n, r], 'full', az=18)
    w.cam(r_k, r, 'medium', az=2)
    w.cam(c_k, n, 'medium', az=20)


@scene('aviso')
def aviso(w):
    w.place('cuarto')
    g_k, o_k = w.K('giro'), w.K('ojos')
    espejo(w)
    w.prop('puerta-cuarto', (1.9, 3.85, 0), yaw=180)
    n = w.actor('nino', (X + 0.1, 0.15), KID, 'bored')
    n.look(-0.5, 0, 0)
    r = reflejo(w, 'nino', (X + 0.1, 0.15), KID, 'calm')
    r.pose(g_k - 0.1, 99, hyaw=-55)
    r.face('surprise', g_k + 0.15)
    r.look(-0.7, 0, o_k - 0.3)
    r.face('scared', o_k)
    w.cam(0, [n, r], 'full', az=16)
    w.cam(g_k - 0.3, r, 'medium', az=0)
    w.cam(o_k - 0.4, r, 'close', az=-4)


@scene('golpes')
def golpes(w):
    w.place('cuarto')
    a_k, p_k = w.K('alguien'), w.K('puerta')
    w.prop('puerta-cuarto', (1.9, 3.85, 0), yaw=180)
    n = w.actor('nino', (X + 0.3, 0.3), 10, 'worried')
    n.turn(178, a_k - 0.4)
    n.walk((1.5, 2.9), a_k + 0.15, max(0.8, p_k - a_k - 0.7), yaw=178)
    n.face('scared', p_k - 0.3)
    w.shake(a_k + 0.05, 1.0)
    w.shake(a_k + 0.6, 0.7)
    w.cam(0, (1.9, 3.3, 1.6), 'medium', az=4, push=0.12)
    w.cam(p_k - 0.3, n, 'medium', az=22)


@scene('nota')
def nota(w):
    w.place('cuarto')
    c_k, p_k, n_k = w.K('cartero'), w.K('paquete'), w.K('nota')
    w.prop('puerta-cuarto', (1.9, 3.85, 0), yaw=180)
    c = w.actor('cartero', (1.9, 3.1), 12, 'calm')
    c.hold('paquete', 0, 99, 'both')
    c.face('happy', c_k + 0.2)
    c.talk(c_k, n_k)
    n = w.actor('nino', (0.9, 1.9), 20, 'worried')
    n.face('surprise', p_k)
    n.hold('nota', n_k - 0.4, 99, 'both', scale=1.7)
    n.look(0, -0.5, n_k + 0.2)
    n.face('scared', n_k + 0.4)
    w.cam(0, [n, c], 'full', az=26)
    w.cam(p_k - 0.1, c, 'medium', az=10)
    w.cam(n_k, n, 'close', az=16)


@scene('cierre')
def cierre(w):
    w.place('cuarto')
    v_k, p_k, e_k = w.K('visto'), w.K('puerta'), w.K('espejo')
    espejo(w)
    w.prop('puerta-cuarto', (1.9, 3.85, 0), yaw=180)
    n = w.actor('nino-chaqueta', (X + 0.1, 0.15), KID, 'happy')
    n.hold('bread', 0, 99, 'r')
    n.face('calm', v_k)
    r = reflejo(w, 'nino-chaqueta', (X + 0.1, 0.15), KID, 'calm')
    r.pose(p_k - 0.5, 99, hyaw=-60)
    r.face('worried', p_k)
    w.cam(0, [n, r], 'full', az=18)
    w.cam(v_k, [n, r], 'medium', az=22, push=0.12)
    w.cam(e_k - 0.4, r, 'close', az=0)
