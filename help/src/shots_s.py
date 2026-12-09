import asyncio,sys
sys.path.insert(0,'/home/claude/guide')
from shots import run
async def step(name,coro):
    try: await coro
    except Exception as e: print('FAIL',name,str(e)[:260].replace('\n',' '))
async def fn(s,DT):
    pg=s.pg;B=DT.base
    async def a():
        await s.go(DT.U_S,'#home',B());await s.crop('s01_dashboard',0,(await s.ys('#app',0,True))+10)
    async def b():
        await s.go(DT.U_S,'#companies',B());await pg.locator('#addc').click();await pg.wait_for_timeout(300)
        f=pg.locator('#cbox form');await f.locator('[name=name]').fill('Lakeview Storefronts (sample)');await f.locator('[name=city]').fill('Chicago')
        await s.crop('s02_customers',0,(await s.ys('#app',0,True))+10)
    async def c():
        await s.go(DT.U_S,'#company-c1',B());await pg.locator('#addu').click();await pg.wait_for_timeout(400)
        f=pg.locator('#ivf');await f.locator('[name=full_name]').fill('Tom Becker');await f.locator('[name=email]').fill('tom.becker@samplewindows.com');await f.locator('[name=phone]').fill('+1 214-555-0102')
        await s.crop('s03_invite',0,(await s.yt('Machines'))+10)
    async def d():
        await s.go(DT.U_S,'#schedule',B());await pg.locator('#vnew').click();await pg.wait_for_timeout(400)
        f=pg.locator('#vf');await f.locator('#vco').select_option('c3');await f.locator('[name=visit_type]').select_option('installation');await f.locator('[name=days]').select_option('7');await f.locator('[name=tech_id]').select_option('t1');await pg.wait_for_timeout(300)
        await f.locator('[name=notes]').fill('New ALCOR IV: unloading on day 1')
        if await pg.locator('#vwk').count(): await pg.locator('#vwk').click()
        await s.crop('s04_schedule_form',(await s.ys('#vbox',0))-16,(await s.ys('#vbox',0,True))+16)
    async def e():
        await s.go(DT.U_S,'#docs',B());await s.crop('s05_docs_upload',0,(await s.yt('Coverage by model'))+420)
    async def f():
        await s.go(DT.U_A,'#users',B());await s.crop('s06_users',0,(await s.ys('#app',0,True))+10)
    async def g():
        await s.go(DT.U_A,'#report-r1',B());await s.crop('s07_report_admin',0,(await s.yt('Parts used') or 500)-6)
        await s.go(DT.U_S,'#requests',B());await s.crop('s08_requests',0,(await s.ys('#app',0,True))+10)
    async def h():
        await s.go(DT.U_S,'#home',B());await pg.locator('[data-ar]').first.click();await pg.wait_for_timeout(400)
        await s.crop('s09_access',(await s.yt('Access requests'))-14,(await s.ys('#arbox',0,True))+16)
    for n,c_ in (('home',a),('cust',b),('invite',c),('sched',d),('docs',e),('users',f),('report',g),('access',h)):await step(n,c_())
asyncio.run(run(fn))
