# পরীক্ষার সহায়ক: অ্যাপের সার্ভার-অনুরোধ localhost:8787-এর নকল সার্ভারে পাঠায়
import asyncio,urllib.request,json
from playwright.async_api import async_playwright
API='https://script.google.com/macros/s/TEST/exec'
OFF=set()
async def handler(route):
  r=route.request
  if r.url.startswith(API):
    if id(route.request.frame.page.context) in OFF:
      await route.abort();return
    body=r.post_data or ''
    def go():
      q=urllib.request.Request('http://localhost:8787/',data=body.encode(),method='POST');return urllib.request.urlopen(q).read().decode()
    txt=await asyncio.get_event_loop().run_in_executor(None,go)
    await route.fulfill(status=200,body=txt,headers={'Content-Type':'application/json','Access-Control-Allow-Origin':'*'});return
  if r.url.startswith('file://'):await route.continue_();return
  await route.abort()
