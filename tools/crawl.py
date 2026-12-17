import asyncio,urllib.request,json,sys
import os
exec(open(os.path.join(os.path.dirname(__file__),'testkit.py')).read())
SITE=sys.argv[1];OUT=sys.argv[2];DATA=sys.argv[3]
async def main():
  urllib.request.urlopen('http://localhost:8787/__reset').read()
  urllib.request.urlopen(urllib.request.Request('http://localhost:8787/__load',data=open(DATA,'rb').read(),method='POST')).read()
  res={};errs=[]
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for role,pin in (('dir','1111'),('office','2222'),('gk','3333'),('gkh','4444')):
      ctx=await b.new_context(viewport={'width':390,'height':844});await ctx.route('**/*',handler)
      pg=await ctx.new_page();pg.on('pageerror',lambda e,r=role:errs.append(r+': '+str(e)))
      await pg.add_init_script("Date.now=(o=>()=>o()-0)(Date.now)")
      await pg.goto(f'file://{SITE}/index.html');await pg.wait_for_timeout(600)
      await pg.locator(f'[data-act="pin:{role}"]').click();await pg.wait_for_timeout(200)
      for i,d in enumerate(pin): await pg.locator(f'#p{i}').fill(d)
      await pg.wait_for_timeout(4000)
      X=lambda s: pg.evaluate("s=>window.__x(s)",s)
      dash=await pg.evaluate("document.getElementById('app').innerText")
      keys=await pg.evaluate("[...new Set([...document.querySelectorAll('[data-act^=\"open:\"]')].map(e=>e.dataset.act.slice(5)))]")
      R={'_dash':{'main':dash}}
      await pg.screenshot(path=f'{OUT}_{role}__dash.png')
      for k in keys:
        await X(f"V={{p:'dash'}};modal='';render()");await pg.wait_for_timeout(100)
        loc=pg.locator(f'[data-act="open:{k}"]').first
        try: await loc.click(timeout=3000)
        except Exception as e: R[k]={'main':'CLICK FAIL'};continue
        await pg.wait_for_timeout(250)
        main=await pg.evaluate("document.getElementById('app').innerText")
        await pg.screenshot(path=f'{OUT}_{role}_{k}.png',full_page=False)
        tabs={}
        acts=await pg.evaluate("[...document.querySelectorAll('.seg button[data-act], .tabs button[data-act]')].map(e=>[e.dataset.act,e.innerText.trim()])")
        state=await X("JSON.stringify(V)")
        for a,lab in acts:
          await X(f"V={state};modal='';render()")
          try:
            await pg.locator(f'[data-act="{a}"]').first.click(timeout=2000);await pg.wait_for_timeout(200)
            tabs[lab or a]=await pg.evaluate("document.getElementById('app').innerText")
          except Exception as e: tabs[lab or a]='CLICK FAIL'
        R[k]={'main':main,'tabs':tabs}
      res[role]=R;await ctx.close()
    await b.close()
  json.dump({'pages':res,'errs':errs},open(OUT+'.json','w'),ensure_ascii=False,indent=1)
  print(OUT,{r:len(v) for r,v in res.items()},'errs',len(errs),errs[:3])
asyncio.run(main())
