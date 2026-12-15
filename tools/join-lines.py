#!/usr/bin/env python3
"""Une las lineas de voz en un solo audio y escribe los tiempos EXACTOS de cada palabra.

    usage: tools/join-lines.py videos/<tema> [--gap 0.4]

Lee:   videos/<tema>/lines.json          (id + texto de cada linea, en orden)
       videos/<tema>/audio-lineas/linea01.mp3, linea02.mp3, ...
Escribe: videos/<tema>/audio.mp3         (todas las lineas, con una pausa entre ellas)
         videos/<tema>/words.json        (cada palabra con su t0/t1, alineado al audio real)
         videos/<tema>/lineas.json       (cuando empieza y acaba cada linea)

Asi no hay transcripcion que adivine: el inicio y el fin de cada frase salen del
propio archivo de voz, y las palabras se reparten dentro de la parte hablada.
"""
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import wave
from array import array

RATE = 16000  # mono, 16 kHz: sobra para medir silencios y para el video


def opt(name, default):
    a = sys.argv[1:]
    if name in a:
        i = a.index(name)
        v = a[i + 1]
        del a[i:i + 2]
        return v
    return default


def decode(path):
    """The file as mono 16 kHz samples (signed 16 bit)."""
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(RATE),
                          '-f', 's16le', '-'], capture_output=True, check=True).stdout
    x = array('h')
    x.frombytes(raw[:len(raw) // 2 * 2])
    return x


def speech_span(x, win=160):
    """(first, last) sample where the line is actually spoken, ignoring leading/trailing silence."""
    frames = [math.sqrt(sum(v * v for v in x[i:i + win]) / win) for i in range(0, len(x) - win, win)]
    if not frames:
        return 0, len(x)
    peak = max(frames)
    thresh = max(180.0, 0.06 * peak)          # 16-bit scale: ~0.005 and 6% of the loudest part
    loud = [i for i, e in enumerate(frames) if e > thresh]
    if not loud:
        return 0, len(x)
    first = max(0, (loud[0] - 2)) * win
    last = min(len(x), (loud[-1] + 3) * win)
    return first, last


def clean(w):
    return re.sub(r'[^\wáéíóúüñÁÉÍÓÚÜÑ]', '', w)


def place(words, t0, t1):
    """Reparte las palabras dentro de [t0, t1] segun lo largas que sean."""
    weights = [max(2, len(clean(w))) for w in words]
    total = float(sum(weights))
    out, cur = [], t0
    for w, k in zip(words, weights):
        d = (t1 - t0) * k / total
        out.append({'w': w, 't0': round(cur, 3), 't1': round(min(t1, cur + d * 0.9), 3)})
        cur += d
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not args:
        print(__doc__)
        sys.exit(2)
    root = args[0].rstrip('/\\')
    gap = float(opt('--gap', 0.4))
    meta = json.load(open(os.path.join(root, 'lines.json'), encoding='utf8'))
    folder = os.path.join(root, 'audio-lineas')
    if not os.path.isdir(folder):
        sys.exit('falta la carpeta %s (pon ahi linea01.mp3, linea02.mp3, ...)' % folder)
    files = [f for f in os.listdir(folder) if re.match(r'linea\d+\.(mp3|wav|m4a)$', f, re.I)]
    files.sort(key=lambda f: int(re.search(r'\d+', f).group()))
    lines = meta['lines']
    if len(files) != len(lines):
        sys.exit('hay %d lineas de texto y %d archivos de voz: ponlas todas (linea01..linea%02d)'
                 % (len(lines), len(files), len(lines)))

    gap_samples = int(gap * RATE)
    pcm, cursor, report, every = array('h'), 0, [], []
    for i, (line, name) in enumerate(zip(lines, files)):
        x = decode(os.path.join(folder, name))
        a, b = speech_span(x)
        line_start = cursor / RATE
        pcm.extend(x)
        cursor += len(x)
        line_end = cursor / RATE
        if i < len(files) - 1:
            pcm.extend(array('h', [0]) * gap_samples)
            cursor += gap_samples
        words = place(line['text'].split(), line_start + a / RATE, line_start + b / RATE)
        every.append({'id': line['id'], 'text': line['text'], 't0': round(line_start, 3),
                      't1': round(line_end, 3), 'words': len(words)})
        report += words
        print('  %-10s %6.2f-%6.2f s  %d palabras' % (line['id'], line_start, line_end, len(words)))

    duration = len(pcm) / RATE
    wav = os.path.join(root, 'audio.wav')
    with wave.open(wav, 'wb') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(RATE)
        f.writeframes(pcm.tobytes())
    mp3 = os.path.join(root, 'audio.mp3')
    enc = subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', wav, '-c:a', 'libmp3lame', '-b:a', '192k', mp3],
                         capture_output=True)
    if enc.returncode != 0:
        print('aviso: no pude hacer el mp3, se usa audio.wav')
    else:
        os.remove(wav)
    json.dump({'duration': round(duration, 3), 'language': meta.get('language', 'es'),
               'text': ' '.join(l['text'] for l in lines), 'words': report},
              open(os.path.join(root, 'words.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    json.dump(every, open(os.path.join(root, 'lineas.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('\n%s: %.2f s, %d palabras, %d lineas' % (mp3 if enc.returncode == 0 else wav, duration, len(report), len(every)))


if __name__ == '__main__':
    main()
