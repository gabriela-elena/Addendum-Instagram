#!/usr/bin/env python3
"""Addendum Hair clip-in stories (1080x1920), 2026-12-22, in the editorial story format (story_format.py, Hair type).
No CTAs (the user adds them), one-line text (cover can be two), no count on the cover, text only on clear or readable areas.
Photos: real product shots and the confirmed blonde-in-denim model shot only (no AI on-hair renders).
Facts: 8 pieces, 15 shades, 100% virgin human hair, aligned cuticles, no silicone coating, 8th piece packed separately,
up to a year with care (hair_week2.py, clip-in product pages). Leave the 22" length out until the user says.
Run:  python3 hair_clipin_stories.py [filter]
"""
import os, sys
import story_format
from story_format import story, css
from common import IG, HERE, ph, url, render
story_format.SHOW_CTA = False
OUT = os.path.join(IG, 'hair-stories-clip-ins')
def s(*a, **k): return story('hair', *a, **k)

def side_by_side(img, label, head, body, bg):
    """Text on the left, a single tall piece on the right (user, 2026-12-22)."""
    return f'''<div class="cv lt" style="background:{bg}">
  <div class="a" style="left:560px;right:0;top:0;bottom:0;background:{bg} url('{img}') 50% 50%/auto 1880px no-repeat"></div>
  <div class="a" style="left:96px;width:560px;top:50%;transform:translateY(-50%)"><div class="lb">{label}</div><div class="h">{head}</div>
  <div style="margin-top:50px"><div class="p" style="white-space:nowrap">{body}</div></div></div></div>'''

F = [
 ('1-clip-ins', s(ph('blonde-denim.png'), 'Addendum Hair', 'Reserve<br><i>Clip-Ins</i>',
   'Instant length, no commitment.', '', layout='low', pos='center 20%', hpx=108, bpx=46)),
 ('2-shades', s(ph('shades/mai-tai.png'), 'Find your match', 'Fifteen <i>shades</i>',
   'From the lightest blonde to black.', '', layout='top', pos='center')),
 ('3-your-way', s(ph('clip-in-sets/mai-tai.jpg'), 'Wear as much as you need', 'Three or <i>all</i>',
   'Three for every day, all for full volume.', '', layout='split', split_at=480, light=True, bg='#F7F6F2', size='1500px auto', pos='52% 0%')),
 ('4-day-night', s(ph('clip-in-sets/black-magic.jpg'), 'Clip in, clip out', 'All day, <i>not all night</i>',
   'Wear them all day, take them out at night.', '', layout='low', size='2800px auto', pos='50% 19%', bg='#F5F4F0')),
 ('5-test-piece', side_by_side(ph('clip-in-pieces-white/dark-n-stormy.png'), 'Not sure of your shade?', 'Test the<br><i>8th piece</i>',
   'Check your match first.', bg='#FFFFFF')),
 ('6-quality', s(ph('shades/black-velvet.png'), 'Reserve quality', 'No silicone <i>coating</i>',
   'Aligned cuticles that move like your own.', '', layout='low', light=True, pos='center 20%')),
 ('7-care', s(ph('products/doubleshot-editorial-lying.jpg'), 'Make them last', 'Up to a <i>year</i>',
   'With a daily leave-in and gentle brushing.', '', layout='top', light=True, pos='center 60%')),
 ('8-shop', s(ph('clipins-set.jpg'), 'Addendum Hair', 'Shop <i>Clip-Ins</i>',
   'Find your shade online.', '', layout='split', split_at=620, light=True, bg='#F4F3EF', pos='center 0%')),
]
only = sys.argv[1] if len(sys.argv) > 1 else ''
for n, b in F:
    if only in n: render(OUT, n, b, css('hair'), 1080, 1920)
