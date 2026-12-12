import sys; sys.path.insert(0,'/home/claude/sh/lib')
from shortlib import *
from playwright.sync_api import sync_playwright
URL="file:///home/claude/dt-profischraube-web/DT-ProfiSchraube_Test.html"
def up_wide(pg,shid,minw):
    r=pg.evaluate("""([id,mw])=>{let el=document.querySelector(`[data-shid="${id}"]`);while(el.parentElement&&el.getBoundingClientRect().width<mw)el=el.parentElement;const r=el.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}""",[shid,minw])
    return [v*SC for v in r]
def up_tall(pg,shid,minh):
    r=pg.evaluate("""([id,mh])=>{let el=document.querySelector(`[data-shid="${id}"]`);while(el.parentElement&&el.getBoundingClientRect().height<mh)el=el.parentElement;const r=el.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}""",[shid,minh])
    return [v*SC for v in r]
with sync_playwright() as p:
    b,pg=browser(p); pg.goto(URL); pg.wait_for_timeout(2000)
    C=Cap(pg,"cap"); R={}
    C.shot("start",0.8)
    C.tap(pg.locator("#presetSel"),"sel")
    pg.select_option("#presetSel","kombiniert_m16"); pg.wait_for_timeout(1300)
    C.shot("loaded",1.0,"pop")
    det=pg.locator("details.form-group")
    C.top(det.nth(0),60); C.shot("in1",1.6)
    sm=det.nth(3).locator("summary"); sm.evaluate("e=>e.scrollIntoView({block:'center'})"); pg.wait_for_timeout(300)
    C.tap(sm,"bel"); sm.click(); pg.wait_for_timeout(500)
    C.top(det.nth(3),60); C.shot("in2",1.8)
    pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(300)
    btn=pg.get_by_role("button",name="Berechnen",exact=True).first
    C.tap(btn,"calc"); btn.click(); pg.wait_for_timeout(2500)
    res=pg.locator("#outHead").locator("xpath=ancestor::section[1]"); res.evaluate("e=>e.id='__res'")
    C.top(res,60); C.shot("res",0.6,"chime")
    R["tiles"]=[box_up(pg,leaf(pg,'#__res',v),6,40) for v in ['1,25','1,38','1,30']]
    # M_A-Zeile
    i=leaf(pg,'#__res','M_A'); el=pg.locator('[data-shid="%s"]'%i); el.evaluate("e=>e.scrollIntoView({block:'center'})"); pg.wait_for_timeout(300)
    C.shot("ma",0.5); R["ma"]=up_wide(pg,i,300)
    # Rechenweg
    sm=pg.locator("details.rechenweg > summary"); sm.evaluate("e=>e.scrollIntoView({block:'center'})"); pg.wait_for_timeout(300)
    C.tap(sm,"weg"); sm.click(); pg.wait_for_timeout(900)
    for k,t in [("st_ma","Anziehdrehmoment M_A"),("st_sf","Sicherheit gegen Fließen S_F")]:
        i=leaf(pg,'details.rechenweg',t); el=pg.locator('[data-shid="%s"]'%i)
        C.top(el,80); C.shot(k,0.5); R[k]=up_tall(pg,i,90)
    viz=pg.locator("#vizHead").locator("xpath=ancestor::section[1]")
    C.top(viz,60); C.shot("viz",2.8,"whoosh")
    C.save(R); print(R)
    b.close()
