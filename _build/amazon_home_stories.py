#!/usr/bin/env python3
"""Addendum Hair stories built from the Amazon Store home page: its photos and headlines, in its order
(1080x1920, full-bleed photos, short lines). Run: python3 amazon_home_stories.py
"""
import os
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stories.py')).read()
exec(src.split('# ------------------------------------------------------------ Mon 12/14')[0])
exec('SCALE' + src.split('\nSCALE', 1)[1].split('for n, b in FRAMES')[0])
OUT = os.path.join(os.path.dirname(HERE), 'addendum-hair/stories/amazon-home'); os.makedirs(OUT, exist_ok=True)
SW = ["Bee's Knees", 'Prosecco', 'Mint Julep', 'Whiskey Sour', "Dark N' Stormy", 'Black Magic']
def sw(n):
    b = n.lower().replace("'", '').replace(' ', '-')
    return ph('shades/' + b + ('.jpg' if os.path.exists(os.path.join(PH, 'shades', b + '.jpg')) else '.png'))
grid = ''.join(f'<div style="background:url(\'{sw(n)}\') center/cover"></div>' for n in SW)
shade_frame = f'''<div class="cv dk"><div class="a" style="inset:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr)">{grid}</div>
  <div class="fade"></div><div class="a" style="left:80px;right:80px;bottom:300px">{text_block('The Menu', 'Find your shade', '', 130)}</div></div>'''
frame('1-hero', full(ph('duo-floor-wide.jpg'), 'Addendum Hair', 'Now on Amazon', pos='36% 12%', hpx=140))
frame('2-clip-ins', cta(full(ph('duo-hair-touch.jpg'), 'Reserve Collection Clip-Ins', 'Longer, fuller,<br>yours in minutes', pos='12% 22%', hpx=130), 'Shop clip-ins'))
frame('3-find-your-shade', cta(shade_frame, 'See the menu'))
frame('4-forest', f'<div class="cv"><div class="ph" style="background-image:url(\'{ph("forest.jpg")}\');background-position:22% center"></div></div>')
frame('5-double-shot', cta(full(ph('doubleshot-lime.jpg'), 'Double Shot Leave-In Cocktail', 'Made for all hair', pos='center', hpx=130), 'Shop Double Shot'))
frame('6-brushes', cta(full(ph('products/brushes-three-bristles.png'), 'The Brushes', 'Wet. Dry. Blowout.', pos='50% 40%', hpx=130), 'Shop brushes'))
frame('7-beads', cta(full(ph('beads-jars-closeup.jpg'), 'Install essentials', 'Silicone beads,<br>two sizes, 8 colors', pos='center', hpx=130), 'Shop beads'))
frame('8-thread', cta(full(ph('thread-spools-editorial.jpg'), 'Install essentials', 'Bonded nylon thread,<br>5 colors', pos='center', hpx=130), 'Shop thread'))
frame('9-glow-up', cta(full(ph('duo-close.jpg'), 'The effortless glow-up', 'Shop clip-ins', pos='center 30%', hpx=140), 'Shop on Amazon'))
for n, b in FRAMES: render(n, b)

# Photo-only versions, same crops, no text or fade (user, 2026-12-15)
def bare(img, pos): return f'<div class="cv"><div class="ph" style="background-image:url(\'{img}\');background-position:{pos}"></div></div>'
PHOTOS = [('1-hero', bare(ph('duo-floor-wide.jpg'), '36% 12%')), ('2-clip-ins', bare(ph('duo-hair-touch.jpg'), '12% 22%')),
  ('3-find-your-shade', f'<div class="cv"><div class="a" style="inset:0;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:repeat(3,1fr)">{grid}</div></div>'),
  ('4-forest', bare(ph('forest.jpg'), '22% center')), ('5-double-shot', bare(ph('doubleshot-lime.jpg'), 'center')),
  ('6-brushes', bare(ph('products/brushes-three-bristles.png'), '50% 40%')), ('7-beads', bare(ph('beads-jars-closeup.jpg'), 'center')), ('8-thread', bare(ph('thread-spools-editorial.jpg'), 'center')), ('9-glow-up', bare(ph('duo-close.jpg'), 'center 30%'))]
OUT = os.path.join(OUT, 'photos-only'); os.makedirs(OUT, exist_ok=True)
for n, b in PHOTOS: render(n, b)
