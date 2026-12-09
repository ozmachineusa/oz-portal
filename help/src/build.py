"""Builds the portal guides from src/*.md:
   - web fragments  -> OUT/help/<role>.<lang>.html  (+ help/img/*.jpg)
   - print pages    -> /home/claude/guide/print/<name>.html (PDF made by pdf.py)"""
import re,html,os,base64,io
from PIL import Image
G='/home/claude/guide/';SRC=G+'src/';SH=G+'shots/';PR=G+'print/';WEB='/home/claude/oz-portal/help/'
os.makedirs(PR,exist_ok=True);os.makedirs(WEB+'img',exist_ok=True)
ROLES={'customer':'Customer','tech':'Technician','staff':'Office'}
VER={'en':'Version 1.0 · December 2026','tr':'Sürüm 1.0 · Aralık 2026'}
TXT={'en':{'toc':'Contents','fig':'Tap the picture to enlarge it.','sample':'The screens in this guide show sample data.'},
     'tr':{'toc':'İçindekiler','fig':'Büyütmek için resme dokunun.','sample':'Bu kılavuzdaki ekranlarda örnek veriler kullanılmıştır.'}}
def inline(t):
    t=html.escape(t,quote=False)
    t=re.sub(r'\*\*(.+?)\*\*',r'<b>\1</b>',t)
    t=re.sub(r'(?<![\w.>])((?:support|sales|info)@ozmachineusa\.com)',r'<a href="mailto:\1">\1</a>',t)
    t=t.replace('+1 833-390-0060','<a href="tel:+18333900060" style="white-space:nowrap">+1 833-390-0060</a>')
    return t
def parse(p):
    L=open(p,encoding='utf-8').read().split('\n');B=[];i=0;plain=False
    while i<len(L):
        l=L[i]
        if not l.strip():i+=1;continue
        if l.startswith('# '):B.append(('h1',l[2:]));i+=1
        elif l.startswith('> '):B.append(('sub',l[2:]));i+=1
        elif l.startswith('## '):B.append(('h2',l[3:]));i+=1
        elif l.startswith('### '):B.append(('h3',l[4:]));i+=1
        elif l.startswith('! '):B.append(('note',l[2:]));i+=1
        elif l.strip()=='[plain]':plain=True;i+=1
        elif l.startswith('[img:'):
            m=re.match(r'\[img:\s*(\S+)\s*\|\s*(.+?)\]\s*$',l);assert m,l;B.append(('img',m.group(1),m.group(2)));i+=1
        elif l.startswith('- '):
            it=[]
            while i<len(L) and L[i].startswith('- '):it.append(L[i][2:]);i+=1
            B.append(('ul',it))
        elif re.match(r'\d+\. ',l):
            it=[]
            while i<len(L) and re.match(r'\d+\. ',L[i]):it.append(re.sub(r'^\d+\. ','',L[i]));i+=1
            B.append(('ol',it))
        elif l.startswith('|'):
            rows=[]
            while i<len(L) and L[i].startswith('|'):rows.append([c.strip() for c in L[i].strip().strip('|').split('|')]);i+=1
            B.append(('table',rows,not plain));plain=False
        else:B.append(('p',l));i+=1
    return B
_sz={}
def webimg(name):
    """JPEG copy for the portal Help page (1200 px wide)."""
    if name in _sz:return _sz[name]
    im=Image.open(SH+name+'.png').convert('RGB');w=1200;h=round(im.height*w/im.width)
    im.resize((w,h),Image.LANCZOS).save(WEB+'img/'+name+'.jpg',quality=84,subsampling=0,optimize=True);_sz[name]=(w,h);return _sz[name]
_b64={}
def pdfimg(name):
    if name not in _b64:
        im=Image.open(SH+name+'.png').convert('RGB');w=1500;h=round(im.height*w/im.width);b=io.BytesIO()
        im.resize((w,h),Image.LANCZOS).save(b,'JPEG',quality=86,subsampling=0,optimize=True);_b64[name]=('data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode(),w,h)
    return _b64[name]
def body(B,lang,mode):
    """mode 'web' or 'pdf'. Returns (title, sub, toc[(id,text)], html)."""
    title=sub='';toc=[];o=[];n=0;first=True
    for b in B:
        k=b[0]
        if k=='h1':title=b[1]
        elif k=='sub':sub=b[1]
        elif k=='h2':
            n+=1;toc.append((f'hg-s{n}',b[1]));o.append(f'<h2 id="hg-s{n}">{inline(b[1])}</h2>')
        elif k=='h3':o.append(f'<h3>{inline(b[1])}</h3>')
        elif k=='p':o.append(f'<p>{inline(b[1])}</p>')
        elif k=='note':o.append(f'<div class="note">{inline(b[1])}</div>')
        elif k=='ul':o.append('<ul>'+''.join(f'<li>{inline(x)}</li>' for x in b[1])+'</ul>')
        elif k=='ol':o.append('<ol>'+''.join(f'<li>{inline(x)}</li>' for x in b[1])+'</ol>')
        elif k=='table':
            rows=b[1];hd=b[2];t='<div class="tw"><table>'
            if hd:t+='<tr>'+''.join(f'<th>{inline(c)}</th>' for c in rows[0])+'</tr>';rows=rows[1:]
            t+=''.join('<tr>'+''.join(f'<td>{inline(c)}</td>' for c in r)+'</tr>' for r in rows)+'</table></div>';o.append(t)
        elif k=='img':
            cap=html.escape(b[2])
            if mode=='web':
                w,h=webimg(b[1]);src=f'help/img/{b[1]}.jpg'
                o.append(f'<figure><a href="{src}" target="_blank" rel="noopener"><img src="{src}" width="{w}" height="{h}" loading="lazy" alt="{cap}"></a><figcaption>{cap}</figcaption></figure>')
            else:
                src,w,h=pdfimg(b[1]);tall=' class="tall"' if h/w>1.05 else ''
                o.append(f'<figure{tall}><img src="{src}" alt="{cap}"><figcaption>{cap}</figcaption></figure>')
    return title,sub,toc,'\n'.join(o)
CSS=open(G+'print.css',encoding='utf-8').read() if os.path.exists(G+'print.css') else ''
LOGO='data:image/png;base64,'+base64.b64encode(open('/home/claude/oz-portal/icons/logo-light.png','rb').read()).decode()
names={}
for role,RN in ROLES.items():
    for lang in ('en','tr'):
        B=parse(f'{SRC}{role}.{lang}.md')
        # web fragment
        title,sub,toc,h=body(B,lang,'web');T=TXT[lang]
        frag=(f'<div class="rule"></div><h1>{html.escape(title)}</h1><p class="lede">{html.escape(sub)}</p>'
              f'<nav class="toc" aria-label="{T["toc"]}">'+''.join(f'<a href="#help" data-hs="{i}">{html.escape(t)}</a>' for i,t in toc)+'</nav>'
              +h+f'<p class="ver">{T["sample"]} {VER[lang]}</p>')
        open(f'{WEB}{role}.{lang}.html','w',encoding='utf-8').write(frag)
        # print page
        title,sub,toc,h=body(B,lang,'pdf');fn=f'OZ-Portal-{RN}-Guide-{lang.upper()}'
        page=(f'<!DOCTYPE html><html lang="{lang}"><head><meta charset="utf-8"><title>{html.escape(title)} · Oz Machine USA</title><style>{CSS}\n'
              f'@page{{@bottom-left{{content:"Oz Machine USA · {title}"}}}}</style></head><body>'
              f'<header class="cover"><img class="logo" src="{LOGO}" alt="OZ MACHINE USA"><div class="tag">PORTAL · portal.ozmachineusa.com</div></header>'
              f'<div class="rule"></div><h1>{html.escape(title)}</h1><p class="lede">{html.escape(sub)}</p>'
              f'<nav class="toc"><div class="tt">{T["toc"]}</div>'+''.join(f'<a href="#{i}">{html.escape(t)}</a>' for i,t in toc)+'</nav>'
              +h+f'<p class="ver">{T["sample"]} {VER[lang]}<br>Oz Machine USA · 2690 West 3rd Court, Hialeah, FL 33010 · +1 833-390-0060 · support@ozmachineusa.com</p></body></html>')
        open(PR+fn+'.html','w',encoding='utf-8').write(page);names[fn]=(role,lang);print(fn,len(B),'blocks',len(toc),'sections')
