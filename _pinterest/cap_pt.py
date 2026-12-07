from playwright.sync_api import sync_playwright
R="file:///home/claude/dietertepe/"; O="/home/claude/pins/cap/"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1400,"height":1000},device_scale_factor=2)
    # Dreieck
    pg.goto(R+"test-dreieck/DT-ProfiDreieck_Test_1-1-0.html?lang=pt"); pg.wait_for_timeout(1500)
    for i,v in enumerate("756"):
        pg.locator('#wizOverlay .pill').nth(i).click(); pg.wait_for_timeout(300)
        pg.locator(f"#val{i}").click(); pg.keyboard.type(v); pg.wait_for_timeout(150)
        btn=pg.locator("#wizNext")
        if btn.is_visible(): btn.click()
        else: pg.keyboard.press("Enter")
        pg.wait_for_timeout(450)
    pg.wait_for_timeout(1200)
    pg.locator("#resultCard").screenshot(path=O+"dreieck_pt_erg.png")
    # Schraube
    pg.goto(R+"dt-profischraube-web/DT-ProfiSchraube_Test.html?lang=pt"); pg.wait_for_timeout(1500)
    pg.select_option("#presetSel","hydraulikzylinder"); pg.wait_for_timeout(1200)
    btns=pg.locator("button").all_text_contents(); print([t.strip() for t in btns if t.strip()][:25])
    pg.locator("button").filter(has_text="Calcular").first.click(); pg.wait_for_timeout(2500)
    pg.screenshot(path=O+"schraube_pt_full.png",full_page=True)
    # Passung
    pg.goto(R+"dt-profipassung-web/DT-ProfiPassung_Testversion.html?lang=pt"); pg.wait_for_timeout(2000)
    f=pg.locator("input.fit-input"); f.click(); f.press("Control+a"); f.press("Backspace"); f.type("25 H7/g6"); pg.wait_for_timeout(1200); f.evaluate("e=>e.blur()"); pg.wait_for_timeout(500)
    pg.locator("#outHead").locator("xpath=ancestor::section[1]").screenshot(path=O+"passung_pt_erg.png")
    pg.locator("#vizHead").locator("xpath=ancestor::section[1]").screenshot(path=O+"passung_pt_viz.png")
    # Schweissnaht
    pg.goto(R+"dt-profischweissnaht-web/DT-ProfiSchweissnaht_Testversion.html?lang=pt"); pg.wait_for_timeout(2000)
    pg.select_option("#presetSel","rohr"); pg.wait_for_timeout(1200)
    pg.locator("button").filter(has_text="Calcular").first.click(); pg.wait_for_timeout(2500)
    pg.locator("#cardResult").screenshot(path=O+"schweiss_pt_erg.png")
    b.close()
