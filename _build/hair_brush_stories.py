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
   'Brushes, care and tools for extensions.', '', layout='split', split_at=720, light=True, bg='#ACADB1', blend=True, size='2200px auto', pos='53% 42%', hpx=108, bpx=46)),
 ('2-wet-dry', s(ph('products/brush-pair-dark.png'), 'Detangle and smooth', 'Wet + <i>Dry Brush</i>',
   'Sold alone or as a set.', '', layout='split', split_at=600, bg='#2A2928', blend=True, pos='center 40%')),
 ('3-round-brush', s(url(HERE, 'assets', 'round-brush-concrete.jpg'), 'For the blowout', 'The <i>Round Brush</i>',
   'Natural boar bristles and a cork handle.', '', layout='top', light=True, size='1500px auto', pos='50% 0%')),
 ('4-double-shot', s(ph('products/doubleshot-product-3.jpg'), 'For the one with extensions', 'Double <i>Shot</i>',
   'The leave-in made for extensions.', '', layout='top', light=True, pos='center 60%', text_top=230)),
 ('5-install-kit', s(ph('products/tools/case-closed-linen.jpg'), 'For the stylist', 'Installation <i>Tool Kit</i>',
   'Every essential install tool, in one case.', '', layout='split', split_at=640, light=True, bg='#EEEDE9', blend=True, pos='center')),
 ('6-clip-ins', s(ph('clip-in-sets/old-fashioned.jpg'), 'Wear as much as you need', 'Reserve <i>Clip-Ins</i>',
   'Eight pieces of 100% virgin human hair.', '', layout='mid', size='2300px auto', pos='52% 21%', bg='#F5F4F0')),
 ('7-shop', s(ph('products/brush-on-hair-embossed.jpg'), 'Addendum Hair', 'Shop <i>Addendum</i>',
   'Brushes, clip-ins and care for extensions.', '', layout='top')),
]
only = sys.argv[1] if len(sys.argv) > 1 else ''
for n, b in F:
    if only in n: render(OUT, n, b, css('hair'), 1080, 1920)
