#!/usr/bin/env python3
"""Addendum Hair, week of 2026-12-21: stories (each frame has a CTA) and educational feed posts.

Same look as last week: cream/ink, Neue Haas Grotesk Display uppercase headlines, no lines, no logo, no yellow.
Facts come from the product pages in 3-Products/1-addendum (Double Shot, brushes, clip-ins).
Photos: the Lauren Monet shoot (4-Photos/2-Lauren-Monet-Shoot) plus the product photos.
Run:  python3 hair_week2.py [filter]
"""
import os, sys
from common import IG, HERE, esc, url, ph, render, LM_PH

OUT_S = os.path.join(IG, 'addendum-hair/stories/week-2026-12-21')
OUT_P = os.path.join(IG, 'addendum-hair/posts/week-2026-12-21')
def lm(n): return url(LM_PH, n + '.jpg')

def css(w, h): return f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{w}px;height:{h}px;overflow:hidden}}
body{{font-family:'neue-haas-grotesk-display','Helvetica Neue',Arial,sans-serif;font-weight:400;color:#111110;background:#F6F4EF;-webkit-font-smoothing:antialiased}}
.cv{{position:relative;width:{w}px;height:{h}px;overflow:hidden}}
.a{{position:absolute}}
.ph{{position:absolute;inset:0;background-size:cover;background-position:center}}
.lb{{letter-spacing:.2em;text-transform:uppercase;line-height:1.5;color:#6E6A63}}
.h{{text-transform:uppercase;letter-spacing:.005em;line-height:1.02;font-weight:400}}
.p{{line-height:1.36;color:#2B2925}}
.dk{{color:#F6F4EF}}.dk .lb{{color:rgba(246,244,239,.8)}}.dk .p{{color:#F0EEE9}}
.ink{{background:#111110;color:#F6F4EF}}.ink .lb{{color:rgba(246,244,239,.6)}}.ink .p{{color:#E9E6DF}}
.fade{{position:absolute;left:0;right:0;bottom:0;height:62%;background:linear-gradient(to top,rgba(17,17,16,.85) 0%,rgba(17,17,16,.5) 45%,rgba(17,17,16,0) 100%)}}
.cta{{font-size:28px;letter-spacing:.2em;text-transform:uppercase;font-weight:500;white-space:nowrap}}
.n{{display:none}}
"""
STORIES, POSTS = [], []

# ---------------------------------------------------------------- story templates (1080x1920)
CTA_TOP = 1500  # link sticker goes just under the CTA line
def cta(text): return f'<div class="a cta" style="left:80px;top:{CTA_TOP}px">{esc(text)}&nbsp;&nbsp;↓</div>'
def tb(label, head, body, hpx=70):
    return (f'<div class="lb" style="font-size:28px">{label}</div><div class="h" style="font-size:{hpx}px;margin-top:22px">{head}</div>'
            + (f'<div class="p" style="font-size:42px;margin-top:30px">{body}</div>' if body else ''))

def s_full(img, label, head, body, link, pos='center'):
    """Full-bleed photo (fine to the top), text above the CTA."""
    return f'''<div class="cv dk"><div class="ph" style="background-image:url('{img}');background-position:{pos}"></div><div class="fade"></div>
  <div class="a" style="left:80px;right:80px;bottom:500px">{tb(label, head, body)}</div>{cta(link)}</div>'''

def s_card(img, label, head, body, link, fit='cover', pos='center', imgh=860, bg='#F6F4EF'):
    """Cream frame: photo from y=200 (top kept clear), text and CTA below."""
    return f'''<div class="cv" style="background:#F6F4EF"><div class="a" style="left:0;right:0;top:200px;height:{imgh}px;background:{bg} url('{img}') {pos}/{fit} no-repeat"></div>
  <div class="a" style="left:80px;right:80px;top:{200 + imgh + 60}px">{tb(label, head, body)}</div>{cta(link)}</div>'''

def s_ink(label, head, body, link):
    return f'''<div class="cv ink"><div class="a" style="left:80px;right:80px;top:330px">{tb(label, head, body)}</div>{cta(link)}</div>'''

def story(name, body): STORIES.append((name, body))

# Mon 12/21: Double Shot
DS = 'Shop Double Shot'
story('1-mon-1-made-for-extensions', s_full(lm('ds-drops'), 'Double Shot', 'Made for extensions',
      'Extensions never get the natural oils from your scalp. Double Shot puts that moisture back.', DS))
story('1-mon-2-how-to-pour', s_card(lm('ds-pour'), 'How to pour it', 'Towel-dried, mid-lengths to ends',
      'Work it through before you style. Use it daily as a leave-in.', DS, pos='center 40%'))
story('1-mon-3-color', s_full(lm('ds-dark'), 'Color, protected', 'Keeps color vibrant',
      'Built-in UV-blocking minerals help slow fading.', DS))

# Tue 12/22: Which brush does what
BR = 'Shop the brushes'
story('2-tue-1-wet-brush', s_full(lm('wet-brush'), 'Wet brush · For wet hair', 'Detangle fast',
      'Fine rows of stainless steel bristles polish as they go.', BR))
story('2-tue-2-dry-brush', s_card(lm('dry-brush'), 'Dry brush · For dry hair', 'Smooth and shine',
      'Boar bristles blended with nylon pins detangle, smooth and add shine.', BR))
story('2-tue-3-attachment', s_full(lm('brush-in-hair'), 'Made for extensions', 'Never brush the attachment',
      'Hold the hair just above it, and brush from there.', BR))

# Wed 12/23: The Reserve Round Brush + last-minute gift
story('3-wed-1-round-brush', s_full(lm('round-brush'), 'The Reserve Round Brush', 'For the blowout',
      'Handmade with 100% natural boar bristles for smoothing and shine.', 'Shop the round brush'))
story('3-wed-2-cork', s_card(lm('round-cork'), 'The handle', 'Renewable cork',
      'Stays light in your hand, blowout after blowout.', 'Shop the round brush'))
story('3-wed-3-gift', s_full(lm('flatlay'), 'Last-minute gift', 'The brush bundle',
      'The Dry Brush and the Wet Brush together, so they have the right one for either.', 'Shop the bundle'))

# Sat 12/26: Clip-ins for New Year's
CI = 'Shop clip-ins'
story('4-sat-1-nye', s_full(ph('about/story-hero.png'), 'Reserve Clip-Ins', 'New Year’s Eve, all eight',
      'Three pieces for everyday. All eight for full glam.', CI, pos='center 20%'))
story('4-sat-2-custom', s_card(ph('on-hair/monte-carlo.png'), 'Make them yours', 'Cut and toned to match',
      'A stylist can blend them into your haircut, or deepen the tone and add a root.', CI, fit='contain', bg='#F6F5F2'))
story('4-sat-3-test', s_card(ph('clip-in-pieces/bees-knees.jpg'), 'Not sure of your shade?', 'Test the 8th piece',
      'It’s packed separately, so you can check the match before opening the main bag.', CI, fit='contain', bg='#F6F5F2'))

# Sun 12/27: Post-holiday reset
story('5-sun-1-reset', s_full(lm('hair-blend'), 'The post-holiday reset', 'Three habits',
      'For extensions that stay soft and last.', 'Shop the routine'))
story('5-sun-2-leave-in', s_card(lm('ds-pump'), '01 · Moisture', 'A daily leave-in',
      'Double Shot, mid-lengths to ends, on towel-dried hair.', DS, pos='center 30%'))
story('5-sun-3-brush', s_card(lm('brush-pins'), '02 + 03 · Brush and heat', 'Brush gently, low heat',
      'Detangle from the ends up. Heat protection and the lowest heat that works.', BR))

# ---------------------------------------------------------------- posts (1080x1350)
def p_photo(img, pos='center'):
    """Full photo, no text: for a clean grid."""
    return f'''<div class="cv"><div class="ph" style="background-image:url('{img}');background-position:{pos}"></div></div>'''

def p_step(img, label, num, head, body, fit='cover', pos='center', bg='#F6F4EF'):
    pic = f'''<div class="a" style="left:0;right:0;top:0;height:860px;background:{bg} url('{img}') {pos}/{fit} no-repeat"></div>''' if img else ''
    top = 860 if img else 0
    return f'''<div class="cv">{pic}<div class="n" style="{'color:#F6F4EF' if img and fit == 'cover' else ''}">{num}</div>
  <div class="a" style="left:72px;right:72px;top:{top}px;bottom:0;display:flex;flex-direction:column;justify-content:flex-start;padding-top:64px"><div><div class="lb" style="font-size:22px">{label}</div>
  <div class="h" style="font-size:52px;margin-top:18px">{head}</div>
  <div class="p" style="font-size:34px;margin-top:22px">{body}</div></div></div></div>'''

def post(name, body): POSTS.append((name, body))

# Mon: Why extensions need a leave-in (carousel, photo cover with no text)
L = 'Why extensions need a leave-in'
post('1-mon-leave-in-1', p_photo(lm('ds-bottle'), pos='35% center'))
post('1-mon-leave-in-2', p_step(lm('hair-light'), L, '01 / 03', 'No scalp oils',
     'Extensions can’t pull moisture from your scalp, so they dry out faster than your own hair.'))
post('1-mon-leave-in-3', p_step(lm('ds-pour'), L, '02 / 03', 'Put it back',
     'Work Double Shot through towel-dried hair, mid-lengths to ends, before you style.', pos='center 40%'))
post('1-mon-leave-in-4', p_step(lm('ds-drops'), L, '03 / 03', 'What changes',
     'Instant slip and softness after first use. Less breakage and more shine after 2–4 weeks.'))

# Wed: full photo, no text
post('2-wed-dry-brush', p_photo(lm('dry-brush')))

# Sat: Brushing extensions the right way (carousel)
L = 'Brushing extensions'
post('3-sat-brushing-1', p_photo(lm('brush-in-hair'), pos='center 40%'))
post('3-sat-brushing-2', p_step(lm('wet-brush'), L, '01 / 03', 'Right brush, right time',
     'Wet brush on wet hair. Dry brush once it’s dry.', pos='center 40%'))
post('3-sat-brushing-3', p_step(lm('brush-pins'), L, '02 / 03', 'Ends first',
     'Detangle from the ends upward, holding the hair at the top.'))
post('3-sat-brushing-4', p_step(lm('round-brush'), L, '03 / 03', 'Skip the attachment',
     'Hold the hair just above it and never brush directly on it.', pos='center 35%'))

# Sun: full photo, no text
post('4-sun-hair', p_photo(lm('hair-blend')))

only = sys.argv[1] if len(sys.argv) > 1 else ''
for n, b in STORIES:
    if only in n: render(OUT_S, n, b, css(1080, 1920), 1080, 1920)
for n, b in POSTS:
    if only in n: render(OUT_P, n, b, css(1080, 1350), 1080, 1350)
