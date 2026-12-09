import asyncio,sys
sys.path.insert(0,'/home/claude/guide')
from shots import run
async def fn(s,DT):
    pg=s.pg;C=lambda:DT.for_customer(DT.base())
    await s.go(None,'#x',C());await s.crop('c01_login',0,(await s.ys('#app',0,True))+10)
    await s.go(DT.U_C,'#home',C());await s.crop('c02_machines',0,(await s.ys('.grid',0,True))+30)
    await pg.locator('#cadd').click();await pg.wait_for_timeout(300)
    f=pg.locator('#cbox form');await f.locator('select[name=model_id]').select_option('GALAXY_IV');await f.locator('input[name=serial_no]').fill('034/260118');await f.locator('input[name=location_note]').fill('Line 2')
    await s.crop('c03_addmachine',(await s.yt('My machines','h1'))-30,(await s.ys('#cbox',0,True))+20)
    await s.go(DT.U_C,'#machine-m1',DT.for_machine(C(),'m1'));await s.crop('c04_machine',0,(await s.yt('Photos'))-10)
    await s.go(DT.U_C,'#library',C());await pg.evaluate("(()=>{document.querySelectorAll('[data-sch]').forEach(e=>{const o=[...e.options].find(o=>o.value&&!o.disabled);if(o){e.value=o.value;e.dispatchEvent(new Event('change',{bubbles:true}))}})})()");await pg.wait_for_timeout(200);await s.crop('c05_library',0,(await s.ys('.card',1,True))+24)
    await s.go(DT.U_C,'#newreq-m1',C());f=pg.locator('#rf');await f.locator('[name=subject]').fill('Saw blade motor makes noise');await f.locator('[name=details]').fill('Moving head, since Monday. No error message on the screen.')
    await pg.get_by_role('button',name='Add part').click();await pg.wait_for_timeout(200)
    try:
        await pg.locator('#rf [placeholder="Part no."]').first.fill('OZ-31144');await pg.locator('#rf [placeholder="Description"]').first.fill('Drive belt, moving head')
    except Exception as e:print('part row',str(e)[:120])
    await s.crop('c06_newreq',0,(await s.ys('#rf',0,True))+24)
    await s.go(DT.U_C,'#requests',C());await s.crop('c07_requests',0,(await s.ys('table',0,True))+40)
    await s.go(DT.U_C,'#reports',C());await s.crop('c08_reports',0,(await s.ys('table',0,True))+40)
    await s.go(DT.U_C,'#report-r1',C());await s.crop('c09_report',0,(await s.ys('table',-1,True) or 600)+40)
    await s.go(DT.U_C,'#account',C());await s.crop('c10_account',0,(await s.ys('.card',-1,True))+30)
asyncio.run(run(fn))
