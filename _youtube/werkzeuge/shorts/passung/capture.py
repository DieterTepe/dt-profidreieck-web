import sys; sys.path.insert(0,'/home/claude/sh/lib')
from shortlib import *
from playwright.sync_api import sync_playwright
URL="file:///home/claude/dt-profipassung-web/DT-ProfiPassung_Testversion.html"
def rect_of(pg,shid,minh):
    r=pg.evaluate("""([id,mh])=>{let el=document.querySelector(`[data-shid="${id}"]`);while(el.parentElement&&el.getBoundingClientRect().height<mh)el=el.parentElement;const r=el.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}""",[shid,minh])
    return [v*SC for v in r]
with sync_playwright() as p:
    b,pg=browser(p); pg.goto(URL); pg.wait_for_timeout(2000)
    C=Cap(pg,"cap"); R={}
    pg.evaluate("scrollTo(0,180)"); pg.wait_for_timeout(300)
    C.shot("start",0.8)
    f=pg.locator("input.fit-input")
    C.tap(f,"field",0.4,0.2)
    f.click(); f.press("Control+a"); f.press("Backspace"); pg.wait_for_timeout(300)
    C.shot("empty",0.3)
    for i,ch in enumerate("25 H7/g6"):
        f.type(ch); pg.wait_for_timeout(120)
        if ch!=" ": C.shot(f"t{i}",0.2,"type")
    pg.wait_for_timeout(900); f.evaluate("e=>e.blur()"); pg.wait_for_timeout(400)
    C.shot("typed",1.0,"chime")
    res=pg.locator("#outHead").locator("xpath=ancestor::section[1]"); res.evaluate("e=>e.id='__res'")
    C.top(res,60); C.shot("res",0.6,"whoosh")
    R["tiles"]=[box_up(pg,leaf(pg,'#__res',t),6,60) for t in ["Mindestspiel","Höchstspiel"]]
    R["art"]=box_up(pg,leaf(pg,'#__res','Spielpassung · enger Gleitsitz',False),6,40)
    tg=pg.locator("button.rw-toggle").first
    tg.evaluate("e=>e.scrollIntoView({block:'center'})"); pg.evaluate("scrollTo(0,scrollY)"); pg.wait_for_timeout(300)
    C.tap(tg,"weg"); tg.click(); pg.wait_for_timeout(1300)
    pg.evaluate("document.querySelector('button.rw-toggle').parentElement.id='__rw'")
    a=leaf(pg,'#__rw','Höchstspiel'); el=pg.locator('[data-shid="%s"]'%a)
    el.evaluate("e=>e.scrollIntoView({block:'center'})"); pg.evaluate("scrollTo(0,scrollY)"); pg.wait_for_timeout(350)
    r1=rect_of(pg,a,40); r2=rect_of(pg,leaf(pg,'#__rw','Mindestspiel'),40)
    R["steps"]=[min(r1[0],r2[0]),r1[1],max(r1[2],r2[2]),r2[1]+r2[3]-r1[1]]
    C.shot("steps",0.5)
    viz=pg.locator("#vizHead").locator("xpath=ancestor::section[1]")
    C.top(viz,60); C.shot("viz",3.0,"whoosh")
    C.save(R); print(R)
    b.close()
