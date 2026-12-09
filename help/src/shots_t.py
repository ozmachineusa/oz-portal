import asyncio,sys
sys.path.insert(0,'/home/claude/guide')
from shots import run
async def step(name,coro):
    try: await coro
    except Exception as e: print('FAIL',name,str(e)[:260].replace('\n',' '))
async def fn(s,DT):
    pg=s.pg;B=DT.base
    async def a():
        d=B();d['service_reports'][1]['daily_log']=[];await s.go(DT.U_T,'#home',d,1000);await s.crop('t01_dashboard',0,(await s.ys('#app',0,True))+10)
    async def b():
        await s.go(DT.U_T,'#schedule',B());await s.crop('t02_schedule',0,(await s.yt('Upcoming'))+260)
        await pg.locator('.cv[data-v="v2"]').first.click();await pg.wait_for_timeout(300);await s.crop('t03_visitcard',(await s.ys('#vbox',0))-16,(await s.ys('#vbox',0,True))+16)
    async def c():
        await s.go(DT.U_T,'#report-r2',B(),1200)
        print('H2:',await pg.evaluate("[...document.querySelectorAll('#app h2,#app h3')].map(e=>e.textContent.trim().slice(0,40)).join(' | ')"))
        y=[await s.yt(t) for t in ('Machines on this visit','Parts used on this visit','Spare parts requested','Photos','Signatures')];print('ys',y)
        end=(await s.ys('#app',0,True))+10
        await s.crop('t04_form_top',0,y[0]-8);await s.crop('t05_form_machines',y[0]-14,y[1]-8);await s.crop('t06_form_parts',y[1]-14,y[3]-8);await s.crop('t07_form_photos',y[3]-14,y[4]-8);await s.crop('t08_form_sign',y[4]-14,end)
    async def d():
        await s.go(DT.U_T,'#scan',B());await s.crop('t09_scan',0,(await s.ys('#app',0,True))+10)
    async def e():
        await s.go(DT.U_T,'#company-c1',B());await s.crop('t10_company',0,(await s.ys('#app',0,True))+10)
    async def f():
        await s.go(DT.U_T,'#machine-m1',DT.for_machine(B(),'m1'));await s.crop('t11_machine',0,(await s.yt('Documents'))-6)
        await s.go(DT.U_T,'#label-m1',B());await s.crop('t12_label',0,(await s.ys('#app p',-1))-6)
    async def g():
        await s.go(DT.U_T,'#requests',B());await s.crop('t13_requests',0,(await s.ys('#app',0,True))+10)
        await s.go(DT.U_T,'#docs',B());await s.crop('t14_docs',0,(await s.yt('All documents'))+330)
    for n,c_ in (('home',a),('sched',b),('report',c),('scan',d),('company',e),('machine',f),('req',g)):await step(n,c_())
asyncio.run(run(fn))
