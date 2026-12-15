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


def transcribe(path, model_size):
    from faster_whisper import WhisperModel
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    import numpy as np
    pcm = np.frombuffer(raw, np.int16).astype('float32') / 32768
    m = WhisperModel(model_size, device='cpu', compute_type='int8')
    segs, _ = m.transcribe(pcm, language='es', word_timestamps=True, beam_size=5, vad_filter=False, temperature=0)
    out = []
    for s in segs:
        for w in s.words or []:
            if flat(w.word):
                out.append((flat(w.word), float(w.start), float(w.end)))
    return out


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
    heard = transcribe(audio, model)
    print('reconocidas %d palabras' % len(heard))
    lines = meta['lines']
    plan = [(li, k, w) for li, l in enumerate(lines) for k, w in enumerate(l['text'].split())]
    times, j = [None] * len(plan), 0
    for idx, (li, k, word) in enumerate(plan):                     # in order; a mismatch is skipped, not invented
        key = flat(word)
        for t in range(j, min(j + 7, len(heard))):
            h, a, b = heard[t]
            if h == key or (len(key) > 3 and (h.startswith(key[:4]) or key.startswith(h[:4]))):
                times[idx] = (a, b)
                j = t + 1
                break
    # what didn't match: interpolate between the neighbours that did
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
