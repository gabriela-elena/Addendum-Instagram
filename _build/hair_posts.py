#!/usr/bin/env python3
"""Addendum Hair feed posts for the week of 2026-12-14: 4 educational carousels, 1080x1350 (4:5).

Covers are photo-first with little text, so the grid stays clean. The inside slides teach.
Copy comes from the clip-in product pages (how to wear, in detail, FAQ).
Run:  python3 hair_posts.py [filter]
"""
import os, sys
from common import IG, CLIP, HERE, esc, url, ph, render, LM_PH

OUT = os.path.join(IG, 'addendum-hair/posts/week-2026-12-14')
W, H = 1080, 1350
CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{font-family:'neue-haas-grotesk-display','Helvetica Neue',Arial,sans-serif;font-weight:400;color:#111110;background:#F6F4EF;-webkit-font-smoothing:antialiased}
.cv{position:relative;width:1080px;height:1350px;overflow:hidden}
.a{position:absolute}
.ph{position:absolute;inset:0;background-size:cover;background-position:center}
.lb{font-size:22px;letter-spacing:.2em;text-transform:uppercase;line-height:1.5;color:#6E6A63}
.h{text-transform:uppercase;letter-spacing:.005em;line-height:1.02;font-weight:400}
.p{font-size:34px;line-height:1.38;color:#2B2925}
.mo{font-family:'DM Mono',ui-monospace,monospace;text-transform:uppercase;letter-spacing:.08em}
.dk{color:#F6F4EF}.dk .lb{color:rgba(246,244,239,.8)}
.fade{position:absolute;left:0;right:0;bottom:0;height:560px;background:linear-gradient(to top,rgba(17,17,16,.6),rgba(17,17,16,0))}
.n{display:none}
"""
POSTS = []
def slide(name, body): POSTS.append((name, body))

def cover(img, label, head, pos='center'):
    """Grid cover: full photo, small label and short title bottom-left."""
    return f'''<div class="cv dk"><div class="ph" style="background-image:url('{img}');background-position:{pos}"></div><div class="fade"></div>
  <div class="a" style="left:72px;right:72px;bottom:72px"><div class="lb">{label}</div>
  <div class="h" style="font-size:50px;margin-top:14px">{head}</div></div></div>'''

def step(img, label, num, head, body, fit='cover', pos='center', imgh=860, bg='#F6F4EF'):
    """Teaching slide: photo on top, one idea centred in the space underneath."""
    pic = f'''<div class="a" style="left:0;right:0;top:0;height:{imgh}px;background:{bg} url('{img}') {pos}/{fit} no-repeat"></div>''' if img else ''
    top = imgh if img else 0
    return f'''<div class="cv">{pic}<div class="n" style="{'color:#F6F4EF' if img and fit == 'cover' else ''}">{num}</div>
  <div class="a" style="left:72px;right:72px;top:{top}px;bottom:0;display:flex;flex-direction:column;justify-content:flex-start;padding-top:64px"><div><div class="lb">{label}</div>
  <div class="h" style="font-size:52px;margin-top:18px">{head}</div>
  <div class="p" style="margin-top:22px">{body}</div></div></div></div>'''

def lm(n): return url(LM_PH, n + '.jpg')
def closeup(n): return url(CLIP, 'square-clip-closeup-photos', n + '-clip-closeup.jpg')

# ---------------------------------------------------------------- Mon 12/14: How to clip in
L = 'How to clip in'
slide('1-mon-how-to-clip-in-1', cover(closeup('pina-colada'), 'Reserve Clip-Ins', L, pos='center top'))
slide('1-mon-how-to-clip-in-2', step(ph('weft-install.jpg'), L, '01 / 03', 'Section',
      'Start with dry, detangled hair. Part horizontally near the nape and clip the hair above out of the way.', pos='center 30%'))
slide('1-mon-how-to-clip-in-3', step(closeup('the-godfather'), L, '02 / 03', 'Clip',
      'Choose a piece that fits. Open the clips, secure near the roots without pulling, and snap closed.', pos='center top'))
slide('1-mon-how-to-clip-in-4', step(lm('hair-blend'), L, '03 / 03', 'Build and blend',
      'Work upward: wider pieces across the back, smaller at the sides. Leave enough hair to cover the clips.'))

# ---------------------------------------------------------------- Wed 12/16: Memberships
L = 'Addendum Memberships'
def tier(img, name, price, line, num, fit='cover', pos='center', bg='#F6F4EF', dark=False):
    """One tier per slide: photo on top, name and price, one line."""
    ink = 'background:#111110;color:#F6F4EF' if dark else ''
    return f'''<div class="cv" style="{ink}"><div class="a" style="left:0;right:0;top:0;height:860px;background:{bg} url('{img}') {pos}/{fit} no-repeat"></div>
  <div class="n" style="color:#F6F4EF">{num}</div>
  <div class="a" style="left:72px;right:72px;top:860px;bottom:0;display:flex;flex-direction:column;justify-content:flex-start;padding-top:64px"><div>
  <div class="lb" style="{'color:rgba(246,244,239,.65)' if dark else ''}">{L}</div>
  <div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:18px"><div class="h" style="font-size:52px">{name}</div><div style="font-size:34px">{price}</div></div>
  <div class="p" style="margin-top:22px;{'color:#E9E6DF' if dark else ''}">{line}</div></div></div></div>'''
slide('2-wed-memberships-1', cover(ph('bronde-long.png'), L, 'Pick your pour', pos='center 25%'))
slide('2-wed-memberships-2', tier(ph('clip-in-sets/whiskey-sour.jpg'), 'Happy Hour', '$29 / mo',
      '5% off all hair, free standard shipping on every order and a birthday gift.', '01 / 04', fit='contain', bg='#F6F5F2'))
slide('2-wed-memberships-3', tier(lm('hair-light'), 'Reserve', '$109 / mo',
      'Your full $109 banks as hair credit, plus 10% off all hair. That’s $1,453 in hair a year.', '02 / 04', dark=True))
slide('2-wed-memberships-4', tier(lm('ds-bottle'), 'Top Shelf', '$229 / mo',
      'Your full $229 banks as hair credit, plus 15% off and a free Double Shot every year. That’s $3,233 in hair a year.', '03 / 04', pos='35% center'))
slide('2-wed-memberships-5', f'''<div class="cv" style="background:#111110;color:#F6F4EF"><div class="n" style="color:rgba(246,244,239,.65)">04 / 04</div>
  <div class="a" style="left:72px;right:72px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center"><div>
  <div class="lb" style="color:rgba(246,244,239,.65)">Reserve and Top Shelf</div>
  <div class="h" style="font-size:72px;margin-top:20px">Your credit<br>never expires</div>
  <div class="p" style="margin-top:26px;color:#E9E6DF">Hair credit banks every month and stays yours, even if you cancel. Billed monthly. Cancel anytime.</div></div></div></div>''')

# ---------------------------------------------------------------- Thu 12/17: Clip-in facts
L = 'Clip-in facts'
def fact(img, num, big, line, fit='contain', pos='center', bg='#F6F5F2'):
    """One fact per slide: a big figure, one line, a photo on top."""
    return f'''<div class="cv"><div class="a" style="left:0;right:0;top:0;height:780px;background:{bg} url('{img}') {pos}/{fit} no-repeat"></div>
  <div class="n" style="{'color:#F6F4EF' if fit == 'cover' else ''}">{num}</div>
  <div class="a" style="left:72px;right:72px;top:780px;bottom:0;display:flex;flex-direction:column;justify-content:flex-start;padding-top:56px"><div><div class="lb">{L}</div>
  <div class="h" style="font-size:110px;margin-top:12px">{big}</div>
  <div class="p" style="margin-top:18px">{line}</div></div></div></div>'''
slide('2b-thu-clip-in-facts-1', cover(ph('clipins-flatlay.jpg'), 'Reserve Clip-Ins', L, pos='center 30%'))
slide('2b-thu-clip-in-facts-2', fact(ph('clip-in-sets/bees-knees.jpg'), '01 / 06', '18”', 'Of 100% virgin human hair, with aligned cuticles and no silicone coating.'))
slide('2b-thu-clip-in-facts-3', fact(ph('clip-in-sets/the-godfather.jpg'), '02 / 06', '8 pieces', 'Three for everyday fullness, more for volume, all eight for full glam.'))
slide('2b-thu-clip-in-facts-4', fact(ph('clip-in-sets/prosecco.jpg'), '03 / 06', '120 g', 'Of hair in every set.'))
slide('2b-thu-clip-in-facts-5', fact(ph('clip-in-pieces/mai-tai.jpg'), '04 / 06', 'Piece no. 8', 'Packed separately, so you can test the shade before opening the main bag.'))
slide('2b-thu-clip-in-facts-6', fact(ph('shades/mint-julep.jpg'), '05 / 06', '15 shades', 'Each one named after a cocktail, from Bee’s Knees to Black Magic.', fit='cover'))
slide('2b-thu-clip-in-facts-7', fact(ph('hair-curl.jpg'), '06 / 06', '1 year', 'Of wear with proper care.', fit='cover'))

# ---------------------------------------------------------------- Fri 12/18: Four ways to wear extensions
L = 'Four ways to wear extensions'
slide('3-fri-four-ways-1', cover(ph('method-wefts.jpg'), 'Addendum Hair', L, pos='center 35%'))
slide('3-fri-four-ways-2', step(ph('clipins-set.jpg'), L, '01 / 04', 'Clip-ins',
      'Clip them in and out yourself, whenever you want. No appointment needed.', fit='contain', bg='#F6F5F2'))
slide('3-fri-four-ways-3', step(ph('method-tapes.jpg'), L, '02 / 04', 'Tape',
      'Redefined Tape comes in 12-inch sheets, used single or double sided. Ideal for hybrid installs.'))
slide('3-fri-four-ways-4', step(ph('method-ktips.jpg'), L, '03 / 04', 'K-Tips',
      'Fused one by one with a small keratin bond, so they move the most like your own hair.', pos='center 30%'))
slide('3-fri-four-ways-5', step(lm('salon-wefts'), L, '04 / 04', 'Wefts',
      'Installed in rows for length and volume. The Redefined Weft can be cut anywhere along its width.', pos='center 40%'))

# ---------------------------------------------------------------- Sun 12/20: Extension care
L = 'Extension care'
slide('4-sun-extension-care-1', cover(lm('flatlay'), 'Double Shot and the brushes', L, pos='center 40%'))
slide('4-sun-extension-care-2', step(lm('ds-pour'), L, '01 / 04', 'Double Shot',
      'Your scalp’s oils never reach extension hair. Work Double Shot through towel-dried hair, mid-lengths to ends.', pos='center 40%'))
slide('4-sun-extension-care-3', step(lm('wet-brush'), L, '02 / 04', 'The Wet Brush',
      'Fine rows of stainless steel bristles detangle wet hair fast and polish as they go.', pos='center 40%'))
slide('4-sun-extension-care-4', step(lm('dry-brush'), L, '03 / 04', 'The Dry Brush',
      'Boar bristles blended with nylon pins detangle, smooth and add shine once hair is dry.'))
slide('4-sun-extension-care-5', step(lm('brush-in-hair'), L, '04 / 04', 'Ends first',
      'Brush from the ends upward. Hold the hair just above the attachment and never brush directly on it.', pos='center 40%'))

only = sys.argv[1] if len(sys.argv) > 1 else ''
for n, b in POSTS:
    if only in n: render(OUT, n, b, CSS, W, H)
