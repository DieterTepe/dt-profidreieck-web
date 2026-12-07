from playwright.sync_api import sync_playwright
R="file:///home/claude/dietertepe/"; O="/home/claude/pins/cap/"
def dreieck(pg,lang):
    pg.goto(R+f"test-dreieck/DT-ProfiDreieck_Test_1-1-0.html?lang={lang}"); pg.wait_for_timeout(1500)
    for i,v in enumerate("756"):
        pg.locator('#wizOverlay .pill').nth(i).click(); pg.wait_for_timeout(300)
        pg.locator(f"#val{i}").click(); pg.keyboard.type(v); pg.wait_for_timeout(150)
        btn=pg.locator("#wizNext")
        if btn.is_visible(): btn.click()
        else: pg.keyboard.press("Enter")
        pg.wait_for_timeout(450)
    pg.wait_for_timeout(1200)
    pg.locator("#resultCard").screenshot(path=O+f"dreieck_{lang}_erg.png")
    pg.locator("#graphCard").screenshot(path=O+f"dreieck_{lang}_graph.png")
def schraube(pg,lang,preset):
    pg.goto(R+f"dt-profischraube-web/DT-ProfiSchraube_Test.html?lang={lang}"); pg.wait_for_timeout(1500)
    pg.select_option("#presetSel",preset); pg.wait_for_timeout(1200)
    pg.locator("button").filter(has_text="Berechnen" if lang=="de" else "Calculate").first.click(); pg.wait_for_timeout(2500)
    pg.screenshot(path=O+f"schraube_{lang}_full.png",full_page=True)
def passung(pg,lang):
    pg.goto(R+f"dt-profipassung-web/DT-ProfiPassung_Testversion.html?lang={lang}"); pg.wait_for_timeout(2000)
    f=pg.locator("input.fit-input"); f.click(); f.press("Control+a"); f.press("Backspace"); f.type("25 H7/g6"); pg.wait_for_timeout(1200); f.evaluate("e=>e.blur()"); pg.wait_for_timeout(500)
    pg.locator("#outHead").locator("xpath=ancestor::section[1]").screenshot(path=O+f"passung_{lang}_erg.png")
    pg.locator("#vizHead").locator("xpath=ancestor::section[1]").screenshot(path=O+f"passung_{lang}_viz.png")
def schweiss(pg):
    pg.goto(R+"dt-profischweissnaht-web/DT-ProfiSchweissnaht_Testversion.html?lang=de"); pg.wait_for_timeout(2000)
    pg.select_option("#presetSel","rohr"); pg.wait_for_timeout(1200)
    pg.get_by_role("button",name="Berechnen",exact=True).first.click(); pg.wait_for_timeout(2500)
    pg.locator("#cardResult").screenshot(path=O+"schweiss_de_erg.png")
    pg.locator("#cardGrafik").screenshot(path=O+"schweiss_de_grafik.png")
    pg.goto(R+"dt-profischweissnaht-web/en/index.html"); pg.wait_for_timeout(1500)
    el=pg.locator("#weld-stress-formula")
    el.screenshot(path=O+"schweiss_en_formel.png")
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1400,"height":1000},device_scale_factor=2)
    pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='::-webkit-scrollbar{display:none}';document.head.appendChild(s)})")
    for name,fn in [("d_de",lambda:dreieck(pg,"de")),("d_en",lambda:dreieck(pg,"en")),("s_de",lambda:schraube(pg,"de","hydraulikzylinder")),("s_en",lambda:schraube(pg,"en","kombiniert_m16")),("p_de",lambda:passung(pg,"de")),("p_en",lambda:passung(pg,"en")),("w",lambda:schweiss(pg))]:
        try: fn(); print("ok",name)
        except Exception as e: print("FEHLER",name,str(e)[:300])
    b.close()
