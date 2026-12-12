import json
from playwright.sync_api import sync_playwright
URL="file:///home/claude/test-dreieck/DT-ProfiDreieck_Test_1-1-0.html"
OUT="/home/claude/sh/dreieck/cap/"
import os; os.makedirs(OUT,exist_ok=True)
RING="""(a)=>{let r=document.getElementById('__ring');if(!r){r=document.createElement('div');r.id='__ring';document.body.appendChild(r)}
 const R=a.pressed?16:22;
 r.style.cssText=`position:fixed;left:${a.x-R}px;top:${a.y-R}px;width:${2*R}px;height:${2*R}px;border-radius:50%;z-index:99999;pointer-events:none;`+
 (a.pressed?'background:rgba(52,195,212,.55);border:3px solid #e7eef4;box-shadow:0 0 0 8px rgba(52,195,212,.25)':'border:3px solid #34c3d4;background:rgba(52,195,212,.15);box-shadow:0 0 14px rgba(52,195,212,.8)');
 r.style.display=a.hide?'none':'block';}"""
shots=[]
def shot(pg,name,hold,ev=None):
    pg.screenshot(path=OUT+name+".jpg",type="jpeg",quality=92); shots.append({"f":name+".jpg","hold":hold,"ev":ev})
def center(loc):
    bb=loc.bounding_box(); return bb["x"]+bb["width"]/2, bb["y"]+bb["height"]/2
def tap(pg,loc,base,h=0.45,p=0.2):
    x,y=center(loc)
    pg.evaluate(RING,{"x":x,"y":y}); shot(pg,base+"_h",h)
    pg.evaluate(RING,{"x":x,"y":y,"pressed":True}); shot(pg,base+"_p",p,"click")
    pg.evaluate(RING,{"x":0,"y":0,"hide":True}); loc.click(); pg.wait_for_timeout(450)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    ctx=b.new_context(viewport={"width":432,"height":768},device_scale_factor=2.5,is_mobile=True,has_touch=True)
    pg=ctx.new_page(); pg.goto(URL); pg.wait_for_timeout(1800)
    pg.add_style_tag(content="*{caret-color:#34c3d4} ::-webkit-scrollbar{display:none}")
    vals=[("Länge a","400"),("Länge b","250"),("Winkel γ","70")]
    for i,(t,v) in enumerate(vals):
        shot(pg,f"w{i}",0.9 if i==0 else 0.5)
        tap(pg,pg.locator(f'#wizOverlay .pill[title="{t}"]'),f"w{i}_pill")
        f=pg.locator(f"#val{i}"); f.evaluate("e=>e.scrollIntoView({block:'center'})"); pg.wait_for_timeout(250)
        shot(pg,f"w{i}_f",0.35)
        for j,ch in enumerate(v):
            pg.keyboard.type(ch); pg.wait_for_timeout(90); shot(pg,f"w{i}_t{j}",0.16 if j<len(v)-1 else 0.6,"type")
        btn=pg.locator("#wizNext")
        if btn.is_visible():
            btn.evaluate("e=>e.scrollIntoView({block:'center'})"); pg.wait_for_timeout(200)
            tap(pg,btn,f"w{i}_n",0.3,0.18)
        else: pg.keyboard.press("Enter"); pg.wait_for_timeout(450)
    pg.wait_for_timeout(1200)
    rc=pg.locator("#resultCard"); rc.evaluate("e=>e.scrollIntoView({block:'start'})"); pg.evaluate("scrollBy(0,-12)"); pg.wait_for_timeout(500)
    shot(pg,"res",2.0,"chime")
    tiles=pg.evaluate("""()=>{const o={};document.querySelectorAll('#resultCard .res').forEach(r=>{const k=r.querySelector('.k')?.textContent.trim();const b=r.getBoundingClientRect();o[k]=[b.left,b.top,b.width,b.height,r.textContent.trim().replace(/\\s+/g,' ')]});return o}""")
    print(json.dumps(tiles,ensure_ascii=False))
    tg=pg.locator("#traceToggle"); tg.evaluate("e=>e.scrollIntoView({block:'center'})"); pg.wait_for_timeout(300)
    tap(pg,tg,"tg",0.4,0.2); pg.wait_for_timeout(1200)
    steps=pg.evaluate("""()=>[...document.querySelectorAll('#traceBody .tstep')].map((s,i)=>({i,t:s.querySelector('.tstep-title')?.textContent.trim(),txt:s.textContent.trim().replace(/\\s+/g,' ').slice(0,140)}))""")
    for s in steps: print(s)
    json.dump({"shots":shots,"tiles":tiles,"steps":steps},open(OUT+"timeline.json","w"),ensure_ascii=False,indent=1)
    ctx.storage_state(path=OUT+"state.json")
    # Schritte als Einzelbilder (Ansicht oben am Schritt)
    n=len(steps)
    for i in range(n):
        pg.evaluate(f"document.querySelectorAll('#traceBody .tstep')[{i}].scrollIntoView({{block:'start'}})"); pg.evaluate("scrollBy(0,-60)"); pg.wait_for_timeout(250)
        pg.screenshot(path=OUT+f"st{i}.jpg",type="jpeg",quality=92)
    gc=pg.locator("#graphCard"); gc.evaluate("e=>e.scrollIntoView({block:'center'})"); pg.wait_for_timeout(500)
    pg.screenshot(path=OUT+"zeich.jpg",type="jpeg",quality=92)
    b.close()
