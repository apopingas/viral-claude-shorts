"""Mundo de 'las mentiras': el nino, su hermano, la panadera, la vecina, la abuela y las piedritas que caen."""
import math

from roblox_style import *

STONE = ('#9aa0a8', '#b3b8be', '#7f858d')

# --- personajes -----------------------------------------------------------
character('nino', skin='#dc9f72', hair=('messy', '#3b2318'),
          top=('hoodie', '#2f9a6a', '#fff1cf'), legs='#33405c', shoes='#f2f2f2', height=0.68)
character('hermano', skin='#e3a97c', hair=('spikes', '#2a1a12'),
          top=('stripes', '#d94f4f', '#fff6e0'), legs='#3b4a66', shoes='#2f3640', height=0.98)
character('panadera', skin='#f0c096', hair=('bun', '#7a4a2a'),
          top=('apron', '#e06a8a', '#fffaf0'), legs='#5b4a6e', shoes='#7a4a3a',
          lashes=True, height=0.92)
character('vecina', skin='#c98a5e', hair=('curls', '#6b4a2f'),
          top=('dress', '#8e6bc9', '#f3dfb0'), legs='#6a4a7e', shoes='#c6533d',
          lashes=True, extra=['glasses'], height=0.95)
character('abuela', skin='#b87a50', hair=('bun', '#d9d2c8'),
          top=('dress', '#b85c8a', '#ffe1ea'), legs='#5b4a6e', shoes='#7a4a3a',
          lashes=True, extra=['glasses'], height=0.86)
character('vecino', skin='#f0c096', hair=('flat', '#4a3020'),
          top=('tee', '#3f7ec9', '#fff6e0'), legs='#3d4a5c', shoes='#2f3640',
          extra=['cap'], height=0.92)

# --- las piedritas --------------------------------------------------------
@prop('piedrita')
def piedrita(g, s=0.17, tone=0, **o):
    """Una piedra pequena, de las que caen cuando alguien miente."""
    box((s, s * 0.84, s * 0.68), mat(STONE[tone % 3], 0.92, noise=0.16, scale=5), g,
        (0, 0, s * 0.3), (4, 6, 18 + 14 * tone), r=s * 0.26)
    box((s * 0.52, s * 0.5, s * 0.4), mat(STONE[(tone + 1) % 3], 0.92, noise=0.16, scale=5), g,
        (s * 0.32, s * 0.08, s * 0.2), (0, 10, 42), r=s * 0.14)


@prop('pedrusco')
def pedrusco(g, **o):
    """Una piedra del tamano de una sandia."""
    rock, dark = mat('#8f959c', 0.95, noise=0.22, scale=2.2), mat('#70767e', 0.95, noise=0.18, scale=2.4)
    box((0.5, 0.44, 0.38), rock, g, (0, 0, 0.2), (6, 4, 14), r=0.11, taper=0.84)
    box((0.26, 0.24, 0.2), rock, g, (0.22, -0.06, 0.12), (0, 12, 30), r=0.07)
    box((0.2, 0.22, 0.16), dark, g, (-0.23, 0.08, 0.09), (8, 0, -18), r=0.06)
    box((0.12, 0.04, 0.2), dark, g, (-0.06, -0.2, 0.24), (18, 0, 10), r=0.02)


@prop('monton')
def monton(g, h=1.0, w=1.0, n=52, seed=0, **o):
    """Un monton de piedras: cono irregular de altura h y base w (pivote en el suelo)."""
    r = rng('monton', seed)
    for i in range(n):
        u = r.random() ** 0.72                       # 0 arriba, 1 abajo
        z = h * (1 - u) * 0.94 + 0.07
        rad = w * 0.5 * u * r.uniform(0.3, 1.0)
        a = r.uniform(0, 6.283)
        s = r.uniform(0.15, 0.3) * (0.8 + 0.35 * u)
        box((s, s * 0.84, s * 0.68), mat(STONE[i % 3], 0.92, noise=0.16, scale=5), g,
            (math.cos(a) * rad, math.sin(a) * rad * 0.85, z),
            (r.uniform(-16, 16), r.uniform(-16, 16), r.uniform(0, 90)), r=s * 0.26)


@prop('gato')
def gato(g, **o):
    """Un gato naranja de perfil, mirando hacia +X."""
    fur, dark = mat('#ee8f3a', 0.85, noise=0.06, scale=6), mat('#c96b22', 0.85)
    box((0.5, 0.24, 0.24), fur, g, (0, 0, 0.34), r=0.08)
    box((0.26, 0.24, 0.24), fur, g, (0.33, 0, 0.48), r=0.07)
    for x in (-0.13, 0.13):
        box((0.1, 0.06, 0.13), fur, g, (0.33 + x, 0, 0.65), (0, 14 * (1 if x > 0 else -1), 0), r=0.03, taper=0.4)
    for xx in (-0.18, 0.16):
        for yy in (-0.09, 0.09):
            box((0.11, 0.1, 0.24), fur, g, (xx, yy, 0.12), r=0.035)
    tube(0.045, 0.5, fur, g, (-0.34, 0.02, 0.56), (0, -38, 0), top=0.03, sides=8)
    ball(0.045, '#1b1520', g, (0.27, -0.122, 0.53))
    ball(0.045, '#1b1520', g, (0.39, -0.122, 0.53))
    ball(0.04, '#ff8fa3', g, (0.33, -0.125, 0.45))
    for i in range(3):
        box((0.05, 0.25, 0.24), dark, g, (-0.14 + 0.13 * i, 0, 0.34), r=0.06)


@prop('escoba')
def escoba(g, **o):
    """Escoba con el palo hacia arriba; el pivote esta en el suelo, junto a las cerdas."""
    tube(0.035, 1.45, mat('#b9773f', 0.8), g, (0, 0, 0.85), sides=8)
    box((0.44, 0.16, 0.1), '#d9a441', g, (0, 0, 0.1), r=0.03)
    for i in range(5):
        box((0.075, 0.14, 0.26), '#e3c26a', g, (-0.16 + i * 0.08, 0, 0.0), (0, 7 - 3.5 * i, 0), r=0.025, taper=0.7)


@prop('bandeja')
def bandeja(g, **o):
    """Bandeja de pan recien hecho."""
    metal = mat('#b9bec6', 0.35, metal=0.6)
    box((1.14, 0.72, 0.04), '#8d939b', g, (0, 0, 0.02), r=0.03)
    box((1.1, 0.68, 0.06), metal, g, (0, 0, 0.06), r=0.03)
    for x, y, a in ((-0.34, -0.14, 12), (0.0, -0.16, -8), (0.34, -0.12, 16), (-0.18, 0.14, -14), (0.2, 0.15, 10)):
        box((0.32, 0.17, 0.15), mat('#d9974a', 0.8, noise=0.12, scale=3), g, (x, y, 0.15), (0, 0, a), r=0.065)
        for k in (-0.07, 0.0, 0.07):
            box((0.035, 0.12, 0.02), '#f2c27a', g, (x + k, y, 0.225), (0, 0, a), r=0.01)


@prop('jarron-roto')
def jarron_roto(g, **o):
    """Un jarron azul roto en el suelo."""
    blue = mat('#4f8fd6', 0.25)
    tube(0.24, 0.1, blue, g, (0, 0, 0.05), sides=14, top=0.2)
    box((0.1, 0.06, 0.26), blue, g, (-0.18, -0.1, 0.08), (70, 0, 30), r=0.02, taper=0.6)
    box((0.09, 0.05, 0.2), blue, g, (0.24, -0.04, 0.06), (75, 0, -40), r=0.02, taper=0.5)
    box((0.08, 0.05, 0.15), blue, g, (0.02, -0.3, 0.05), (80, 0, 70), r=0.02, taper=0.5)
    box((0.07, 0.05, 0.14), blue, g, (-0.34, 0.16, 0.05), (78, 0, 10), r=0.02, taper=0.5)


@prop('ventana-rota')
def ventana_rota(g, **o):
    """Ventana con los cristales rotos: marco y esquirlas azules."""
    trim, glass = '#fffaf0', mat('#bfe4f7', 0.2, glow=0.12)
    box((1.9, 0.14, 1.9), trim, g, (0, 0, 0), r=0.04)
    box((1.58, 0.1, 1.58), mat('#4c5668', 0.95), g, (0, -0.03, 0), r=0.01)
    for pts in (((-0.79, 0.79), (-0.3, 0.79), (-0.58, 0.36), (-0.79, 0.52)),
                ((0.79, 0.79), (0.76, 0.25), (0.4, 0.79)),
                ((-0.79, -0.79), (-0.79, -0.56), (-0.4, -0.79)),
                ((0.79, -0.79), (0.79, -0.34), (0.61, -0.79)),
                ((0.3, -0.79), (0.15, -0.45), (0.05, -0.79))):
        flat(pts, glass, g, (0, -0.1, 0))
    box((0.06, 0.07, 1.58), trim, g, (0, -0.09, 0.5), r=0.01)     # resto del travesano
    box((0.5, 0.06, 0.07), trim, g, (-0.3, -0.09, 0.5), r=0.01)


@prop('vidrios')
def vidrios(g, **o):
    """Trocitos de cristal en el suelo."""
    glass = mat('#bfe4f7', 0.2, glow=0.12)
    for x, y, a, s in ((-0.4, 0.1, 20, 0.16), (0.05, -0.1, 60, 0.12), (0.4, 0.05, -30, 0.14), (0.2, 0.3, 10, 0.1), (-0.15, 0.32, 45, 0.11)):
        box((s, s * 0.6, 0.025), glass, g, (x, y, 0.015), (0, 0, a), r=0.01)


@prop('silla')
def silla(g, **o):
    """Silla de madera: el asiento queda a 0.55 de alto."""
    wood, dark = mat('#a8673c', 0.8, noise=0.1, scale=3), mat('#8a4f2c', 0.8)
    box((0.62, 0.6, 0.1), wood, g, (0, 0, 0.5), r=0.04)
    for x in (-1, 1):
        for y in (-1, 1):
            box((0.09, 0.09, 0.5), dark, g, (x * 0.25, y * 0.23, 0.25), r=0.025)
    box((0.62, 0.1, 0.66), wood, g, (0, 0.26, 0.9), r=0.05)
    box((0.48, 0.08, 0.12), dark, g, (0, 0.27, 1.12), r=0.04)
    box((0.48, 0.08, 0.12), dark, g, (0, 0.27, 0.86), r=0.04)


@prop('caja')
def caja(g, **o):
    """Una caja de madera de 0.5 de alto, para dejar cosas encima."""
    wood, dark = mat('#b98a5a', 0.8, noise=0.1, scale=3), mat('#946a40', 0.8)
    box((0.72, 0.52, 0.46), wood, g, (0, 0, 0.25), r=0.04)
    box((0.76, 0.56, 0.07), dark, g, (0, 0, 0.5), r=0.03)
    for x in (-0.25, 0.25):
        box((0.07, 0.54, 0.47), dark, g, (x, 0, 0.25), r=0.02)


# --- lugares --------------------------------------------------------------
@place('calle')
def calle(w, time='day'):
    light(time)
    ground()
    slab = mat('#d9cfbf', 0.95, noise=0.05, scale=2)
    for i in range(-10, 11):
        box((1.46, 6.0, 0.1), slab, at=(i * 1.5, -0.6, -0.05), r=0.02)
    box((70, 4.4, 0.04), mat('#59606e', 0.95, noise=0.06, scale=3), at=(0, -5.0, -0.04), r=0)
    house((-4.6, 3.4), 4.2, 3.0, '#f7e6c4', '#b86a35', '#d9483b', seed=4)
    house((3.8, 3.4), 4.2, 3.1, '#a9d8c4', '#c9533c', '#2f7d8c', seed=5)
    make('tree', (-2.6, 2.2), yaw=25, scale=0.85)
    make('bush', (2.2, 2.0), yaw=40, scale=0.9)
    make('streetlamp', (-3.4, 1.9), lit=(time != 'day'))
    backdrop(time)


@place('panaderia')
def panaderia(w, time='day'):
    """Panaderia: mostrador, estantes con pan, horno y cartel."""
    light('sunset', 0.82)
    ground('#6f5a48')
    for i in range(16):
        box((0.39, 10, 0.06), mat('#d9c7a8' if i % 2 else '#c9575f', 0.7, noise=0.06), at=(-3.0 + i * 0.4, -0.6, -0.02), r=0.012)
    wall = mat('#f6dfb2', 0.9)
    box((7.4, 0.15, 5), wall, at=(0, 3.6, 2.5), r=0)
    for x in (-3.6, 3.6):
        w.wall(box((0.15, 9, 5), wall, at=(x, -0.6, 2.5), r=0), (-x, 0))
    box((7.4, 0.06, 0.2), '#fffaf0', at=(0, 3.5, 0.1), r=0.02)
    wood, dark = mat('#b9773f', 0.8, noise=0.1, scale=3), mat('#8a5a38', 0.8)
    # estantes del fondo con pan
    for z in (1.55, 2.15, 2.75):
        box((4.6, 0.42, 0.09), wood, at=(-0.6, 3.2, z), r=0.02)
        for i in range(6):
            x = -2.6 + i * 0.8
            make('bread', (x + 0.1 * (i % 2), 3.18, z + 0.09), yaw=12 * (i % 3 - 1))
    # cartel colgante
    box((2.9, 0.12, 0.8), '#c9575f', at=(0, 3.0, 3.55), r=0.06)
    text('PANADERIA', mat('#fffaf0', 0.5), at=(0, 2.92, 3.52), size=0.44, depth=0.02)
    for x in (-1.2, 1.2):
        box((0.04, 0.04, 0.8), dark, at=(x, 3.02, 4.1), r=0)
    # mostrador
    box((4.6, 0.75, 1.0), wood, at=(0, 2.2, 0.5), r=0.04)
    box((4.8, 0.9, 0.09), mat('#e3c28c', 0.7), at=(0, 2.2, 1.045), r=0.03)
    for x in (-1.2, 0.0, 1.2):
        box((0.9, 0.04, 0.62), dark, at=(x, 1.8, 0.52), r=0.03)
    # horno de ladrillo a la izquierda
    box((1.5, 1.3, 1.9), mat('#c96b4a', 0.9, noise=0.14, scale=2.5), at=(-2.9, 2.7, 0.95), r=0.08)
    box((0.8, 0.1, 0.65), mat('#3a2c2a', 0.95), at=(-2.9, 2.02, 1.05), r=0.05)
    box((0.5, 0.08, 0.3), mat('#ffb347', glow=2.6), at=(-2.9, 1.98, 1.0), r=0.04)
    box((0.5, 0.5, 2.9), mat('#c96b4a', 0.9, noise=0.14, scale=2.5), at=(-2.9, 2.7, 3.25), r=0.06)
    lamp((0.0, 0.4, 3.4), '#ffd9ab', 240, 0.9)
    lamp((-2.4, 1.6, 2.4), '#ffc98a', 120, 0.6)


@place('sala')
def sala(w, time='day'):
    """Sala de la casa del nino: sofa, mesa, ventana y lampara."""
    light(time, 0.85)
    ground('#6f5a48')
    for i in range(16):
        box((0.39, 10, 0.06), mat('#b87a48', 0.6, noise=0.1 + 0.03 * (i % 3), scale=2.5), at=(-3.0 + i * 0.4, -0.6, -0.02), r=0.012)
    wall = mat('#f2cf9b', 0.9)
    box((7.0, 0.15, 5), wall, at=(0, 3.6, 2.5), r=0)
    for x in (-3.4, 3.4):
        w.wall(box((0.15, 9, 5), wall, at=(x, -0.6, 2.5), r=0), (-x, 0))
    box((7.0, 0.06, 0.2), '#fffaf0', at=(0, 3.5, 0.1), r=0.02)
    # ventana al fondo
    box((1.9, 0.1, 1.5), '#fffaf0', at=(1.6, 3.52, 1.95), r=0.04)
    box((1.6, 0.08, 1.2), mat('#8fd0ea', 0.15), at=(1.6, 3.47, 1.95), r=0.01)
    box((0.07, 0.08, 1.2), '#fffaf0', at=(1.6, 3.43, 1.95), r=0.01)
    box((1.6, 0.08, 0.07), '#fffaf0', at=(1.6, 3.43, 1.95), r=0.01)
    box((2.2, 0.32, 0.1), '#fffaf0', at=(1.6, 3.4, 1.14), r=0.03)
    make('sofa', (-2.5, 2.9), yaw=12, scale=0.92)
    make('table', (-1.9, 0.9), yaw=-6, scale=0.9, color='#b9773f')
    make('floorlamp', (2.9, 2.9), lit=False)


@place('patio')
def patio(w, time='day'):
    """Frente de la casa de la vecina: pared con la ventana rota, valla y jardin."""
    light(time)
    ground('#7cc35a')
    box((2.2, 9, 0.05), mat('#d9cfbf', 0.95, noise=0.05), at=(0.2, 0, -0.01), r=0)
    house((0, 4.6), 5.8, 3.2, '#b7d8e8', '#c9533c', '#2f7d8c', seed=11)
    make('ventana-rota', (1.28, 4.5, 1.55), yaw=0, scale=1.0)
    make('vidrios', (1.28, 3.6, 0.02), yaw=0, scale=1.4)
    make('fence', (-2.4, 2.2), yaw=0, length=2.6)
    make('tree', (-3.0, 3.2), yaw=35, scale=0.9)
    make('bush', (2.9, 3.0), yaw=20, scale=0.95)
    make('streetlamp', (-3.3, 1.6), lit=(time != 'day'))
    backdrop(time)


@place('cuarto-abuela')
def cuarto_abuela(w, time='day'):
    """Cuarto de la abuela: silla, alfombra, ventana, viga del techo y lampara."""
    light(time, 0.85)
    ground('#6f5a48')
    for i in range(16):
        box((0.39, 10, 0.06), mat('#b87a48', 0.6, noise=0.1 + 0.03 * (i % 3), scale=2.5), at=(-3.0 + i * 0.4, -0.6, -0.02), r=0.012)
    wall = mat('#f3d6a8', 0.9)
    box((7.0, 0.15, 5), wall, at=(0, 3.6, 2.5), r=0)
    for x in (-3.4, 3.4):
        w.wall(box((0.15, 9, 5), wall, at=(x, -0.6, 2.5), r=0), (-x, 0))
    box((7.0, 0.06, 0.2), '#fffaf0', at=(0, 3.5, 0.1), r=0.02)
    # viga y moldura del techo, para que se vea donde acaba la pared
    box((7.0, 0.4, 0.3), mat('#8a5a38', 0.8, noise=0.1), at=(0, 3.34, 3.28), r=0.03)
    box((7.0, 0.12, 0.14), '#fffaf0', at=(0, 3.48, 3.02), r=0.02)
    # ventana al fondo (a la izquierda)
    box((1.7, 0.1, 1.5), '#fffaf0', at=(-1.9, 3.52, 2.0), r=0.04)
    box((1.4, 0.08, 1.2), mat('#8fd0ea', 0.15), at=(-1.9, 3.47, 2.0), r=0.01)
    box((0.07, 0.08, 1.2), '#fffaf0', at=(-1.9, 3.43, 2.0), r=0.01)
    box((1.4, 0.08, 0.07), '#fffaf0', at=(-1.9, 3.43, 2.0), r=0.01)
    box((1.9, 0.3, 0.1), '#fffaf0', at=(-1.9, 3.4, 1.2), r=0.03)
    # cuadro
    box((1.0, 0.08, 0.8), '#8a5a38', at=(0.5, 3.5, 2.15), r=0.03)
    box((0.82, 0.05, 0.62), '#ffd9a0', at=(0.5, 3.45, 2.15), r=0.02)
    # alfombra
    box((2.9, 2.0, 0.03), mat('#c9575f', 0.95, noise=0.08), at=(0.2, 1.3, 0.015), r=0.04)
    box((2.3, 1.5, 0.02), mat('#f2c14e', 0.95), at=(0.2, 1.3, 0.036), r=0.04)
    make('sofa', (-2.5, 2.8), yaw=14, scale=0.88)
    make('floorlamp', (2.7, 3.0), lit=False)
    lamp((0.2, 1.0, 3.6), '#ffd9ab', 220, 0.8)
