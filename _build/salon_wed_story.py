#!/usr/bin/env python3
"""Addendum Salon story for Wed 12/23/2026: blowouts only (4 frames, 1080x1920), same format as salon_sat_story.py.
No CTAs (the user schedules it). Wording from the salon services page (Signature Blowouts, Blowout Memberships).
Photos: Lauren Monet shoot, not used in this week's Salon stories. Cover gets bigger text and dim .28 (user rule).
Run:  python3 salon_wed_story.py [filter]
"""
import os, sys, urllib.parse
import story_format
from story_format import story, css
from common import IG, PH, url, render
story_format.SHOW_CTA = False
OUT = os.path.join(IG, 'salon-stories-wed-2026-12-23')
LMD = '/Users/lisahadesktop/Documents/AddendumHair/AddendumHair_Photos/Addendum_LaurenMonet/'
def shoot(name): return 'file://' + urllib.parse.quote(LMD + name)
def s(*a, **k): return story('salon', *a, **k)
DARK_BROWN = '#2A1E16'

def list_frame(items, bg=DARK_BROWN):
    """All items on one dark brown slide, smaller names, well spaced (same as the Sat 12/26 treatments slide)."""
    rows = ''.join(f'''<div style="margin-top:{0 if i == 0 else 200}px"><div class="lb" style="font-size:22px">{lab}</div>
      <div class="h" style="font-size:48px;margin-top:14px">{head}</div>
      <div class="p" style="font-size:32px;margin-top:14px;white-space:nowrap">{body}</div></div>''' for i, (lab, head, body) in enumerate(items))
    return f'''<div class="cv" style="background:{bg}"><div class="a" style="left:96px;right:96px;top:50%;transform:translateY(-50%)">{rows}</div></div>'''

def photo_type_frame(img, label, head, body, dim=.62):
    """Hair swatch photo under a dark overlay, text centered (user, 2026-12-22)."""
    return f'''<div class="cv"><div class="a" style="inset:0;background:url('{img}') center/cover"></div>
  <div class="a" style="inset:0;background:rgba(28,23,18,{dim})"></div>
  <div class="a" style="left:96px;right:96px;top:50%;transform:translateY(-50%)">
  <div class="lb">{label}</div><div class="h">{head}</div><div style="margin-top:30px"><div class="p" style="white-space:nowrap">{body}</div></div></div></div>'''

SERIF = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:opsz,wght@6..96,400&display=swap">'

def stacked_lines_frame(img, lines, size='3000px auto', pos='50% 100%', dim=.38):
    """Centered lines in a thin high-contrast serif over a dark photo (from the user's mock-up, 2026-12-22)."""
    rows = ''.join(f'<div style="margin-top:{0 if i == 0 else 150}px">{t}</div>' for i, t in enumerate(lines))
    return f'''<div class="cv"><div class="a" style="inset:0;background:#1C1712 url('{img}') {pos}/{size} no-repeat"></div>
  <div class="a" style="inset:0;background:rgba(28,23,18,{dim})"></div>
  <div class="a" style="left:20px;right:20px;top:50%;transform:translateY(-50%);text-align:center;white-space:nowrap;font-family:'EB Garamond',Georgia,serif;font-weight:400;font-size:120px;letter-spacing:-.015em;line-height:1;color:#F4F1EA">{rows}</div></div>'''

def centered_paragraph_frame(img, head, para, dim=.62):
    """Centered headline and a centered paragraph over a darkened photo (user, 2026-12-22)."""
    return f'''<div class="cv"><div class="a" style="inset:0;background:url('{img}') center/cover"></div>
  <div class="a" style="inset:0;background:rgba(28,23,18,{dim})"></div>
  <div class="a" style="left:110px;right:110px;top:50%;transform:translateY(-50%);text-align:center">
  <div class="h" style="font-size:104px">{head}</div>
  <div class="p" style="font-size:42px;line-height:1.45;margin-top:56px">{para}</div></div></div>'''

def type_frame(label, head, body, bg=DARK_BROWN):
    """Text only on the dark brown background."""
    return f'''<div class="cv" style="background:{bg}"><div class="a" style="left:96px;right:96px;top:50%;transform:translateY(-50%)">
  <div class="lb">{label}</div><div class="h">{head}</div><div style="margin-top:30px"><div class="p" style="white-space:nowrap">{body}</div></div></div></div>'''

F = [
 ('1-blowout', s(shoot('Photo Jun 26 2026, 2 46 52 AM.jpg'), 'One of life’s little luxuries', 'The Signature<br><i>Blowout.</i>',
   'Fresh, polished and ready for the week.', '', layout='low', pos='center 30%', hpx=120, bpx=48, dim=.28)),
 ('2-your-style', s(shoot('Photo Jun 26 2026, 2 04 49 AM.jpg'), 'Made for your hair', 'Sleek, soft or <i>volume.</i>',
   'Every blowout is tailored to the style you love.', '', layout='low', pos='center 30%')),
 ('3-freshly-washed', stacked_lines_frame(url(PH, 'clip-in-sets', 'rob-roy.jpg'), ['Freshly Washed', 'Professionally Styled', 'Effortlessly Polished'], size='5000px auto', pos='46% 52%')),
 ('4-memberships', centered_paragraph_frame(shoot('Photo May 03 2026, 6 37 50 AM.jpg'), 'Blowout<br><i>Memberships.</i>',
   'Luxury shouldn’t be reserved for special occasions. Four blowouts every month, for freshly washed, professionally styled hair every week.')),
 ('5-book', s(shoot('Photo Jun 26 2026, 2 08 54 AM.jpg'), 'Luxury, every week', 'Book your <i>blowout.</i>',
   'Book through the link in our bio.', '', layout='low', pos='center 30%')),
]
only = sys.argv[1] if len(sys.argv) > 1 else ''
for n, b in F:
    if only in n: render(OUT, n, b, css('salon'), 1080, 1920)
