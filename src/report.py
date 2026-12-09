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
.top{{position:absolute;left:0;right:0;top:0;height:.72in;background:#0b0b0b;display:flex;align-items:center;justify-content:space-between;padding:0 .7in}}
.top img{{height:.3in}} .top span{{color:#bbb;font-size:8pt;letter-spacing:2px;text-transform:uppercase}}
.top:after{{content:"";position:absolute;left:0;right:0;bottom:0;height:3px;background:{OR}}}
.foot{{position:absolute;left:.7in;right:.7in;bottom:.35in;display:flex;justify-content:space-between;font-size:7.5pt;color:#888;border-top:1px solid #e5e5e5;padding-top:6px}}
h1{{font-size:22pt;font-weight:800;line-height:1.15;margin-bottom:4px}} h1 em{{font-style:normal;color:{OR}}}
.sub{{color:#666;font-size:10pt;margin-bottom:18px}}
h2{{font-size:12.5pt;font-weight:800;margin:18px 0 8px;display:flex;align-items:center;gap:8px}}
h2:before{{content:"";width:5px;height:16px;background:{OR};border-radius:2px}}
.tag{{display:inline-block;background:{OR};color:#fff;font-weight:700;font-size:7.5pt;letter-spacing:1.5px;padding:3px 9px;border-radius:20px;text-transform:uppercase;margin-bottom:10px}}
table{{width:100%;border-collapse:collapse;font-size:9.5pt}}
th{{background:#0b0b0b;color:#fff;text-align:left;padding:7px 9px;font-weight:700;font-size:8.5pt;letter-spacing:.5px}}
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
    pages.append(f'<div class=pg><div class=top><img src="{A}logo.jpg"><span>{section}</span></div>{body}<div class=foot><span>Elite Publishing · KDP SEO &amp; A+ Content Delivery · Order #948368352</span><span>{n[0]+1}</span></div></div>')

cover=f"""<div class=pg style="background:#0b0b0b;color:#fff;padding:0">
<div style="position:absolute;inset:0;background:radial-gradient(circle at 80% 30%,rgba(235,133,21,.22),transparent 55%)"></div>
<div style="position:absolute;left:.8in;top:.8in"><img src="{A}logo.jpg" style="height:.55in"></div>
<div style="position:absolute;left:.8in;top:2.3in;width:6.9in">
<div style="color:{OR};font-weight:700;letter-spacing:4px;font-size:10pt">DELIVERY REPORT</div>
<div style="font-size:34pt;font-weight:800;line-height:1.1;margin:14px 0 16px">Amazon KDP SEO<br>Optimization &amp;<br>A+ Content</div>
<div style="width:70px;height:4px;background:{OR};margin-bottom:18px"></div>
<div style="font-size:12pt;color:#ddd;line-height:1.6"><b style="color:#fff">The Kingdom Perspective</b>: Out of Adam and into Christ<br><b style="color:#fff">La Perspectiva del Reino</b>: Fuera de Adán y dentro de Cristo</div></div>
<div style="position:absolute;left:.8in;bottom:2.55in;display:flex;gap:18px;align-items:flex-end">
<img src="{A}cover_en.png" style="height:2.6in;box-shadow:0 10px 30px rgba(0,0,0,.6)"><img src="{A}cover_es.png" style="height:2.6in;box-shadow:0 10px 30px rgba(0,0,0,.6)"></div>
<div style="position:absolute;left:.8in;right:.8in;bottom:.8in;display:flex;justify-content:space-between;font-size:9pt;color:#aaa;border-top:1px solid #333;padding-top:12px">
<span>Prepared for <b style="color:#fff">Cameron Garner</b></span><span>Order #948368352</span><span>December 2026</span></div></div>"""

page(f"""<h1>Project <em>Overview</em></h1><div class=sub>Everything included in your order, ready to apply to both editions.</div>
<h2>What's included</h2>
<ul class=check>
<li>Keyword &amp; competitor research for both languages (English and Spanish)</li>
<li>7 backend keyword slots per edition, written to Amazon's 50-character limit</li>
<li>Amazon category research and 3 recommended categories per edition (plus alternatives)</li>
<li>Rewritten, sales-oriented book descriptions in English and Spanish, ready to paste</li>
<li>5 A+ Content modules per edition (10 in total, 970×600 px), with SEO alt text</li>
<li>Spanish A+ Content adapted for the Spanish-speaking audience (not a literal translation)</li>
<li>Step-by-step implementation guide for KDP</li></ul>
<div class=note>Your covers remain unchanged, as agreed. All designs use your existing cover artwork and color palette so the product pages feel consistent with the books.</div>
<h2>Listing audit: what we found</h2>
<table><tr><th style="width:24%">Area</th><th>Before</th><th>After this optimization</th></tr>
<tr><td><b>Categories</b></td><td>Ministry &amp; Evangelism › Adult Ministry: a section aimed at church-program resources, not at readers looking for personal spiritual growth.</td><td>Spiritual Growth, Spiritual Warfare and Pneumatology (Holy Spirit): the shelves where your readers actually browse.</td></tr>
<tr><td><b>Description</b></td><td>Four plain paragraphs, no formatting, no hook, no scannable benefits; the book's key topics (identity, gifts, prophecy, healing) are only implied.</td><td>Bold hook, clear promise, 7 bullet-point benefits drawn from the chapters, audience line and closing call to action.</td></tr>
<tr><td><b>Keywords</b></td><td>Not visible publicly; we built the new set from the book's chapters and the search terms of comparable Christian living titles.</td><td>7 targeted keyword phrases per edition covering identity, power of the Holy Spirit, freedom, renewing the mind, gifts and healing.</td></tr>
<tr><td><b>A+ Content</b></td><td>None on either edition.</td><td>5 branded modules per edition: hero, key truths, Scripture, chapter overview, audience and cross-promotion.</td></tr>
<tr><td><b>Cross-promotion</b></td><td>The English and Spanish editions don't reference each other.</td><td>Each description and A+ page points readers to the other language edition.</td></tr></table>""","Overview")

def kwpage(lang,title,flag):
    rows=''.join(f'<tr><td class=num>{i+1}</td><td class=mono>{html.escape(k)}</td><td style="width:40px;text-align:center">{len(k)}</td><td>{why}</td></tr>' for i,(k,why) in enumerate(KW[lang]))
    cats=''.join(f'<tr><td class=num>{i+1}</td><td><b>{c}</b></td><td>{why}</td></tr>' for i,(c,why) in enumerate(CATS[lang]))
    extra = ("<div class=note><b>Spanish edition:</b> use the same three categories in the KDP category picker (Amazon.com uses one category tree for all languages). Fewer Spanish-language titles compete there, so the book can gain visibility faster. Accents are omitted where shoppers usually skip them.</div>" if lang=='es' else
             "<div class=note><b>Tip:</b> keywords are not repeated from the title, subtitle or author name, since Amazon already indexes those. Enter each phrase in its own box exactly as written (lowercase is fine). Apply the same set to both the paperback and the Kindle eBook.</div>")
    page(f"""<span class=tag>{flag}</span><h1>{title}<br><em>Keywords &amp; Categories</em></h1>
<h2>Backend keywords (7 slots)</h2>
<table><tr><th>#</th><th>Keyword phrase (paste as-is)</th><th>Chars</th><th>Targets</th></tr>{rows}</table>
<h2>Recommended categories (choose all 3)</h2>
<table><tr><th>#</th><th style="width:48%">Books › …</th><th>Why</th></tr>{cats}</table>
<div style="font-size:8.8pt;color:#555;margin-top:8px"><b>Alternatives</b> (if a category name differs in the KDP picker): {' · '.join(CATS['alt_'+lang])}.</div>
{extra}""",f"{flag} · SEO")
    page(f"""<span class=tag>{flag}</span><h1>{title}<br><em>Optimized Description</em></h1>
<div class=sub>Preview as it will appear on Amazon. The ready-to-paste HTML version is in the appendix and in the delivery folder ({'description_en.html' if lang=='en' else 'description_es.html'}).</div>
<div class=desc>{DESC[lang]}</div>""",f"{flag} · Description")

kwpage('en','The Kingdom Perspective','English Edition')
kwpage('es','La Perspectiva del Reino','Spanish Edition')

MODNAMES={'en':['Hero banner','Three key truths','Scripture banner','Inside the book','Who it\'s for + Spanish edition'],
          'es':['Banner principal','Tres verdades clave','Banner bíblico','Dentro del libro','Para quién es + edición en inglés']}
def apages(lang,title,flag):
    mods=[f"""<div class=mod><img src="{P}{lang}_m{i}.png"><div class=t><b class=k>Module {i} · {MODNAMES[lang][i-1]}</b>
<div class=lbl>File</div><div class=mono>Module-{i}_{lang.upper()}.png · 970×600 px</div><div class=lbl>Alt text (paste in KDP)</div><div>{L[lang]['alt'][i-1]}</div></div></div>""" for i in range(1,6)]
    page(f"""<span class=tag>{flag}</span><h1>{title}<br><em>A+ Content</em></h1><div class=sub>Upload in this order using the “Standard Image Header with Text” module (970×600).</div>{''.join(mods[:3])}""",f"{flag} · A+ Content")
    page(f"""{''.join(mods[3:])}<div class=note><b>Compliance check:</b> no prices, reviews, rankings, time-sensitive offers or external links, in line with Amazon's A+ Content guidelines. Scripture is quoted from public-domain translations ({'KJV' if lang=='en' else 'Reina-Valera 1909'}).{' A+ language: <b>Spanish</b>.' if lang=='es' else ''}</div>""",f"{flag} · A+ Content")
apages('en','The Kingdom Perspective','English Edition')
apages('es','La Perspectiva del Reino','Spanish Edition')

page(f"""<h1>Implementation <em>Guide</em></h1><div class=sub>Follow these steps for each edition. Repeat for both the paperback and the Kindle eBook: they have separate settings in KDP.</div>
<h2>1 · Description, keywords and categories</h2>
<ol class=steps><li>Sign in at <b>kdp.amazon.com</b> and open your <b>Bookshelf</b>.</li>
<li>Next to the book, click <b>…</b> → <b>Edit paperback details</b> (or <b>Edit eBook details</b>).</li>
<li><b>Description:</b> paste the HTML version from <span class=mono>description_en.html</span> / <span class=mono>description_es.html</span>. If your description box shows a formatting toolbar, you can paste the formatted text instead.</li>
<li><b>Keywords:</b> clear the 7 boxes and paste one phrase per box.</li>
<li><b>Categories:</b> click <b>Choose categories</b> / <b>Edit categories</b> and select the 3 recommended categories.</li>
<li>Click <b>Save and Continue</b> through the following pages, then <b>Publish</b>. The interior and cover are not changed. Updates usually go live within 72 hours.</li></ol>
<h2>2 · A+ Content</h2>
<ol class=steps><li>In KDP, open <b>Marketing</b> → <b>A+ Content</b> → <b>Manage A+ Content</b>.</li>
<li>Start new content, choose the marketplace (Amazon.com) and the language: <b>English</b> for The Kingdom Perspective, <b>Spanish</b> for La Perspectiva del Reino.</li>
<li>Add 5 modules of type <b>Standard Image Header with Text</b>. Upload the images in order (Module 1 → Module 5) and paste the matching alt text. Headline and body text can be left empty: the text is already inside the images.</li>
<li>Click <b>Next: Apply ASINs</b> and add both the paperback and the Kindle ASIN of that edition.</li>
<li><b>Submit for approval</b>. Amazon usually reviews A+ Content within 7 business days.</li></ol>
<div class=note>If you prefer, we can implement everything for you. To keep your account safe, please change your KDP password once the work is complete.</div>""","Implementation")

page(f"""<h1>Next steps &amp; <em>recommendations</em></h1><div class=sub>Free advice to get the most out of the optimization.</div>
<ul class=check>
<li><b>Amazon Author Central:</b> claim your author page, add a short bio and photo, and make sure both editions (and your devotional) are linked to it. It builds trust and keeps readers in your catalog.</li>
<li><b>Look Inside:</b> keep it active on both editions; readers of Christian living titles often check the table of contents before buying.</li>
<li><b>Track results for 30 days:</b> check your Best Sellers Rank and KDP sales reports before and after; organic changes typically show within 2–4 weeks.</li>
<li><b>Reviews on the Spanish edition:</b> with 7 ratings it has room to grow. Mention the Spanish edition in your church or ministry networks to gather more honest reviews.</li>
<li><b>Your devotional:</b> <i>31 Days to a Victorious Mindset</i> would benefit from the same optimization and a refreshed cover. We'll be happy to help whenever you're ready.</li></ul>
<div style="margin-top:40px;background:#0b0b0b;color:#fff;border-radius:10px;padding:26px 30px;display:flex;align-items:center;gap:26px">
<img src="{A}logo.jpg" style="height:.42in"><div style="font-size:10pt;line-height:1.55;color:#ddd"><b style="color:#fff;font-size:12pt">Thank you, Cameron!</b><br>Your order includes 3 revisions. If you'd like any wording, keyword or design adjusted, just let us know in the Fiverr chat.</div></div>""","Recommendations")

def codepage(lang,title):
    page(f"""<span class=tag>Appendix</span><h1>{title}<br><em>Description HTML</em></h1><div class=sub>Copy everything in the box below into the KDP description field (max 4,000 characters · this text: {len(DESC[lang]):,}).</div><pre>{html.escape(DESC[lang])}</pre>""","Appendix")
codepage('en','The Kingdom Perspective'); codepage('es','La Perspectiva del Reino')

open(S+'report.html','w').write(f'<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{cover}{"".join(pages)}</body></html>')
