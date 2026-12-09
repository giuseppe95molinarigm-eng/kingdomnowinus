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
    pages.append(f'<div class=pg><div class=top><img src="{A}logo.jpg"><span>{section}</span></div>{body}<div class=foot><span>Elite Publishing · KDP SEO Research &amp; Recommendations · Order #948368352</span><span>{n[0]+1}</span></div></div>')

cover=f"""<div class=pg style="background:#0b0b0b;color:#fff;padding:0">
<div style="position:absolute;inset:0;background:radial-gradient(circle at 80% 30%,rgba(235,133,21,.22),transparent 55%)"></div>
<div style="position:absolute;left:.8in;top:.8in"><img src="{A}logo.jpg" style="height:.55in"></div>
<div style="position:absolute;left:.8in;top:2.3in;width:6.9in">
<div style="color:{OR};font-weight:700;letter-spacing:4px;font-size:10pt">SEO REPORT · PART 1</div>
<div style="font-size:34pt;font-weight:800;line-height:1.1;margin:14px 0 16px">KDP SEO<br>Report</div>
<div style="width:70px;height:4px;background:{OR};margin-bottom:18px"></div>
<div style="font-size:12pt;color:#ddd;line-height:1.6"><b style="color:#fff">The Kingdom Perspective</b>: Out of Adam and into Christ<br><b style="color:#fff">La Perspectiva del Reino</b>: Fuera de Adán y dentro de Cristo</div></div>
<div style="position:absolute;left:.8in;bottom:2.55in;display:flex;gap:18px;align-items:flex-end">
<img src="{A}cover_en.png" style="height:2.6in;box-shadow:0 10px 30px rgba(0,0,0,.6)"><img src="{A}cover_es.png" style="height:2.6in;box-shadow:0 10px 30px rgba(0,0,0,.6)"></div>
<div style="position:absolute;left:.8in;right:.8in;bottom:.8in;display:flex;justify-content:space-between;font-size:9pt;color:#aaa;border-top:1px solid #333;padding-top:12px">
<span>Prepared for <b style="color:#fff">Cameron Garner</b></span><span>Order #948368352</span><span>December 2026</span></div></div>"""

page(f"""<h1><em>Overview</em></h1><div class=sub>This covers the first part of your order, the SEO work on both editions. The A+ Content will follow once you've had a look at this.</div>
<h2>What's in this report</h2>
<ul class=check>
<li>Keyword research for the English and Spanish editions</li>
<li>7 backend keywords for each edition</li>
<li>3 categories for each edition, plus a few backups</li>
<li>New descriptions for both books, ready to paste into KDP</li>
<li>Instructions to update everything in KDP</li></ul>
<h2>Next</h2><ul class=check><li>A+ Content, 5 modules for each edition</li></ul>
<div class=note>As agreed, we haven't touched the covers. Have a look at the keywords, categories and descriptions and let us know if you'd like to change anything. Once you're happy with them, we'll update the listings and start on the A+ Content.</div>
<h2>What we noticed on the current listings</h2>
<table><tr><th style="width:24%">Area</th><th>Before</th><th>What we changed</th></tr>
<tr><td><b>Categories</b></td><td>Both books are under Ministry &amp; Evangelism › Adult Ministry. That section is mostly church program and leadership material, so the books aren't where people looking for spiritual growth usually browse.</td><td>Spiritual Growth, Spiritual Warfare and Pneumatology (Holy Spirit).</td></tr>
<tr><td><b>Description</b></td><td>Four paragraphs of plain text. It reads well, but it's hard to skim, and topics like spiritual gifts, prophecy and healing aren't mentioned.</td><td>A short opening line, a list of what the reader will learn (taken from the chapters) and a closing line.</td></tr>
<tr><td><b>Keywords</b></td><td>We can't see them from the outside, so we started from scratch, using your chapter topics and the terms used by similar Christian living books.</td><td>7 phrases per edition, each one tied to a topic in the book.</td></tr>
<tr><td><b>A+ Content</b></td><td>None on either book.</td><td>Coming in the second part.</td></tr>
<tr><td><b>Cross-promotion</b></td><td>The two editions don't mention each other.</td><td>Each description now ends with a line about the other edition.</td></tr></table>""","Overview")

def kwpage(lang,title,flag):
    rows=''.join(f'<tr><td class=num>{i+1}</td><td class=mono>{html.escape(k)}</td><td style="width:40px;text-align:center">{len(k)}</td><td>{why}</td></tr>' for i,(k,why) in enumerate(KW[lang]))
    cats=''.join(f'<tr><td class=num>{i+1}</td><td><b>{c}</b></td><td>{why}</td></tr>' for i,(c,why) in enumerate(CATS[lang]))
    extra = ("<div class=note>For the Spanish edition, pick the same three categories. On Amazon.com the category list is the same for every language, and there are far fewer Spanish books competing in them. In a few phrases we left out the accents, since that's how many people type their searches.</div>" if lang=='es' else
             "<div class=note>We left out words that are already in the title, subtitle and author name, since Amazon indexes those anyway. Paste one phrase per box, exactly as written, and use the same keywords for the paperback and the Kindle version.</div>")
    page(f"""<span class=tag>{flag}</span><h1>{title}<br><em>Keywords &amp; Categories</em></h1>
<h2>Backend keywords</h2>
<table><tr><th>#</th><th>Keyword</th><th>Chars</th><th>Related to</th></tr>{rows}</table>
<h2>Categories</h2>
<table><tr><th>#</th><th style="width:48%">Books › …</th><th>Why</th></tr>{cats}</table>
<div style="font-size:8.8pt;color:#555;margin-top:8px"><b>Backups</b>, in case one of these doesn't show up in the KDP category list: {' · '.join(CATS['alt_'+lang])}.</div>
{extra}""",f"{flag} · SEO")
    page(f"""<span class=tag>{flag}</span><h1>{title}<br><em>New description</em></h1>
<div class=sub>This is roughly how it will look on Amazon. The HTML to paste into KDP is at the end of this report and in the attached file ({'description_en.html' if lang=='en' else 'description_es.html'}).</div>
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

page(f"""<h1>How to <em>proceed</em></h1><div class=sub>You can make these changes yourself following the steps below, or we can do it for you once you've approved everything. Paperback and Kindle have separate settings in KDP, so the steps need to be done for both.</div>
<h2>Updating the listing</h2>
<ol class=steps><li>Sign in at <b>kdp.amazon.com</b> and open your <b>Bookshelf</b>.</li>
<li>Next to the book, click <b>…</b> → <b>Edit paperback details</b> (or <b>Edit eBook details</b>).</li>
<li><b>Description:</b> paste the HTML version from <span class=mono>description_en.html</span> / <span class=mono>description_es.html</span>. If your description box shows a formatting toolbar, you can paste the formatted text instead.</li>
<li><b>Keywords:</b> clear the 7 boxes and paste one phrase per box.</li>
<li><b>Categories:</b> click <b>Choose categories</b> / <b>Edit categories</b> and select the 3 recommended categories.</li>
<li>Click <b>Save and Continue</b> through the following pages, then <b>Publish</b>. The interior and cover are not changed. Updates usually go live within 72 hours.</li></ol>
<h2>After that</h2><ul class=check><li>Changes usually show up on Amazon within 72 hours. Categories can take a few more days.</li><li>Take a screenshot of your current Best Sellers Rank so you can compare in a few weeks.</li></ul>
<div class=note>If you'd rather we do it, just tell us in the chat and we'll agree on a time, since Amazon may send you a verification code when we log in. Once we're done, we suggest changing your KDP password.</div>""","Implementation")

page(f"""<h1>A few more <em>suggestions</em></h1><div class=sub>Not part of the order, just things we noticed.</div>
<ul class=check>
<li>If you haven't already, set up your Amazon Author Central page with a short bio and a photo, and check that both editions and the devotional appear there.</li>
<li>Give it 2 to 4 weeks before judging the results. Check your rank and your KDP sales reports before and after the changes.</li>
<li>The Spanish edition has 7 ratings so far. If you have Spanish-speaking contacts in your church or ministry, letting them know about the book is the easiest way to get a few more honest reviews.</li>
<li>When you're ready, <i>31 Days to a Victorious Mindset</i> could use the same work, and we still think a new cover would help it.</li></ul>
<div style="margin-top:40px;background:#0b0b0b;color:#fff;border-radius:10px;padding:26px 30px;display:flex;align-items:center;gap:26px">
<img src="{A}logo.jpg" style="height:.42in"><div style="font-size:10pt;line-height:1.55;color:#ddd"><b style="color:#fff;font-size:12pt">Thanks, Cameron.</b><br>Take your time going through this and let us know if you want anything changed (3 revisions are included). As soon as you approve it, we'll update the listings and start on the A+ Content.</div></div>""","Recommendations")

def codepage(lang,title):
    page(f"""<span class=tag>Appendix</span><h1>{title}<br><em>Description (HTML)</em></h1><div class=sub>Copy everything in the box into the KDP description field ({len(DESC[lang]):,} characters, the limit is 4,000).</div><pre>{html.escape(DESC[lang])}</pre>""","Appendix")
codepage('en','The Kingdom Perspective'); codepage('es','La Perspectiva del Reino')

open(S+'report_seo.html','w').write(f'<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{cover}{"".join(pages)}</body></html>')
