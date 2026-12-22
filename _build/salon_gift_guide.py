#!/usr/bin/env python3
"""Addendum Salon gift guide stories (1080x1920), in the Salon story look. Photos: Lauren Monet shoot.
Oribe gift sets, Milbon duos, the Addendum brushes and Double Shot; pickup at the salon (user, 2026-12-15).
Run:  python3 salon_gift_guide.py
"""
import os, urllib.parse
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'salon_week2.py')).read()
exec(src.split('# ---------------------------------------------------------------- stories')[0])
LMD = '/Users/lisahadesktop/Documents/AddendumHair/AddendumHair_Photos/Addendum_LaurenMonet/'
def shoot(name): return 'file://' + urllib.parse.quote(LMD + name)
OUT = os.path.join(IG, 'addendum-salon/stories/gift-guide-2026-12-18')
F_ = {  # shoot photos, by file name
 'flatlay': 'Photo Jun 26 2026, 3 55 18 AM.jpg', 'milbon': 'Photo May 03 2026, 6 20 10 AM.jpg',
 'brush': 'Photo Mar 17 2026, 3 50 12 AM.jpg', 'ds': 'Photo Apr 14 2026, 6 01 05 AM.jpg', 'reception': 'Photo Jun 26 2026, 2 50 56 AM.jpg'}
G = []
G.append(('1-gift-guide', s_full(shoot(F_['flatlay']), 'The Gift Guide', 'Gifts they’ll <i>actually use</i>', 'From our shelves to theirs.', 'Shop gift sets')))
G.append(('2-oribe-gift-sets', s_type('Oribe', 'Gift sets, <i>beautifully boxed</i>', 'Oribe gift sets, wrapped and ready to give.', 'Shop Oribe', BRN)))
G.append(('3-milbon-duo', s_band(shoot(F_['milbon']), 'Milbon', 'The <i>holiday duo</i>', 'Smooth and Repair, the two we reach for most.', 'Shop Milbon')))
G.append(('4-brushes', s_full(shoot(F_['brush']), 'Stocking stuffers', 'The Addendum <i>brushes</i>', 'The Wet Brush, the Dry Brush and the Round Brush.', 'Shop brushes')))
G.append(('5-double-shot', s_full(shoot(F_['ds']), 'Stocking stuffers', 'Double <i>Shot</i>', 'Leave-in conditioner for hair and extensions.', 'Shop Double Shot')))
G.append(('6-pickup', s_full(shoot(F_['reception']), 'San Diego', 'Pick up <i>at the salon</i>', 'Order online, collect at Addendum.', 'Shop the gift guide')))
for n, b in G: render(OUT, n, b, css(1080, 1920), 1080, 1920)
