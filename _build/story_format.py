"""Editorial story format (1080x1920), from the user's reference on 2026-12-22 (the Reserve Clip-Ins salon set):
full-bleed photo, small uppercase mono label, headline with an italic accent, one line of small body text (user, 2026-12-22: text on one line),
and text placed top, middle or bottom so the photo leads. A small CTA line sits low; the link sticker goes under it.

brand='salon': EB Garamond + DM Mono, dark moody palette.
brand='hair':  Neue Haas Grotesk Display, cream/ink (the Hair look; italics become a lighter weight).

layouts
  mid    label + headline in the middle, body near the bottom (ref frames 1, 4)
  low    label + headline + body together, lower third (ref frame 3)
  top    label + headline + body at the top (ref frame 2: pass light=True for dark text on a light photo)
  split  solid color top with the text, photo filling the rest (ref frame 5)
"""
from common import esc

W, H = 1080, 1920
CTA_TOP = 1610  # the link sticker goes just under this line
SHOW_CTA = True  # set False when the user adds the CTAs in Instagram (gift guides, 2026-12-22)

SALON = dict(bg='#1C1712', fg='#EAEBDB', fg_dk='#1C1712', sub='rgba(234,235,219,.78)', sub_dk='rgba(28,23,18,.7)',
             head="'EB Garamond',Georgia,serif", body="'EB Garamond',Georgia,serif", label="'DM Mono',ui-monospace,monospace",
             hpx=92, bpx=38, lpx=25, htx='none', hls='-.01em', lls='.16em', hw=400, ov='28,23,18', pls='normal', gap=30)
HAIR = dict(bg='#111110', fg='#F6F4EF', fg_dk='#111110', sub='rgba(246,244,239,.8)', sub_dk='rgba(17,17,16,.62)',
            head="'neue-haas-grotesk-display','Helvetica Neue',Arial,sans-serif", body="'neue-haas-grotesk-display','Helvetica Neue',Arial,sans-serif",
            label="'neue-haas-grotesk-display','Helvetica Neue',Arial,sans-serif",
            hpx=72, bpx=36, lpx=28, htx='uppercase', hls='.005em', lls='.2em', hw=400, ov='17,17,16', pls='.03em', gap=50)

def css(brand):
    b = SALON if brand == 'salon' else HAIR
    italic = ".h i{font-style:italic}" if brand == 'salon' else ".h i{font-style:normal;font-weight:300}"
    return f"""
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:{W}px;height:{H}px;overflow:hidden}}
body{{background:{b['bg']};color:{b['fg']};-webkit-font-smoothing:antialiased}}
.cv{{position:relative;width:{W}px;height:{H}px;overflow:hidden}}
.a{{position:absolute}}
.lb{{font-family:{b['label']};font-size:{b['lpx']}px;letter-spacing:{b['lls']};text-transform:uppercase;color:{b['sub']}}}
.h{{font-family:{b['head']};font-size:{b['hpx']}px;font-weight:{b['hw']};text-transform:{b['htx']};letter-spacing:{b['hls']};line-height:1.12;margin-top:26px}}
{italic}
.p{{font-family:{b['body']};font-size:{b['bpx']}px;line-height:1.38;letter-spacing:{b['pls']};color:{b['fg']}}}
.cta{{font-family:{b['label']};font-size:{b['lpx'] + 1}px;letter-spacing:{b['lls']};text-transform:uppercase;white-space:nowrap}}
.lt{{color:{b['fg_dk']}}} .lt .lb{{color:{b['sub_dk']}}} .lt .p{{color:{b['fg_dk']}}}
"""

def story(brand, img, label, head, body, link, layout='mid', pos='center', fit='cover', light=False, bg=None, split_at=720, img_bottom=None, size=None, text_top=300, blend=False, hpx=None, bpx=None, dim=0, text_bottom=None):
    b = SALON if brand == 'salon' else HAIR
    ov, gap = b['ov'], b['gap']
    hs = f' style="font-size:{hpx}px"' if hpx else ''
    lab = f'<div class="lb">{label}</div><div class="h"{hs}>{head}</div>'
    bod = f'<div class="p" style="white-space:nowrap{";font-size:%dpx" % bpx if bpx else ""}">{body}</div>' if body else ''
    cta = f'<div class="a cta" style="left:96px;top:{CTA_TOP}px">{esc(link)}&nbsp;&nbsp;↓</div>' if SHOW_CTA and link else ''
    cls = 'cv lt' if light else 'cv'
    if layout == 'split':
        bot = img_bottom or H
        pic = f'''<div class="a" style="left:0;right:0;top:{split_at}px;height:{bot - split_at}px;background:{bg or b['bg']} url('{img}') {pos}/{size or fit} no-repeat"></div>'''
        shade = (f'<div class="a" style="left:0;right:0;bottom:0;height:480px;background:linear-gradient(to top,rgba({ov},.7),rgba({ov},0))"></div>'
                 if bot == H and fit == 'cover' and not light else '')
        if blend:  # soften the seam between the solid block and the photo
            shade += f'<div class="a" style="left:0;right:0;top:{split_at}px;height:220px;background:linear-gradient(to bottom,{bg or b["bg"]},transparent)"></div>'
        return f'''<div class="{cls}" style="background:{bg or b['bg']}">{pic}{shade}
  <div class="a" style="left:96px;right:96px;top:300px">{lab}<div style="margin-top:{gap}px">{bod}</div></div>{cta}</div>'''
    photo = f'''<div class="a" style="inset:0;background:{bg or b['bg']} url('{img}') {pos}/{size or fit} no-repeat"></div>'''
    if light:
        shade = ''
    elif layout == 'top':
        shade = (f'<div class="a" style="inset:0;background:linear-gradient(to bottom,rgba({ov},.62) 0%,rgba({ov},.15) 38%,rgba({ov},.1) 70%,rgba({ov},.55) 100%)"></div>')
    else:
        shade = (f'<div class="a" style="inset:0;background:linear-gradient(to bottom,rgba({ov},.18) 0%,rgba({ov},.22) 40%,rgba({ov},.72) 100%)"></div>')
    if dim:  # optional extra darkening over the whole photo (off by default)
        shade += f'<div class="a" style="inset:0;background:rgba({ov},{dim})"></div>'
    if layout == 'mid':
        txt = (f'<div class="a" style="left:96px;right:96px;top:820px">{lab}</div>'
               f'<div class="a" style="left:96px;right:96px;bottom:{H - CTA_TOP + 50}px">{bod}</div>')
    elif layout == 'low':
        tb = text_bottom if text_bottom is not None else H - CTA_TOP + 60
        txt = f'<div class="a" style="left:96px;right:96px;bottom:{tb}px">{lab}<div style="margin-top:{gap}px">{bod}</div></div>'
    else:  # top
        txt = f'<div class="a" style="left:96px;right:96px;top:{text_top}px">{lab}<div style="margin-top:{gap}px">{bod}</div></div>'
    return f'<div class="{cls}">{photo}{shade}{txt}{cta}</div>'
