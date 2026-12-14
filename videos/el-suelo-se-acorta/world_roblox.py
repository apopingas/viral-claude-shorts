"""World of 'el suelo se acorta': the hero boy, the neighbour town and its props."""
from roblox_style import *

# --- people of this story -------------------------------------------------
character('nino', skin='#dc9f72', hair=('messy', '#3b2318'),
          top=('hoodie', '#f2801c', '#fff1cf'), legs='#2f5288', shoes='#e2453c',
          extra=['backpack'], height=0.66)
character('cartero', skin='#e8b48c', hair=('flat', '#5c3b28'),
          top=('jacket', '#2f62c9', '#eaf2fb'), legs='#234a86', shoes='#2a211d',
          extra=['cap', 'mustache'], height=0.98)
character('abuela', skin='#a9683f', hair=('bun', '#c9c2b8'),
          top=('apron', '#8e44ad', '#fffaf0'), legs='#5b4a6e', shoes='#7a4a3a',
          lashes=True, extra=['glasses'], height=0.88)
character('fotografo', skin='#f0c096', hair=('sides', '#2b211c'),
          top=('vest', '#f2c14e', '#7a4a2b'), legs='#3a3a44', shoes='#17120f',
          extra=['beard'], height=1.02)
character('madre', skin='#f5c9a0', hair=('long', '#6e3b1f'),
          top=('dress', '#e0446c', '#ffc928'), legs='#e0446c', shoes='#b53459',
          lashes=True, height=0.98)

# --- things ---------------------------------------------------------------
@prop('cartas')
def cartas(g, **o):
    for i, (x, z, r) in enumerate(((0, 0.16, -8), (0.02, 0.24, 5), (-0.02, 0.32, 12))):
        box((0.42, 0.05, 0.28), '#fffaf0', g, (x, 0, z), (0, 0, r), r=0.015)
    box((0.12, 0.06, 0.1), '#e2453c', g, (0.12, -0.01, 0.34), (0, 0, 12), r=0.01)


@prop('gallina')
def gallina(g, **o):
    white = mat('#fffaf0', 0.85)
    ball((0.42, 0.55, 0.4), white, g, (0, 0, 0.34))
    ball((0.22, 0.22, 0.22), white, g, (0, -0.3, 0.52))
    tube(0.09, 0.14, '#f2801c', g, (0, -0.44, 0.48), (90, 0, 0), sides=8)
    for x in (-0.08, 0.08):
        ball(0.09, mat('#e2453c', 0.6), g, (x, -0.3, 0.66))
    box((0.3, 0.08, 0.22), white, g, (0, 0.3, 0.5), (35, 0, 0), r=0.04)
    for x in (-0.1, 0.1):
        tube(0.025, 0.22, '#f2801c', g, (x, 0, 0.11), sides=6)


@prop('camara')
def camara(g, **o):
    box((0.4, 0.22, 0.28), '#23232e', g, (0, 0, 0), r=0.04)
    tube(0.09, 0.14, '#101018', g, (0, -0.16, 0), (90, 0, 0), sides=12)
    ball(0.05, mat('#8fd0ea', 0.1, glow=0.8), g, (0, -0.24, 0))
    box((0.18, 0.1, 0.08), '#45455a', g, (0.08, 0, 0.18), r=0.02)


@prop('helado')
def helado(g, **o):
    tube(0.09, 0.3, '#d98f3e', g, (0, 0, 0.1), (180, 0, 0), top=0.02, sides=10)
    ball(0.26, mat('#ff8fb3', 0.55), g, (0, 0, 0.34))
    ball(0.2, mat('#fff3d6', 0.55), g, (0.1, 0, 0.44))
    ball(0.07, mat('#e2453c', 0.4), g, (0, 0, 0.55))


@prop('telefono')
def telefono(g, **o):
    box((0.2, 0.05, 0.38), '#23232e', g, (0, 0, 0), r=0.02)
    box((0.16, 0.02, 0.32), mat('#8fd0ea', 0.2, glow=1.4), g, (0, -0.03, 0), r=0.008)


@prop('fuente')
def fuente(g, **o):
    tube(1.15, 0.45, '#b8ac9a', g, (0, 0, 0.22), sides=18)
    tube(0.95, 0.12, '#6fc3e8', g, (0, 0, 0.42), sides=18)
    tube(0.16, 0.9, '#a89a86', g, (0, 0, 0.75), sides=10)
    ball(0.32, mat('#6fc3e8', 0.25, glow=0.4), g, (0, 0, 1.3))
    ball((0.5, 0.5, 0.18), mat('#9fd8f2', 0.25), g, (0, 0, 1.05))


@prop('trozosuelo')
def trozosuelo(g, **o):
    """A chunk of street/sidewalk that can shrink under a runner's feet."""
    box((1.0, 1.3, 0.12), mat('#d9cfbf', 0.95, noise=0.08, scale=2), g, (0, 0, -0.06), r=0.02)
    box((1.0, 0.18, 0.13), '#e8b13c', g, (0, 0.5, -0.05), r=0.01)


@prop('puerta-escuela')
def puerta_escuela(g, **o):
    box((1.7, 0.25, 2.7), '#fffaf0', g, (0, 0, 1.35), r=0.04)
    box((1.2, 0.12, 2.2), '#2f7d8c', g, (0, -0.12, 1.1), r=0.03)
    ball(0.08, mat('#ffd257', 0.3, metal=0.6), g, (0.4, -0.22, 1.05))
    box((2.0, 0.5, 0.22), '#b8ac9a', g, (0, -0.3, 0.11), r=0.03)
    text('ESCUELA', mat('#fffaf0', 0.5), g, (0, -0.16, 2.45), size=0.34, depth=0.01)


@prop('letrero-pan')
def letrero_pan(g, **o):
    box((2.2, 0.18, 0.6), '#b86a35', g, (0, 0, 1.6), r=0.04)
    text('PANADERIA', mat('#fffaf0', 0.5), g, (0, -0.11, 1.6), size=0.3, depth=0.01)
    for x in (-0.7, 0, 0.7):
        box((0.1, 0.1, 1.6), '#8a5a38', g, (x, 0, 0.8), r=0.02)


@prop('heladeria')
def heladeria(g, **o):
    box((3.2, 2.2, 2.6), mat('#ffd9e8', 0.8, noise=0.04), g, (0, 0, 1.3), r=0.05)
    box((3.5, 2.5, 0.25), '#e0446c', g, (0, 0, 2.75), r=0.04)
    box((2.6, 0.12, 0.7), '#fffaf0', g, (0, -1.12, 2.3), r=0.03)
    text('HELADERIA', mat('#e0446c', 0.5), g, (0, -1.2, 2.3), size=0.38, depth=0.01)
    box((2.8, 0.3, 0.1), '#fffaf0', g, (0, -1.25, 0.95), r=0.02)
    for x in (-1.1, 1.1):
        tube(0.14, 0.04, '#e0446c', g, (x, -1.25, 1.05), sides=10)
    ball(0.35, mat('#ff8fb3', 0.55, glow=0.5), g, (-1.5, -1.3, 3.1))
    ball(0.3, mat('#fff3d6', 0.55, glow=0.5), g, (1.5, -1.3, 3.0))


# --- the set --------------------------------------------------------------
@place('plaza')
def plaza(w, time='day'):
    light(time)
    ground()
    box((70, 4.4, 0.04), mat('#59606e', 0.95, noise=0.06, scale=3), at=(0, -4.4, -0.04), r=0)
    slab = mat('#d9cfbf', 0.95, noise=0.05, scale=2)
    for i in range(-8, 9):
        box((1.46, 5.6, 0.1), slab, at=(i * 1.5, -0.4, -0.05), r=0.02)
    house((-5.2, 3.4), 4.2, 3.0, '#f7e6c4', '#b86a35', '#d9483b', seed=1)
    house((-0.4, 3.6), 4.2, 3.2, '#a9d8c4', '#c9533c', '#2f7d8c', seed=2)
    house((4.6, 3.4), 4.2, 3.0, '#f6cf8a', '#6a5a8c', '#fff1cf', seed=3)
    make('fuente', (0, 2.2))
    make('tree', (-3.2, 2.4), yaw=20, scale=0.9)
    make('tree', (3.0, 2.5), yaw=80, scale=0.85)
    make('bush', (-2.4, 1.6), yaw=10, scale=0.9)
    make('bush', (2.3, 1.7), yaw=50, scale=0.9)
    make('bench', (-1.8, 1.3), yaw=180)
    make('bench', (1.9, 1.3), yaw=180)
    make('streetlamp', (-4.2, 1.8), lit=(time != 'day'))
    make('streetlamp', (4.2, 1.8), lit=(time != 'day'))
    backdrop(time)
