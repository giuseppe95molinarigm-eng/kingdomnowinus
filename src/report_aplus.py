import html
from seo import KW, CATS, DESC
from content import L
import os
S=os.path.dirname(os.path.abspath(__file__))+'/'
A=f'file://{S}assets/'; P=f'file://{S}png/'
OR='#EB8515'
FONTS=f"""@font-face{{font-family:Mont;src:url(file://{S}fonts/Montserrat%255Bwght%255D.ttf)}}
@font-face{{font-family:Cinzel;src:url(file://{S}fonts/Cinzel%255Bwght%255D.ttf)}}"""
CSS=FONTS+f"""
@page{{size:8.5in 11in;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Mont;color:#1d1d1f;font-size:10.5pt;line-height:1.5}}
.pg{{width:8.5in;height:11in;position:relative;overflow:hidden;page-break-after:always;padding:1.15in .7in .75in}}
.top{{position:absolute;left:0;right:0;top:0;height:.72in;background:#000;display:flex;align-items:center;justify-content:space-between;padding:0 .7in}}
.top img{{height:.3in}} .top span{{color:#bbb;font-size:8pt;letter-spacing:2px;text-transform:uppercase}}
.top:after{{content:"";position:absolute;left:0;right:0;bottom:0;height:3px;background:{OR}}}
.foot{{position:absolute;left:.7in;right:.7in;bottom:.35in;display:flex;justify-content:space-between;font-size:7.5pt;color:#888;border-top:1px solid #e5e5e5;padding-top:6px}}
h1{{font-size:22pt;font-weight:800;line-height:1.15;margin-bottom:4px}} h1 em{{font-style:normal;color:{OR}}}
.sub{{color:#666;font-size:10pt;margin-bottom:18px}}
h2{{font-size:12.5pt;font-weight:800;margin:18px 0 8px;display:flex;align-items:center;gap:8px}}
h2:before{{content:"";width:5px;height:16px;background:{OR};border-radius:2px}}
.tag{{display:inline-block;background:{OR};color:#fff;font-weight:700;font-size:7.5pt;letter-spacing:1.5px;padding:3px 9px;border-radius:20px;text-transform:uppercase;margin-bottom:10px}}
table{{width:100%;border-collapse:collapse;font-size:9.5pt}}
th{{background:#000;color:#fff;text-align:left;padding:7px 9px;font-weight:700;font-size:8.5pt;letter-spacing:.5px}}
td{{padding:5px 9px;border-bottom:1px solid #ececec;vertical-align:top}}
tr:nth-child(even) td{{background:#faf7f2}}
.mono{{font-family:'DejaVu Sans Mono',monospace;font-size:8.6pt}}
.num{{font-weight:800;color:{OR};width:28px}}
.note{{background:#fff5e9;border-left:4px solid {OR};padding:10px 14px;font-size:9.2pt;margin-top:14px;border-radius:0 6px 6px 0}}
.desc{{border:1px solid #e4e4e4;border-radius:8px;padding:16px 20px;font-family:Arial,Helvetica,sans-serif;font-size:9.6pt;line-height:1.45;color:#0f1111}}
.desc p{{margin:7px 0}} .desc ul{{margin:6px 0 6px 20px}} .desc li{{margin:2px 0}}
.mod{{display:flex;gap:16px;margin-bottom:14px;align-items:flex-start}}
.mod img{{width:3.95in;border-radius:4px;box-shadow:0 2px 8px rgba(0,0,0,.18)}}
.mod .t{{flex:1;font-size:8.8pt}} .mod .t b.k{{display:block;font-size:10pt;margin-bottom:4px}}
.lbl{{font-size:7.5pt;font-weight:700;color:#888;letter-spacing:1px;text-transform:uppercase;margin-top:6px}}
.check li{{list-style:none;padding-left:22px;position:relative;margin:5px 0}}
.check li:before{{content:"✓";position:absolute;left:0;color:{OR};font-weight:800}}
ol.steps{{margin-left:18px}} ol.steps li{{margin:4px 0;padding-left:4px}}
.cols{{display:flex;gap:22px}} .cols>div{{flex:1}}
pre{{white-space:pre-wrap;word-break:break-word;font-family:'DejaVu Sans Mono',monospace;font-size:7.4pt;line-height:1.4;background:#f6f6f6;border:1px solid #e5e5e5;border-radius:6px;padding:12px}}
"""
pages=[]; n=[0]
def page(body,section=''):
    n[0]+=1
    pages.append(f'<div class=pg><div class=top><img src="{A}logo.jpg"><span>{section}</span></div>{body}<div class=foot><span>Elite Publishing · A+ Content Preview · Order #948368352</span><span>{n[0]+1}</span></div></div>')

cover=f"""<div class=pg style="background:#000;color:#fff;padding:0">
<div style="position:absolute;inset:0;background:radial-gradient(circle at 88% 18%,rgba(235,133,21,.22),transparent 38%)"></div>
<div style="position:absolute;left:.8in;top:.8in"><img src="{A}logo.jpg" style="height:.55in"></div>
<div style="position:absolute;left:.8in;top:2.3in;width:6.9in">
<div style="color:{OR};font-weight:700;letter-spacing:4px;font-size:10pt">A+ CONTENT · PART 2</div>
<div style="font-size:34pt;font-weight:800;line-height:1.1;margin:14px 0 16px">A+ Content<br>Preview</div>
<div style="width:70px;height:4px;background:{OR};margin-bottom:18px"></div>
<div style="font-size:12pt;color:#ddd;line-height:1.6"><b style="color:#fff">The Kingdom Perspective</b>: Out of Adam and into Christ<br><b style="color:#fff">La Perspectiva del Reino</b>: Fuera de Adán y dentro de Cristo</div></div>
<div style="position:absolute;left:.8in;bottom:2.3in"><img src="{A}covers_pair.jpg" style="height:3.1in;display:block;margin-left:-.27in"></div>
<div style="position:absolute;left:.8in;right:.8in;bottom:.8in;display:flex;justify-content:space-between;font-size:9pt;color:#aaa;border-top:1px solid #333;padding-top:12px">
<span>Prepared for <b style="color:#fff">Cameron Garner</b></span><span>Order #948368352</span><span>December 2026</span></div></div>"""

MODNAMES={'en':['Opening banner','What the book is about','Scripture','Inside the book','Who it\'s for'],
          'es':['Opening banner','What the book is about','Scripture','Inside the book','Who it\'s for']}
def apages(lang,title,flag):
    mods=[f"""<div class=mod><img src="{P}{lang}_m{i}.png"><div class=t><b class=k>Module {i} · {MODNAMES[lang][i-1]}</b>
<div class=lbl>File</div><div class=mono>Module-{i}_{lang.upper()}.png · 970×600 px</div><div class=lbl>Alt text (read by Amazon search)</div><div>{L[lang]['alt'][i-1]}</div></div></div>""" for i in range(1,6)]
    page(f"""<span class=tag>{flag}</span><h1>{title}<br><em>A+ Content</em></h1><div class=sub>This is the section that will appear under “From the Publisher” on the Amazon page, in this order.</div>{''.join(mods[:3])}""",f"{flag} · A+ Content")
    page(f"""{''.join(mods[3:])}<div class=note>We kept prices, reviews and rankings out of the images, since Amazon doesn't allow them in A+ Content. The verse is from a public-domain translation ({'KJV' if lang=='en' else 'Reina-Valera 1909'}).{' This version will be set to Spanish in KDP.' if lang=='es' else ''}</div>""",f"{flag} · A+ Content")
apages('en','The Kingdom Perspective','English Edition')
apages('es','La Perspectiva del Reino','Spanish Edition')

page(f"""<h1>Next <em>steps</em></h1><div class=sub>What happens after you approve the designs.</div>
<ul class=check>
<li>We upload the new descriptions, keywords and categories to both editions (paperback and Kindle).</li>
<li>We add the A+ Content to both editions: English for The Kingdom Perspective, Spanish for La Perspectiva del Reino.</li>
<li>Amazon reviews A+ Content before it goes live. It usually takes a few days, sometimes up to a week.</li>
<li>Amazon may send you a verification code when we log in, so we'll let you know in the chat before we start.</li></ul>
<div class=note>Once everything is uploaded, we suggest changing your KDP password.</div>
<div style="margin-top:40px;background:#000;color:#fff;border-radius:10px;padding:26px 30px;display:flex;align-items:center;gap:26px">
<img src="{A}logo.jpg" style="height:.42in"><div style="font-size:10pt;line-height:1.55;color:#ddd"><b style="color:#fff;font-size:12pt">Let us know what you think.</b><br>If you'd like any wording or design changed, just tell us in the chat. As soon as you approve, we'll start uploading everything to your account.</div></div>""","Next steps")
open(S+'report_aplus.html','w').write(f'<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{cover}{"".join(pages)}</body></html>')
