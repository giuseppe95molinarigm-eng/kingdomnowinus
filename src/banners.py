import os
from content import L
import os
S=os.path.dirname(os.path.abspath(__file__))+'/'
FONTS=f"""
@font-face{{font-family:Cinzel;src:url(file://{S}fonts/Cinzel%255Bwght%255D.ttf)}}
@font-face{{font-family:Corm;src:url(file://{S}fonts/CormorantGaramond%255Bwght%255D.ttf)}}
@font-face{{font-family:Corm;font-style:italic;src:url(file://{S}fonts/CormorantGaramond-Italic%255Bwght%255D.ttf)}}
@font-face{{font-family:Mont;src:url(file://{S}fonts/Montserrat%255Bwght%255D.ttf)}}
"""
A=f'file://{S}assets/'
CSS=FONTS+"""
*{margin:0;padding:0;box-sizing:border-box}
body{width:970px;height:600px;overflow:hidden;font-family:Mont;color:#fff}
.b{position:relative;width:970px;height:600px;overflow:hidden}
.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.h{font-family:Cinzel;font-weight:700;letter-spacing:.5px;line-height:1.12}
.gold{color:#f0ad4e}
.cover{box-shadow:0 22px 50px rgba(0,0,0,.55),0 4px 10px rgba(0,0,0,.4);border-radius:2px 6px 6px 2px}
"""
ICONS=[
 '<svg viewBox="0 0 64 64" width="70" height="70"><path d="M8 46 L12 20 L24 32 L32 14 L40 32 L52 20 L56 46 Z" fill="none" stroke="#f0ad4e" stroke-width="4" stroke-linejoin="round"/><rect x="8" y="50" width="48" height="5" rx="2" fill="#f0ad4e"/></svg>',
 '<svg viewBox="0 0 64 64" width="70" height="70"><circle cx="20" cy="32" r="11" fill="none" stroke="#f0ad4e" stroke-width="4"/><path d="M31 32 H58 M48 32 V42 M55 32 V40" stroke="#f0ad4e" stroke-width="4" stroke-linecap="round" fill="none"/></svg>',
 '<svg viewBox="0 0 64 64" width="70" height="70"><path d="M32 6 C36 18 48 24 48 40 A16 16 0 0 1 16 40 C16 30 22 26 24 18 C28 26 30 28 32 30 C34 22 33 14 32 6 Z" fill="none" stroke="#f0ad4e" stroke-width="4" stroke-linejoin="round"/></svg>',
]
def m1(c): return f"""<div class=b><div class=bg style="background-image:url({A}sky.png);filter:saturate(1.1)"></div>
<div class=bg style="background:linear-gradient(90deg,rgba(7,14,38,.97) 0%,rgba(9,20,55,.9) 45%,rgba(9,20,55,.15) 75%,rgba(0,0,0,0) 100%)"></div>
<div style="position:absolute;left:56px;top:0;bottom:0;width:470px;display:flex;flex-direction:column;justify-content:center">
<div style="font-weight:700;letter-spacing:6px;font-size:20px" class=gold>{c['m1_kicker']}</div>
<div style="width:70px;height:3px;background:#f0ad4e;margin:18px 0 26px"></div>
<div class=h style="font-size:50px">{c['m1_h']}</div>
<div style="font-size:23px;line-height:1.45;margin-top:26px;font-weight:500;color:#e6ecff">{c['m1_p']}</div></div>
<img class=cover src="{A}{c['cover']}" style="position:absolute;right:64px;top:70px;height:460px;transform:rotate(2deg)"></div>"""
def m2(c):
    cards=''.join(f"""<div style="flex:1;background:rgba(10,22,58,.92);border:1px solid rgba(240,173,78,.45);border-radius:14px;padding:34px 18px;text-align:center">
{ICONS[i]}<div class=h style="font-size:31px;margin:18px 0 14px">{t}</div><div style="font-size:23px;font-weight:600;color:#f6dca8;line-height:1.3">{s}</div></div>""" for i,(t,s) in enumerate(c['m2']))
    return f"""<div class=b><div class=bg style="background-image:url({A}sky.png);filter:blur(3px) brightness(.75);transform:scale(1.05)"></div>
<div class=bg style="background:linear-gradient(180deg,rgba(6,12,34,.75),rgba(6,12,34,.35) 40%,rgba(6,12,34,.7))"></div>
<div style="position:absolute;inset:0;padding:0 50px;display:flex;flex-direction:column;justify-content:center">
<div class=h style="font-size:42px;text-align:center;margin-bottom:38px">{c['m2_h']}</div>
<div style="display:flex;gap:28px">{cards}</div></div></div>"""
def m3(c): return f"""<div class=b><div class=bg style="background-image:url({A}sky.png);background-position:center 20%;filter:brightness(1.05)"></div>
<div class=bg style="background:radial-gradient(ellipse at center,rgba(255,250,240,.88) 0%,rgba(255,248,235,.75) 45%,rgba(20,40,100,.25) 100%)"></div>
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 95px;text-align:center;color:#1b2550">
<div style="font-family:Corm;font-style:italic;font-weight:600;font-size:46px;line-height:1.28">{c['m3_q']}</div>
<div class=h style="font-size:24px;margin-top:26px;color:#a3482c;letter-spacing:3px">{c['m3_ref']}</div>
<div style="width:90px;height:2px;background:#a3482c;margin:26px 0"></div>
<div style="font-size:26px;font-weight:700;letter-spacing:.5px">{c['m3_tag']}</div></div></div>"""
def m4(c):
    cols=''
    for name,a,b in c['m4_groups']:
        items=''.join(f"""<div style="display:flex;gap:12px;margin-bottom:13px;align-items:baseline"><span class=gold style="font-family:Cinzel;font-weight:700;font-size:22px;min-width:30px">{i+1:02d}</span><span style="font-size:20px;font-weight:600;line-height:1.25">{c['ch'][i]}</span></div>""" for i in range(a,b))
        cols+=f"""<div style="flex:1;border-top:3px solid #f0ad4e;padding-top:18px"><div class=h style="font-size:28px;margin-bottom:20px">{name}</div>{items}</div>"""
    return f"""<div class=b><div class=bg style="background-image:url({A}sky.png);filter:brightness(.5) blur(3px);transform:scale(1.06)"></div>
<div class=bg style="background:linear-gradient(180deg,rgba(7,14,38,.9),rgba(7,14,38,.72))"></div>
<div style="position:absolute;inset:0;padding:0 54px;display:flex;flex-direction:column;justify-content:center">
<div class=h style="font-size:46px;text-align:center;margin-bottom:36px">{c['m4_h']}</div>
<div style="display:flex;gap:36px">{cols}</div></div></div>"""
def m5(c):
    li=''.join(f"""<div style="display:flex;gap:16px;align-items:center;margin-bottom:22px"><svg width="34" height="34" viewBox="0 0 34 34" style="flex:none"><circle cx="17" cy="17" r="16" fill="#f0ad4e"/><path d="M10 17.5 L15 22.5 L24.5 12" stroke="#0a1638" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg><span style="font-size:22px;font-weight:600;line-height:1.25">{t}</span></div>""" for t in c['m5'])
    return f"""<div class=b><div class=bg style="background:linear-gradient(120deg,#08122f 0%,#132a6b 60%,#1d3b8a 100%)"></div>
<div class=bg style="background-image:url({A}sky.png);opacity:.18;mix-blend-mode:screen"></div>
<div style="position:absolute;left:54px;top:0;bottom:0;width:410px;display:flex;flex-direction:column;justify-content:center">
<div class=h style="font-size:34px;margin-bottom:32px">{c['m5_h']}</div>{li}</div>
<div style="position:absolute;right:36px;top:0;bottom:0;display:flex;align-items:flex-end;gap:20px;padding-bottom:130px">
<img class=cover src="{A}{c['cover']}" style="height:320px">
<div style="text-align:center"><img class=cover src="{A}{c['other_cover']}" style="height:230px;display:block"><div class=gold style="margin-top:16px;font-size:18px;font-weight:700;line-height:1.25">{c['m5_also']}</div></div></div></div></div>"""
os.makedirs(S+'build',exist_ok=True)
for lang,c in L.items():
    for i,f in enumerate([m1,m2,m3,m4,m5],1):
        open(f'{S}build/{lang}_m{i}.html','w').write(f'<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{f(c)}</body></html>')
