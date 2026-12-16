#!/usr/bin/env python3
"""Revisa un video de roblox-style SIN abrir Blender: nombres, tiempos y gestos que el motor no conoce.

    usage: python3 tools/check-video.py videos/<tema>

Comprueba que cada w.K('x') tenga su clave, que las camaras caigan dentro de la escena, que los props,
lugares, personajes y extras existan, y que los gestos (pose) usen articulaciones de verdad.
No dice si se ve bonito: eso lo hace el render.
"""
import json
import os
import re
import sys

ENGINE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'styles', 'roblox-style', 'engine')


def text(path):
    return open(path, encoding='utf8').read() if os.path.exists(path) else ''


def named(code, decorator):
    return set(re.findall(r"@" + decorator + r"\(\s*['\"]([^'\"]+)", code))


def main():
    root = sys.argv[1].rstrip('/\\') if len(sys.argv) > 1 else None
    if not root:
        print(__doc__)
        sys.exit(2)
    world = text(os.path.join(root, 'world_roblox.py'))
    visuals = text(os.path.join(root, 'visuals_roblox.py'))
    scenes = json.load(open(os.path.join(root, 'scenes.json'), encoding='utf8'))['scenes']
    cast, places, actor_py = text(os.path.join(ENGINE, 'cast.py')), text(os.path.join(ENGINE, 'places.py')), text(os.path.join(ENGINE, 'actor.py'))
    zero = re.search(r'^ZERO = dict\((.*?)\)\n', actor_py, re.S | re.M).group(1)
    joints = set(re.findall(r'(\w+)=', zero))
    props = named(places, 'prop') | named(world, 'prop')
    fills = named(places, 'place') | named(world, 'place')
    extras = named(cast, 'extra') | named(world, 'extra')
    chars = set(re.findall(r"^character\(\s*['\"]([^'\"]+)", cast + world, re.M))
    methods = set(re.findall(r'^    def (\w+)\(self', actor_py, re.M))
    hairs = set(re.findall(r"if kind in \(([^)]*)\)", cast))
    hair_ok = set(re.findall(r"'(\w+)'", ' '.join(hairs)))
    tops = set(re.findall(r"kind == '(\w+)'", cast)) | set(re.findall(r"kind in \(([^)]*)\)", cast) and set(re.findall(r"'(\w+)'", re.findall(r"kind in \(([^)]*)\)", cast)[0])))
    bad = []

    for name in set(re.findall(r"character\(\s*['\"](\w[\w-]*)'", world)):
        pass
    for m in re.finditer(r"character\(\s*['\"]([\w-]+)'\s*,(.*?)\)\n(?=character|#|\n)", world, re.S):
        spec = m.group(2)
        hair = re.search(r"hair=\(\s*'(\w+)'", spec)
        if hair and hair.group(1) not in hair_ok:
            bad.append('personaje %s: pelo %r desconocido' % (m.group(1), hair.group(1)))
        top = re.search(r"top=\(\s*'(\w+)'", spec)
        if top and top.group(1) not in tops:
            bad.append('personaje %s: ropa %r desconocida' % (m.group(1), top.group(1)))
        for e in re.findall(r"extra=\[([^\]]*)\]", spec):
            for x in re.findall(r"'(\w+)'", e):
                if x not in extras:
                    bad.append('personaje %s: extra %r desconocido' % (m.group(1), x))

    for sc in scenes:
        body = re.search(r"^@scene\(\s*['\"]" + sc['id'] + r"['\"]\)\n(.*?)(?=^@scene|\Z)", visuals, re.S | re.M)
        if not body:
            bad.append('escena %s: no hay def @scene' % sc['id'])
            continue
        body = body.group(1)
        dur = sc['t1'] - sc['t0']
        keys = {k['id'] for k in sc.get('keys', [])}
        for k in re.findall(r"\.K\(\s*['\"](\w+)['\"]\s*\)", body):
            if k not in keys:
                bad.append('escena %s: usa la clave %r que no esta en scenes.json' % (sc['id'], k))
        for p in re.findall(r"\.prop\(\s*['\"]([\w-]+)['\"]", body) + re.findall(r"make\(\s*['\"]([\w-]+)['\"]", body):
            if p not in props:
                bad.append('escena %s: prop %r desconocido' % (sc['id'], p))
        for p in re.findall(r"\.place\(\s*['\"]([\w-]+)['\"]", body):
            if p not in fills:
                bad.append('escena %s: lugar %r desconocido' % (sc['id'], p))
        for who in re.findall(r"\.actor\(\s*['\"]([\w-]+)['\"]", body) + re.findall(r"reflejo\(w,\s*['\"]([\w-]+)['\"]", body):
            if who not in chars:
                bad.append('escena %s: personaje %r desconocido (no esta en cast.py ni en world_roblox.py)' % (sc['id'], who))
        for call in re.findall(r"\n\s*\w+\.(\w+)\(", body):
            if call not in methods and call not in ('K', 'cam', 'place', 'prop', 'animate', 'show', 'shake', 'wall', 'puff', 'b', 'r'):
                bad.append('escena %s: %r no es una orden del personaje' % (sc['id'], call))
        for args in re.findall(r"\.pose\([^)]*?((?:\w+=\S+[,\s]*)+)\)", body):
            for j in re.findall(r'(\w+)=', args):
                if j not in joints:
                    bad.append('escena %s: pose usa la articulacion %r, que no existe' % (sc['id'], j))
        for t in re.findall(r"\.cam\(\s*([0-9.]+)", body):
            if float(t) >= dur:
                bad.append('escena %s: camara en %.2f s, despues del final (%.2f s)' % (sc['id'], float(t), dur))
        # una camara no puede encuadrar el objeto de un prop: quiere un actor o una posicion (x, y, alto) o una funcion
        propvars = set(re.findall(r"^\s*(\w+)\s*=\s*(?:w\.)?prop\(", body, re.M)) | set(re.findall(r"^\s*(\w+)\s*=\s*make\(", body, re.M))
        for call in re.findall(r"\.cam\((.*?)\)\s*\n(?=\s*\w|\s*#|\s*$)", body, re.S):
            for v in propvars:
                if re.search(r"(?<![\w.'])" + v + r"\b(?!\s*\.)", call):
                    bad.append('escena %s: la camara encuadra %r, que es un prop: usa una posicion (x, y, alto) o una funcion' % (sc['id'], v))
        for t in re.findall(r"\.(?:wave|jump|scare|shrug|cheer|point|facepalm|fall|think)\(\s*([0-9.]+)", body):
            if float(t) >= dur:
                bad.append('escena %s: gesto en %.2f s, despues del final (%.2f s)' % (sc['id'], float(t), dur))

    if bad:
        print('problemas (%d):' % len(bad))
        for b in bad:
            print('  -', b)
        sys.exit(1)
    print('ok: %d escenas, %d personajes, %d props, %d lugares' % (len(scenes), len(chars), len(props), len(fills)))


if __name__ == '__main__':
    main()
