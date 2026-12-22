"""Shared helpers for the Instagram builds: paths, fonts and the headless-Chrome renderer."""
import html, os, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
IG = os.path.dirname(HERE)
SITE = os.path.join(os.path.dirname(IG), 'Addendum-Square-Site')  # shared photos live in the Square site folder
PH = os.path.join(SITE, '4-Photos', '1-Addendum-Hair')
CLIP = os.path.join(SITE, '1-Square', '3-Products', '1-addendum', '1-reserve-clip-ins')
SALON_PH = os.path.join(SITE, '4-Photos', '3-Salon')
LM_PH = os.path.join(SITE, '4-Photos', '2-Lauren-Monet-Shoot')
TMP = os.path.join(HERE, '.tmp')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
os.makedirs(TMP, exist_ok=True)

FONTS = ('<link rel="stylesheet" href="https://use.typekit.net/ekq0fft.css">'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;1,400&family=DM+Mono:wght@400&display=swap">')

esc = html.escape
def url(*p): return 'file://' + os.path.join(*p).replace(' ', '%20')
def ph(name): return url(PH, name)
def sp(name): return url(SALON_PH, name)

def render(out_dir, name, body, css, w, h):
    os.makedirs(out_dir, exist_ok=True)
    src = os.path.join(TMP, name + '.html'); png = os.path.join(TMP, name + '.png')
    with open(src, 'w') as f:
        f.write(f'<!DOCTYPE html><html><head><meta charset="utf-8">{FONTS}<style>{css}</style></head><body>{body}</body></html>')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                    f'--window-size={w},{h}', '--force-device-scale-factor=1', '--virtual-time-budget=9000',
                    f'--screenshot={png}', 'file://' + src], check=True, capture_output=True)
    out = os.path.join(out_dir, name + '.jpg')
    subprocess.run(['sips', '-s', 'format', 'jpeg', '-s', 'formatOptions', '92', png, '--out', out], check=True, capture_output=True)
    print(out)
