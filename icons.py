# -*- coding: utf-8 -*-
# Logo ikonlarını (PNG) Pillow ile üretir: python3 icons.py
import os
from PIL import Image, ImageDraw
os.chdir(os.path.dirname(os.path.abspath(__file__)))
BG, FG = (25, 26, 24), (226, 217, 203)
LINES = [[(0,46.5),(0,0),(40.5,0)], [(50.5,0),(100,0),(100,100),(0,100),(0,57)], [(21.6,0),(21.6,21)],
         [(14.2,92.6),(14.2,67.3),(28.3,92.6),(28.3,67.3)], [(37.2,92.6),(47.4,67.3),(57.6,92.6)], [(41.2,82.8),(53.6,82.8)],
         [(64.8,92.6),(64.8,67.3),(76.1,83.4),(87.3,67.3),(87.3,92.6)]]
TRI = [(21.6,19.4),(32.6,35.2),(10.6,35.2)]

def icon(size, out, pad, stroke):
    k = 8; S = size * k
    im = Image.new('RGB', (S, S), BG); d = ImageDraw.Draw(im)
    inner = S * (1 - 2 * pad); sc = inner / 104; off = S * pad + 2 * sc
    P = lambda p: (off + p[0] * sc, off + p[1] * sc)
    w = max(1, round(stroke * sc))
    for ln in LINES:
        d.line([P(p) for p in ln], fill=FG, width=w, joint='curve')
    d.polygon([P(p) for p in TRI], fill=FG)
    im.resize((size, size), Image.LANCZOS).save(out, optimize=True)

icon(32, 'assets/icon-32.png', .06, 4.5)
icon(180, 'assets/apple-touch-icon.png', .14, 3)
icon(192, 'assets/icon-192.png', .14, 3)
icon(512, 'assets/logo-512.png', .14, 2.6)
print('ikonlar üretildi')
