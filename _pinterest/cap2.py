from playwright.sync_api import sync_playwright
R="file:///home/claude/dietertepe/"; O="/home/claude/pins/cap/"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1400,"height":1000},device_scale_factor=2)
    pg.goto(R+"dt-profischraube-web/DT-ProfiSchraube_Test.html?lang=de"); pg.wait_for_timeout(1500)
    pg.select_option("#presetSel","kombiniert_m16"); pg.wait_for_timeout(1200)
    pg.locator("button").filter(has_text="Berechnen").first.click(); pg.wait_for_timeout(2500)
    pg.screenshot(path=O+"schraube_m16_full.png",full_page=True)
    pg.goto(R+"dt-profipassung-web/DT-ProfiPassung_Testversion.html?lang=de"); pg.wait_for_timeout(2000)
    pg.select_option("#presetSel","PV|0"); pg.wait_for_timeout(1300)
    pg.get_by_role("button",name="Berechnen",exact=True).first.click(); pg.wait_for_timeout(2200)
    box=pg.get_by_text("Pressverband (DIN 7190)",exact=True).first
    box.locator("xpath=..").screenshot(path=O+"passung_pv_box.png")
    pg.screenshot(path=O+"passung_pv_full.png",full_page=True)
    pg.goto(R+"dt-profischweissnaht-web/DT-ProfiSchweissnaht_Testversion.html?lang=de"); pg.wait_for_timeout(2000)
    pg.select_option("#presetSel","rohr"); pg.wait_for_timeout(1200)
    pg.get_by_role("button",name="Berechnen",exact=True).first.click(); pg.wait_for_timeout(2500)
    pg.locator("#accBtn_weg_detail").click(); pg.wait_for_timeout(1200)
    pg.locator("#cardWeg").screenshot(path=O+"schweiss_weg.png")
    b.close()
