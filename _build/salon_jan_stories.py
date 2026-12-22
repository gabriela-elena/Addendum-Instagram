#!/usr/bin/env python3
"""Addendum Salon: three new story days for the coming weeks (user, 2026-12-22: "make 3 new days"), in the same format
as the Wed 12/23 and Sat 12/26 stories. Topics come from last week's set (December booking, clip-ins at the salon) with
the holiday wording dropped, plus Color & Blonding. No CTAs. Covers get bigger text and dim .28. Wording from the salon
services page and the old story copy. Photos: Lauren Monet shoot, none used in this week's Salon stories.
Run:  python3 salon_jan_stories.py [filter]
"""
import os, sys, urllib.parse
import story_format
from story_format import story, css
from common import IG, render
story_format.SHOW_CTA = False
LMD = '/Users/lisahadesktop/Documents/AddendumHair/AddendumHair_Photos/Addendum_LaurenMonet/'
def shoot(name): return 'file://' + urllib.parse.quote(LMD + name)
def s(*a, **k): return story('salon', *a, **k)
DARK_BROWN = '#2A1E16'
COVER = dict(hpx=120, bpx=48, dim=.28)

def list_frame(items, bg=DARK_BROWN):
    """Items on one dark brown slide, smaller names, well spaced (as on the Sat 12/26 treatments slide)."""
    rows = ''.join(f'''<div style="margin-top:{0 if i == 0 else 160}px"><div class="lb" style="font-size:22px">{lab}</div>
      <div class="h" style="font-size:48px;margin-top:14px">{head}</div>
      <div class="p" style="font-size:32px;margin-top:14px;white-space:nowrap">{body}</div></div>''' for i, (lab, head, body) in enumerate(items))
    return f'''<div class="cv" style="background:{bg}"><div class="a" style="left:96px;right:96px;top:50%;transform:translateY(-50%)">{rows}</div></div>'''

def menu_frame(label, head, services, bg=DARK_BROWN):
    """The service menu on dark brown (restyled from last week's 'We begin with you' frame)."""
    rows = ''.join(f'<div class="h" style="font-size:52px;line-height:1.6">{x}</div>' for x in services)
    return f'''<div class="cv" style="background:{bg}"><div class="a" style="left:96px;right:96px;top:50%;transform:translateY(-50%)">
  <div class="lb">{label}</div><div class="h" style="font-size:96px;margin-top:22px">{head}</div><div style="margin-top:70px">{rows}</div></div></div>'''

DAYS = {
 'mon-2026-12-28': [
  ('1-january', s(shoot('Photo Jun 26 2026, 2 49 45 AM.jpg'), 'Addendum Salon · San Diego', 'January<br><i>at Addendum.</i>',
     'New year hair, done properly.', '', layout='low', pos='center 30%', **COVER)),
  ('2-extensions', s(shoot('Photo Jun 26 2026, 1 03 05 AM.jpg'), 'Extensions', 'Length, <i>tailored.</i>',
     'Made for your hair, your lifestyle and your goals.', '', layout='low', pos='center 30%')),
  ('3-menu', menu_frame('Now booking January', 'We begin <i>with you.</i>',
     ['Consultation', 'Extensions', 'Color &amp; Blonding', 'Treatments', 'Cuts', 'Blowouts &amp; Styling', 'Memberships'])),
  ('4-book', s(shoot('Photo Jun 26 2026, 12 39 39 AM.jpg'), 'January books are open', 'Book <i>with us.</i>',
     '', '', layout='low', pos='center 30%')),
 ],
 'wed-2026-12-30': [
  ('1-clip-ins', s(shoot('Photo Jun 26 2026, 3 11 33 AM.jpg'), 'Now at the salon', 'Reserve<br><i>Clip-Ins.</i>',
     '15 shades of 100% virgin human hair.', '', layout='low', pos='center', **COVER)),
  ('2-made-to-match', s(shoot('Photo Jun 26 2026, 1 26 44 AM.jpg'), 'Customized in the chair', 'Made <i>to match.</i>',
     'We match your color, then cut them in.', '', layout='low', pos='center 30%')),
  ('3-clip-ins', list_frame([
     ('Find your shade', 'Fifteen <i>shades.</i>', 'From the lightest blonde to black.'),
     ('Made to match', 'Color <i>matched.</i>', 'We can match your hair color to your clip-ins.'),
     ('Cut in', 'A seamless <i>blend.</i>', 'We cut them in so they blend with your hair.')])),
  ('4-pickup', s(shoot('Photo Jun 26 2026, 2 54 10 AM.jpg'), 'San Diego', 'Pick up <i>at the salon.</i>',
     'Order online, collect at Addendum.', '', layout='low', pos='center 30%')),
 ],
 'sat-2027-01-02': [
  ('1-color', s(shoot('Photo Jun 26 2026, 1 33 13 AM.jpg'), 'New year, new color', 'Color &amp;<br><i>Blonding.</i>',
     'Beautiful color starts with healthy hair.', '', layout='low', pos='center 30%', **COVER)),
  ('2-blonde', s(shoot('Photo Jun 26 2026, 1 25 32 AM.jpg'), 'Our most requested', 'Lived-in <i>blondes.</i>',
     'Soft, dimensional color, made for you.', '', layout='low', pos='center 30%')),
  ('3-color', list_frame([
     ('Blonde', 'Lived-in <i>Blondes.</i>', 'Balayage and highlights, soft and dimensional.'),
     ('Brunette', 'Dimensional <i>Brunettes.</i>', 'Rich depth and dimension for darker hair.'),
     ('Refresh', 'Root Touch Up <i>+ Clear Gloss.</i>', 'New growth refreshed, shine restored.'),
     ('Correct', 'Color <i>Correction.</i>', 'Every correction begins with a consultation.')])),
  ('4-book', s(shoot('Photo Jun 26 2026, 1 26 08 AM.jpg'), 'January books are open', 'Book <i>your color.</i>',
     '', '', layout='low', pos='center 30%')),
 ],
}
only = sys.argv[1] if len(sys.argv) > 1 else ''
for day, frames in DAYS.items():
    out = os.path.join(IG, 'addendum-salon', 'stories', day)
    for n, b in frames:
        if only in day + '/' + n: render(out, n, b, css('salon'), 1080, 1920)
