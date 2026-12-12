from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":560,"height":1000},device_scale_factor=3)
    pg.goto("file:///home/claude/dt-profipassung-web/DT-ProfiPassung_Testversion.html"); pg.wait_for_timeout(1500)
    f=pg.locator("input.fit-input"); f.click(); f.press("Control+a"); f.press("Backspace"); f.type("25 H7/g6"); pg.wait_for_timeout(900); f.evaluate("e=>e.blur()"); pg.wait_for_timeout(500)
    s=pg.locator("#vizHead").locator("xpath=ancestor::section[1]")
    s.scroll_into_view_if_needed(); pg.wait_for_timeout(400); s.screenshot(path="cap/viz_desk.png"); print(s.bounding_box())
    b.close()
