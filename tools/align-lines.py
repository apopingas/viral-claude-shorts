#!/usr/bin/env python3
"""Alinea un audio con el guion ya escrito y escribe los tiempos EXACTOS de cada palabra.

    usage: .venv/bin/python tools/align-lines.py videos/<tema> [--model small]

Lee:   videos/<tema>/lines.json      (id + texto de cada linea, en orden)
       videos/<tema>/audio.mp3|wav|m4a
Escribe: videos/<tema>/words.json    (cada palabra con su t0/t1 reales)
         videos/<tema>/lineas.json   (cuando empieza y acaba cada linea)

No inventa texto: el guion manda. El reconocedor solo dice DONDE suena cada palabra,
y se emparejan en orden (aunque el audio junte dos lineas o parta una en dos frases).
"""
import json
import os
import re
import subprocess
import sys
import unicodedata

NUM = {'cero': '0', 'uno': '1', 'una': '1', 'dos': '2', 'tres': '3', 'cuatro': '4', 'cinco': '5',
       'seis': '6', 'siete': '7', 'ocho': '8', 'nueve': '9', 'diez': '10'}


def flat(w):
    """Comparable form: lowercase, no accents, no punctuation, numbers as digits."""
    s = unicodedata.normalize('NFD', w.lower())
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = re.sub(r'[^a-z0-9]', '', s)
    return NUM.get(s, s)


def transcribe(path, model_size, prompt=None):
    """Palabras que el reconocedor oye, con sus tiempos. Si une dos palabras con un guion ('pan-pan'),
    las separa en dos mitades para que cada una tenga su turno."""
    from faster_whisper import WhisperModel
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    import numpy as np
    pcm = np.frombuffer(raw, np.int16).astype('float32') / 32768
    m = WhisperModel(model_size, device='cpu', compute_type='int8')
    segs, _ = m.transcribe(pcm, language='es', word_timestamps=True, beam_size=5, vad_filter=False, temperature=0,
                           initial_prompt=prompt or None)
    out = []
    for s in segs:
        for w in s.words or []:
            parts = [flat(x) for x in re.split(r'[-\u2010-\u2015/]', w.word) if flat(x)]
            if not parts:
                continue
            d = (float(w.end) - float(w.start)) / len(parts)
            for k, x in enumerate(parts):
                out.append((x, float(w.start) + k * d, float(w.start) + (k + 1) * d))
    return out


def alike(a, b):
    return a == b or (len(a) > 3 and len(b) > 3 and (a[:4] == b[:4] or (len(a) > 5 and a[:5] == b[:5])))


def pair(plan_keys, heard):
    """Alinea el guion con lo que se oye en orden (Needleman-Wunsch): cada palabra del guion recibe
    su trozo oido, aunque el reconocedor se coma o invente alguna. Devuelve {indice del guion: indice oido}."""
    n, m = len(plan_keys), len(heard)
    cost = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        cost[i][0] = i
    for j in range(1, m + 1):
        cost[0][j] = j
    for i in range(1, n + 1):
        ki = plan_keys[i - 1]
        ci, cp = cost[i], cost[i - 1]
        for j in range(1, m + 1):
            same = 0 if alike(ki, heard[j - 1][0]) else 1
            ci[j] = min(cp[j] + 1, ci[j - 1] + 1, cp[j - 1] + same)
    pairs, i, j = {}, n, m
    while i > 0 and j > 0:
        if alike(plan_keys[i - 1], heard[j - 1][0]) and cost[i][j] == cost[i - 1][j - 1]:
            pairs[i - 1] = j - 1
            i, j = i - 1, j - 1
        elif cost[i][j] == cost[i - 1][j] + 1:          # el guion tiene una palabra que no se oyo
            i -= 1
        elif cost[i][j] == cost[i][j - 1] + 1:          # se oyo algo que no esta en el guion
            j -= 1
        else:                                          # palabra distinta: no se empareja
            i, j = i - 1, j - 1
    return pairs


def main():
    args = [a for a in sys.argv[1:]]
    model = 'small'
    if '--model' in args:
        i = args.index('--model')
        model = args[i + 1]
        del args[i:i + 2]
    if not args:
        print(__doc__)
        sys.exit(2)
    root = args[0].rstrip('/\\')
    meta = json.load(open(os.path.join(root, 'lines.json'), encoding='utf8'))
    audio = next((os.path.join(root, f) for f in ('audio.wav', 'audio.mp3', 'audio.m4a') if os.path.exists(os.path.join(root, f))), None)
    if not audio:
        sys.exit('falta audio.wav / audio.mp3 / audio.m4a en ' + root)
    lines = meta['lines']
    plan = [(li, k, w) for li, l in enumerate(lines) for k, w in enumerate(l['text'].split())]
    keys = [flat(w) for _, _, w in plan]
    # el reconocedor a veces se come frases: se prueba unas cuantas veces (con el guion como pista) y gana la que mas palabras casa
    prompt = ' '.join(l['text'] for l in lines)
    best = None
    for attempt in range(4):
        heard = transcribe(audio, model, prompt=prompt if attempt % 2 else None)
        cand = pair(keys, heard)
        exact = sum(1 for i, j in cand.items() if heard[j][0] == keys[i])
        score = (len(cand) + exact, -abs(len(heard) - len(keys)))
        print('  pasada %d: reconoce %d, empareja %d (exactas %d)' % (attempt + 1, len(heard), len(cand), exact))
        if best is None or score > best[0]:
            best = (score, heard, cand)
        if exact >= 0.8 * len(keys) and len(cand) >= 0.95 * len(keys):
            break
    _, heard, pairs = best
    times = [None] * len(plan)
    for i, j in pairs.items():
        times[i] = (heard[j][1], heard[j][2])
    # lo que no se reconocio: se reparte entre las palabras vecinas que si
    known = [i for i, t in enumerate(times) if t]
    for i in range(len(plan)):
        if times[i]:
            continue
        prev = max([k for k in known if k < i], default=None)
        nxt = min([k for k in known if k > i], default=None)
        if prev is not None and nxt is not None:
            a, b = times[prev][1], times[nxt][0]
            span = nxt - prev
            times[i] = (a + (b - a) * (i - prev - 1) / max(1, span - 1), a + (b - a) * (i - prev) / max(1, span - 1))
        elif prev is not None:
            times[i] = (times[prev][1] + 0.12 * (i - prev), times[prev][1] + 0.12 * (i - prev + 1))
        elif nxt is not None:
            times[i] = (max(0.0, times[nxt][0] - 0.12 * (nxt - i)), max(0.0, times[nxt][0] - 0.12 * (nxt - i - 1)))
        else:
            times[i] = (0.0, 0.1)
    words, report, cursor = [], [], 0
    idx = 0
    for li, l in enumerate(lines):
        n = len(l['text'].split())
        seg = []
        for _, _, w in plan[cursor:cursor + n]:
            a, b = times[idx]
            seg.append({'w': w, 't0': round(a, 3), 't1': round(b, 3)})
            idx += 1
        words += seg
        start, end = seg[0]['t0'], seg[-1]['t1']
        report.append({'id': l['id'], 'text': l['text'], 't0': round(start, 3), 't1': round(end, 3), 'words': n})
        print('  %-10s %6.2f-%6.2f s  %2d palabras  %s' % (l['id'], start, end, n, l['text'][:44]))
        cursor += n
    duration = max(b for a, b in times)
    json.dump({'duration': round(duration, 3), 'language': meta.get('language', 'es'),
               'text': ' '.join(l['text'] for l in lines), 'words': words},
              open(os.path.join(root, 'words.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    json.dump(report, open(os.path.join(root, 'lineas.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('\n%s: %d palabras, %.2f s' % (os.path.join(root, 'words.json'), len(words), duration))


if __name__ == '__main__':
    main()
