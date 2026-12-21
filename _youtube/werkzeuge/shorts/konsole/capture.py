import sys; sys.path.insert(0,'/home/claude/sh/lib')
from shortlib import *
from playwright.sync_api import sync_playwright
URL="file:///home/claude/dt-profischweissnaht-web/DT-ProfiSchweissnaht_Testversion.html"
def rect_el(pg,loc):
    bb=loc.bounding_box(); return [bb["x"]*SC,bb["y"]*SC,bb["width"]*SC,bb["height"]*SC]
with sync_playwright() as p:
    b,pg=browser(p); pg.goto(URL); pg.wait_for_timeout(2000)
    C=Cap(pg,"cap"); R={}
    C.shot("start",0.8)
    C.tap(pg.locator("#presetSel"),"sel")
    pg.select_option("#presetSel","konsole"); pg.wait_for_timeout(1200)
    C.shot("loaded",1.0,"pop")
    for sid,hold in [("acc_naht",1.5),("acc_geometrie",1.5),("acc_lasten",1.8)]:
        head=pg.locator(f"#{sid} > :first-child")
        head.evaluate("e=>e.scrollIntoView({block:'center'})"); pg.evaluate("scrollTo(0,scrollY)"); pg.wait_for_timeout(250)
        C.tap(head,"t_"+sid,0.35,0.18); head.click(); pg.wait_for_timeout(500)
        C.top(pg.locator(f"#{sid}"),60); C.shot("o_"+sid,hold)
    pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(300)
    btn=pg.get_by_role("button",name="Berechnen",exact=True)
    C.tap(btn,"calc"); btn.click(); pg.wait_for_timeout(2500)
    rc=pg.locator("#cardResult"); C.top(rc,60); C.shot("res",0.6,"chime")
    R["tiles"]=[box_up(pg,leaf(pg,'#cardResult',t),6,40) for t in ["a-Maß","Ausnutzung η"]]
    i=leaf(pg,'#cardResult','Nachweis erfüllt'); r=rect_el(pg,pg.locator('[data-shid="%s"]'%i)); R["ok"]=[r[0]-60,r[1]-12,r[2]+90,r[3]+24]
    gc=pg.locator("#cardGrafik"); C.top(gc,60); C.shot("naht",0.5)
    tg=pg.locator("#accBtn_weg_detail"); tg.evaluate("e=>e.scrollIntoView({block:'center'})"); pg.evaluate("scrollTo(0,scrollY)"); pg.wait_for_timeout(300)
    C.tap(tg,"weg"); tg.click(); pg.wait_for_timeout(900)
    for k,t in [("st_erf","26. Erforderliches a-Maß"),("st_gew","27. Gewähltes a-Maß"),("st_eta","25. Ausnutzungsgrad und Ampel")]:
        e=pg.locator("#cardWeg .rw-titel",has_text=t).first
        C.top(e,80); C.shot(k,0.5); R[k]=rect_el(pg,e.locator("xpath=.."))
    C.save(R); print(R)
    b.close()
