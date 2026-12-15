"""Mundo de 'los espejos': el nino, su reflejo, la abuela, el cartero y los cuartos con espejo."""
from roblox_style import *

# --- personajes -----------------------------------------------------------
character('nino', skin='#dc9f72', hair=('messy', '#3b2318'),
          top=('hoodie', '#f2801c', '#fff1cf'), legs='#2f5288', shoes='#e2453c',
          extra=['backpack'], height=0.66)
character('nino-chaqueta', skin='#dc9f72', hair=('messy', '#3b2318'),
          top=('jacket', '#d93b3b', '#fff1cf'), legs='#2f5288', shoes='#e2453c',
          extra=['backpack'], height=0.66)
character('abuela', skin='#a9683f', hair=('bun', '#b9b2a8'),
          top=('apron', '#8e44ad', '#fffaf0'), legs='#5b4a6e', shoes='#7a4a3a',
          lashes=True, extra=['glasses'], height=0.88)
character('abuela-peinada', skin='#a9683f', hair=('bun', '#8d8580'),
          top=('dress', '#c94f8e', '#ffd9e8'), legs='#6a4a7e', shoes='#c6533d',
          lashes=True, height=0.88)
character('cartero', skin='#e8b48c', hair=('flat', '#5c3b28'),
          top=('jacket', '#2f62c9', '#eaf2fb'), legs='#234a86', shoes='#2a211d',
          extra=['cap', 'mustache'], height=0.98)

# --- cosas ----------------------------------------------------------------
@prop('espejo')
def espejo(g, h=2.3, w=1.05, **o):
    """Un espejo de cuerpo entero: marco abierto, para que se vea a quien esta detras."""
    wood = mat('#8a5a38', 0.7, noise=0.1, scale=3)
    for x in (-w / 2, w / 2):
        box((0.11, 0.11, h), wood, g, (x, 0, h / 2), r=0.02)
    for z in (0.06, h):
        box((w + 0.11, 0.11, 0.11), wood, g, (0, 0, z), r=0.02)
    for x in (-w / 2, w / 2):
        box((0.16, 0.7, 0.08), wood, g, (x, 0, 0.04), r=0.02)
    box((w, 0.1, 0.06), '#b98b62', g, (0, 0, h + 0.06), r=0.02)
    for i, (x, z, sw) in enumerate(((-0.34, 1.75, 0.16), (-0.2, 1.35, 0.1), (-0.28, 1.02, 0.07))):
        box((sw, 0.02, 0.5), mat('#eaf7ff', 0.25, glow=0.9), g, (x, -0.02, z), (0, 22, 0), r=0.02)


@prop('cama')
def cama(g, **o):
    box((1.9, 1.1, 0.28), '#7a4a3a', g, (0, 0, 0.3), r=0.05)
    box((1.8, 1.0, 0.16), '#fffaf0', g, (0, 0, 0.5), r=0.06)
    box((1.7, 0.75, 0.12), '#6fb7d6', g, (0, 0.12, 0.58), r=0.05)
    box((0.55, 0.8, 0.14), '#ffffff', g, (-0.55, -0.02, 0.62), r=0.05)


@prop('mesa-desayuno')
def mesa(g, **o):
    box((1.35, 0.8, 0.08), '#b9773f', g, (0, 0, 0.74), r=0.03)
    for x in (-1, 1):
        for y in (-1, 1):
            box((0.09, 0.09, 0.74), '#8a5a38', g, (x * 0.58, y * 0.3, 0.37), r=0.02)
    box((0.3, 0.3, 0.03), '#ffffff', g, (0.32, 0, 0.79), r=0.01)
    tube(0.08, 0.16, '#8fd0ea', g, (0.36, 0.05, 0.86), sides=10)
    box((0.26, 0.16, 0.12), '#d98f3e', g, (-0.28, 0, 0.84), r=0.04)


@prop('paquete')
def paquete(g, **o):
    box((0.7, 0.45, 0.5), '#c89b6a', g, (0, 0, 0.25), r=0.03)
    box((0.72, 0.1, 0.52), '#a87b4a', g, (0, 0, 0.25), r=0.02)
    box((0.42, 0.32, 0.1), '#d93b3b', g, (0, -0.02, 0.53), r=0.03)
    box((0.14, 0.3, 0.16), '#fffaf0', g, (0.22, -0.16, 0.5), (0, 0, -12), r=0.01)


@prop('nota')
def nota(g, **o):
    box((0.3, 0.02, 0.2), '#fffdf5', g, (0, 0, 0), r=0.01)
    for z in (0.03, -0.01, -0.05):
        box((0.22, 0.01, 0.012), mat('#9a9a9a'), g, (0, -0.02, z), r=0.004)


@prop('puerta-cuarto')
def puerta_cuarto(g, **o):
    box((1.35, 0.2, 2.35), '#f3d9a4', g, (0, 0, 1.17), r=0.02)
    box((1.15, 0.12, 2.15), '#b5694f', g, (0, -0.1, 1.07), r=0.02)
    box((0.5, 0.06, 0.55), '#a05a42', g, (0, -0.17, 1.55), r=0.02)
    ball(0.075, mat('#ffd257', 0.3, metal=0.6), g, (0.42, -0.2, 1.02))


@prop('taburete')
def taburete(g, **o):
    seat = mat('#b9773f', 0.8)
    box((0.46, 0.46, 0.08), seat, g, (0, 0, 0.44), r=0.03)
    for x in (-1, 1):
        for y in (-1, 1):
            box((0.07, 0.07, 0.44), '#8a5a38', g, (x * 0.17, y * 0.17, 0.22), r=0.02)
    box((0.2, 0.44, 0.05), '#8a5a38', g, (0, 0, 0.12), r=0.02)
    box((0.44, 0.2, 0.05), '#8a5a38', g, (0, 0, 0.12), r=0.02)


@prop('reloj')
def reloj(g, **o):
    box((0.6, 0.09, 0.6), '#8a5a38', g, (0, 0, 0), r=0.04)
    tube(0.24, 0.04, '#fffdf5', g, (0, -0.07, 0), (90, 0, 0), sides=20)
    box((0.03, 0.02, 0.17), '#2d3442', g, (0.02, -0.1, 0.07), r=0.005)
    box((0.12, 0.02, 0.025), '#2d3442', g, (0.05, -0.1, 0.03), r=0.005)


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


@place('cuarto')
def cuarto(w, time='day', furniture=True):
    light(time, 0.85)
    ground('#6f5a48')
    for i in range(16):
        box((0.39, 10, 0.06), mat('#b87a48', 0.6, noise=0.1 + 0.03 * (i % 3), scale=2.5), at=(-3.0 + i * 0.4, 0.6, -0.02), r=0.012)
    wall = mat('#f0c987', 0.9)
    box((7.0, 0.15, 5), wall, at=(0, 3.9, 2.5), r=0)
    for x in (-3.4, 3.4):
        w.wall(box((0.15, 9, 5), wall, at=(x, -0.6, 2.5), r=0), (-x, 0))
    box((7.0, 0.06, 0.2), '#fffaf0', at=(0, 3.8, 0.1), r=0.02)
    make('reloj', (1.6, 3.8, 2.6))
    if furniture:
        make('cama', (-2.55, 2.8))
        make('mesa-desayuno', (-2.45, 0.7))
