#!/usr/bin/env python3
"""Addendum Hair brush (and clip-in) stories (1080x1920), 2026-12-22, in the editorial story format (story_format.py, Hair type).
No CTAs (the user adds them in Instagram), one-line text, no count on the cover.
Facts: the brush product pages (as in hair_week2.py). Photos: Addendum Hair brush product shots not used elsewhere this week.
Run:  python3 hair_brush_stories.py [filter]
"""
import os, sys
import story_format
from story_format import story, css
from common import IG, HERE, ph, url, render
story_format.SHOW_CTA = False
OUT = os.path.join(IG, 'hair-stories-brushes')
def s(*a, **k): return story('hair', *a, **k)

F = [
 ('1-brushes', s(url(HERE, 'assets', 'brushes-trio-wall.jpg'), 'The gift guide', 'Gifts for<br><i>hair people</i>',
   'Brushes made for extensions.', '', layout='split', split_at=780, light=True, bg='#ACADB1', blend=True, pos='center', hpx=108, bpx=46)),
 ('2-wet-brush', s(ph('products/brush-wet-light.jpg'), 'For wet hair', 'The <i>Wet Brush</i>',
   'Stainless steel bristles that detangle fast.', '', layout='split', split_at=600, light=True, bg='#CAC7C3', blend=True, pos='center 45%')),
 ('3-dry-brush', s(ph('brush-proof-dry.png'), 'For dry hair', 'The <i>Dry Brush</i>',
   'Boar bristles and nylon pins, for shine.', '', layout='split', split_at=600, bg='#2D2C2A', blend=True, pos='center 45%')),
 ('4-round-brush', s(ph('products/brush-round-solo-wall.png'), 'For the blowout', 'The <i>Round Brush</i>',
   'Natural boar bristles and a cork handle.', '', layout='split', split_at=600, light=True, bg='#CECAC6', blend=True, pos='center 50%')),
 ('5-attachment', s(ph('products/brush-on-hair-embossed.jpg'), 'Made for extensions', 'Skip the <i>attachment</i>',
   'Hold the hair just above it, then brush.', '', layout='top')),
 ('6-bundle', s(ph('products/brush-pair-dark.png'), 'Wet and dry', 'The brush <i>bundle</i>',
   'The Wet Brush and the Dry Brush, together.', '', layout='split', split_at=600, bg='#2A2928', blend=True, pos='center 40%')),
 ('7-clip-ins', s(ph('clip-in-sets/mint-julep.jpg'), 'Wear as much as you need', 'Reserve <i>Clip-Ins</i>',
   'Eight pieces of 100% virgin human hair.', '', layout='split', split_at=600, light=True, size='1500px auto', pos='52% 0%', bg='#F7F6F2')),
]
only = sys.argv[1] if len(sys.argv) > 1 else ''
for n, b in F:
    if only in n: render(OUT, n, b, css('hair'), 1080, 1920)
