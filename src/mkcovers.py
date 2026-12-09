from PIL import Image, ImageDraw, ImageFont, ImageEnhance
import numpy as np
import os
F=os.path.dirname(os.path.abspath(__file__))+'/fonts/'
raw=Image.open('cover_en_raw.png').convert('RGB')
en=raw.crop((34,14,986,1490)).resize((1000,1512),Image.LANCZOS)
en=ImageEnhance.Contrast(en).enhance(1.04)
en.save('assets/cover_en.png')
# Spanish reconstruction
a=np.array(en).astype(float)
H,W,_=a.shape
top=490
out=a.copy()
xl=np.arange(3,14); xr=np.arange(W-22,W-4)
def uniform_filter1d(x,n,axis=0):
    k=np.ones(n)/n; return np.stack([np.convolve(np.pad(x[:,c],(n//2,n//2),mode="edge"),k,mode="valid") for c in range(x.shape[1])],1)
Lm=uniform_filter1d(np.median(a[:,xl],1),41,axis=0); Rm=uniform_filter1d(np.median(a[:,xr],1),41,axis=0)
for y in range(0,top+20):
    L=Lm[y]; R=Rm[y]
    t=(np.arange(W)/(W-1))[:,None]
    row=L*(1-t)+R*t
    if y<top: out[y]=row
    else:
        k=(y-top)/20; out[y]=row*(1-k)+a[y]*k
# smooth vertically
img=Image.fromarray(out.clip(0,255).astype('uint8'))
# keep top blue band from original
img.paste(en.crop((0,0,W,18)),(0,0))
d=ImageDraw.Draw(img)
red=(160,72,44); navy=(43,45,69)
def cinzel(sz,w=500):
    f=ImageFont.truetype(F+'Cinzel%5Bwght%5D.ttf',sz)
    try: f.set_variation_by_axes([w])
    except Exception as e: pass
    return f
def ctext(y,s,f,fill,track=0):
    if track:
        widths=[d.textlength(c,font=f) for c in s]; tw=sum(widths)+track*(len(s)-1); x=(W-tw)/2
        for c,wd in zip(s,widths): d.text((x,y),c,font=f,fill=fill); x+=wd+track
    else:
        tw=d.textlength(s,font=f); d.text(((W-tw)/2,y),s,font=f,fill=fill)
def caps(y,words,sz):
    big=cinzel(int(sz*1.22)); sm=cinzel(sz)
    parts=[]
    for wi,wd in enumerate(words.split(' ')):
        if wi: parts.append((' ',sm))
        parts.append((wd[0],big)); parts.append((wd[1:],sm))
    tw=sum(d.textlength(t,font=f) for t,f in parts); x=(W-tw)/2
    base=y+sm.getmetrics()[0]
    for t,f in parts:
        d.text((x,base),t,font=f,fill=red,anchor='ls'); x+=d.textlength(t,font=f)
ctext(78,'LA',cinzel(46),red,4)
caps(118,'PERSPECTIVA',118)
caps(262,'DEL REINO',118)
sub=ImageFont.truetype(F+'CormorantGaramond%5Bwght%5D.ttf',46); sub.set_variation_by_axes([700])
ctext(418,'FUERA DE ADÁN Y DENTRO DE CRISTO',sub,navy,1)
img.save('assets/cover_es.png')
