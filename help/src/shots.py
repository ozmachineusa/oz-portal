import asyncio,json,sys,os
sys.path.insert(0,'/home/claude/guide')
import data as DT
from playwright.async_api import async_playwright
OUT='/home/claude/guide/shots/'
FAKE="(()=>{const T=new Date(2026,11,14,10,30,0).getTime(),R=Date;class D extends R{constructor(...a){a.length?super(...a):super(T)}static now(){return T}};window.Date=D})()"
class S:
    def __init__(s,pg):s.pg=pg;s.errs=[]
    async def go(s,me,h,d=None,wait=700):
        u={'id':me['id'],'email':me['email'],'user_metadata':{'pw_set':True}} if me else None
        await s.pg.evaluate("([d,m,u,h])=>{if(d)window.__data=d;return window.__go(m,u,h)}",[d,me,u,h]);await s.pg.wait_for_timeout(wait)
    async def shot(s,name,top=0,height=None,sel=None,pad=0):
        if sel:
            el=s.pg.locator(sel).first;await el.scroll_into_view_if_needed();await el.screenshot(path=OUT+name+'.png')
        else:
            await s.pg.screenshot(path=OUT+name+'.png',full_page=True)
            if height or top:
                from PIL import Image
                im=Image.open(OUT+name+'.png');k=im.width/1200;h=im.height if not height else min(im.height,int((top+height)*k));im.crop((0,int(top*k),im.width,h)).save(OUT+name+'.png')
        print('shot',name,'| errors so far:',len(s.errs))
    async def ys(s,sel,nth=0,bottom=False):
        return await s.pg.evaluate("([q,n,b])=>{const e=[...document.querySelectorAll(q)].at(n);if(!e)return null;const r=e.getBoundingClientRect();return (b?r.bottom:r.top)+window.scrollY}",[sel,nth,bottom])
    async def yt(s,text,tag='h2,h3,h1',bottom=False):
        return await s.pg.evaluate("([t,q,b])=>{const e=[...document.querySelectorAll(q)].find(x=>x.textContent.trim().startsWith(t));if(!e)return null;const r=e.getBoundingClientRect();return (b?r.bottom:r.top)+window.scrollY}",[text,tag,bottom])
    async def crop(s,name,y0,y1,x0=0,x1=1200):
        from PIL import Image
        await s.pg.evaluate('window.scrollTo(0,0)');await s.pg.wait_for_timeout(150);await s.pg.screenshot(path=OUT+name+'.png',full_page=True);im=Image.open(OUT+name+'.png');k=im.width/1200
        y0=max(0,y0 or 0);y1=min(im.height/k,y1 if y1 else im.height/k);im.crop((int(x0*k),int(y0*k),int(x1*k),int(y1*k))).save(OUT+name+'.png');print('shot',name,im.size,'->',(int((y1-y0)*k)),'| errors:',len(s.errs))
async def run(fn):
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    cx=await b.new_context(viewport={'width':1200,'height':820},device_scale_factor=1.5,timezone_id='America/Chicago',locale='en-US')
    await cx.add_init_script(FAKE);pg=await cx.new_page();s=S(pg)
    pg.on('pageerror',lambda e:s.errs.append(str(e)[:300]));pg.on('console',lambda m:s.errs.append('console: '+m.text[:200]) if m.type=='error' and 'favicon' not in m.text and 'fonts' not in m.text and 'ERR_' not in m.text else None)
    await pg.goto('http://localhost:8765/t_.html#x');await pg.wait_for_timeout(1200)
    await fn(s,DT)
    print('ERRORS:',s.errs[:8]);await b.close()
