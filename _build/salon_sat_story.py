#!/usr/bin/env python3
"""Addendum Salon story for Sat 12/26/2026 (3 frames, 1080x1920), editorial story format (story_format.py, Salon type).
No CTAs: the user schedules it. Idea from the user: gloss, treatment and trim ideas for a fresh start; pick four for
the month, one a week. Photos: Lauren Monet shoot, not used in this week's Salon stories.
Run:  python3 salon_sat_story.py [filter]
"""
import os, sys
import story_format
from story_format import story, css
from common import IG, url, render, SALON_PH, LM_PH
story_format.SHOW_CTA = False
OUT = os.path.join(IG, 'addendum-salon/stories/sat-2026-12-26')
def s(*a, **k): return story('salon', *a, **k)
DARK_BROWN = '#2A1E16'

def treatments_frame(items, bg=DARK_BROWN):
    """All treatments on one dark brown slide, smaller type (user, 2026-12-22)."""
    rows = ''.join(f'''<div style="margin-top:{0 if i == 0 else 200}px"><div class="lb" style="font-size:22px">{lab}</div>
      <div class="h" style="font-size:48px;margin-top:14px">{head}</div>
      <div class="p" style="font-size:32px;margin-top:14px;white-space:nowrap">{body}</div></div>''' for i, (lab, head, body) in enumerate(items))
    return f'''<div class="cv" style="background:{bg}"><div class="a" style="left:96px;right:96px;top:50%;transform:translateY(-50%)">{rows}</div></div>'''

def type_frame(label, head, body, bg=DARK_BROWN):
    """Text only on a solid dark brown background (user, 2026-12-22: one frame per treatment)."""
    return f'''<div class="cv" style="background:{bg}"><div class="a" style="left:96px;right:96px;top:50%;transform:translateY(-50%)">
  <div class="lb">{label}</div><div class="h">{head}</div><div style="margin-top:30px"><div class="p" style="white-space:nowrap">{body}</div></div></div></div>'''

F = [
 ('1-fresh-start', s(url(SALON_PH, 'lm-blowout.jpg'), 'New year, healthy hair', 'A fresh <i>start.</i>',
   'Healthy hair starts at Addendum.', '', layout='low', pos='center 20%', hpx=120, bpx=48, dim=.28)),
 ('2-one-a-week', s(url(LM_PH, 'hair-light.jpg'), 'Treatments we love', 'Polish. Treat. <i>Smooth.</i>',
   'The Hair Polish, Hair Botox or a Milbon treatment.', '', layout='low', pos='center')),
 ('3-treatments', treatments_frame([
   ('For strength', 'Hair <i>Botox.</i>', 'Restores moisture and shine. Lasts up to four weeks.'),
   ('For shine', 'The Hair <i>Polish.</i>', 'Smooth, glossy lengths after the holidays.'),  # CONFIRM: no description on the services page
   ('For frizz', 'Keratin <i>Smoothing.</i>', 'Smoother, softer hair with far less frizz.'),
   ('Made for your hair', 'Milbon <i>Treatment.</i>', 'A treatment tailored to what your hair needs.')])),
 ('4-book', s(url(SALON_PH, 'lm-cut-blend.jpg'), 'January books are open', 'Start the year <i>right.</i>',
   'Book through the link in our bio.', '', layout='low', pos='center 25%')),
]
only = sys.argv[1] if len(sys.argv) > 1 else ''
for n, b in F:
    if only in n: render(OUT, n, b, css('salon'), 1080, 1920)
