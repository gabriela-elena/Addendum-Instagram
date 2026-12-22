#!/usr/bin/env python3
"""Addendum Hair stories for 2026-12-15: shop the Reserve Clip-Ins and Double Shot on Amazon (1080x1920).
Uses the templates and fonts of stories.py. Photos: only ones the user approved (clip-in set close-ups,
the blonde in denim, Double Shot color shots). Run: python3 amazon_stories.py
"""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stories.py')).read()
exec(src.split('# ------------------------------------------------------------ Mon 12/14')[0])
exec('SCALE' + src.split('\nSCALE', 1)[1].split('for n, b in FRAMES')[0])
OUT = os.path.join(os.path.dirname(HERE), 'addendum-hair/stories/amazon-2026-12-15'); os.makedirs(OUT, exist_ok=True)
CU = lambda s: url(CLIP, 'square-clip-closeup-photos', s + '-clip-closeup.jpg')
# full-bleed photos, short lines (user, 2026-12-15: no cream frames, less text)
frame('1-now-on-amazon', full(ph('blonde-denim.png'), 'Addendum Hair', 'Now on Amazon', pos='center 25%', hpx=140))
frame('2-clip-ins', cta(full(CU('pina-colada'), 'Reserve Clip-Ins', '15 shades, one set', pos='center 20%', hpx=130), 'Shop clip-ins'))
frame('3-color-match', full(CU('the-revolver'), 'Find your shade', 'Piece no. 8 is your color match', pos='center 20%', hpx=120))
frame('4-double-shot', cta(full(ph('doubleshot-blue.jpg'), 'Double Shot', 'Made for all hair', pos='55% center', hpx=130), 'Shop Double Shot'))
frame('5-pair', cta(full(ph('products/doubleshot-product-4.jpg'), 'Make it a pair', 'Clip-ins + Double Shot', pos='center', hpx=130), 'Shop both on Amazon'))
frame('6-poll', full(ph('products/doubleshot-editorial-pink.jpg'), 'Quick question', 'Shopped us on Amazon yet?', pos='center 40%', hpx=130))
for n, b in FRAMES: render(n, b)
