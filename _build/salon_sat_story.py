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
OUT = os.path.join(IG, 'salon-stories-sat-2026-12-26')
def s(*a, **k): return story('salon', *a, **k)

F = [
 ('1-fresh-start', s(url(SALON_PH, 'lm-blowout.jpg'), 'New year, healthy hair', 'A fresh <i>start.</i>',
   'Gloss, treatment and trim ideas for January.', '', layout='low', pos='center 20%')),
 ('2-one-a-week', s(url(LM_PH, 'hair-light.jpg'), 'One a week', 'Gloss. Treat. <i>Trim.</i>',
   'Pick four for the month, one each week.', '', layout='low', pos='center')),
 ('3-book', s(url(SALON_PH, 'lm-cut-blend.jpg'), 'January books are open', 'Book your <i>first week.</i>',
   'Book with me, or through @addendumsalon.', '', layout='low', pos='center 25%')),
]
only = sys.argv[1] if len(sys.argv) > 1 else ''
for n, b in F:
    if only in n: render(OUT, n, b, css('salon'), 1080, 1920)
