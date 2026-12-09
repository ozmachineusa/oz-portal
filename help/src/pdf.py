import asyncio,glob,os
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);pg=await b.new_page()
    os.makedirs('/home/claude/guide/pdf',exist_ok=True)
    for f in sorted(glob.glob('/home/claude/guide/print/*.html')):
        await pg.goto('file://'+f);await pg.wait_for_timeout(400)
        o='/home/claude/guide/pdf/'+os.path.basename(f)[:-5]+'.pdf'
        await pg.pdf(path=o,prefer_css_page_size=True,print_background=True,tagged=True,outline=True)
        print(os.path.basename(o),os.path.getsize(o)//1024,'KB')
    await b.close()
asyncio.run(main())
