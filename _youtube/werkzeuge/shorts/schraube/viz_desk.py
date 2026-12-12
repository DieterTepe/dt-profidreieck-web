import sys; sys.path.insert(0,'/home/claude/sh/lib')
from shortlib import *
from playwright.sync_api import sync_playwright
import cv2
with sync_playwright() as p:
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg=b.new_page(viewport={"width":1600,"height":1000},device_scale_factor=2)
    pg.goto("file:///home/claude/dt-profischraube-web/DT-ProfiSchraube_Test.html"); pg.wait_for_timeout(1500)
    pg.select_option("#presetSel","kombiniert_m16"); pg.wait_for_timeout(800)
    pg.get_by_role("button",name="Berechnen",exact=True).first.click(); pg.wait_for_timeout(2000)
    s=pg.locator("#vizHead").locator("xpath=ancestor::section[1]").locator("svg.schaubild").first
    s.scroll_into_view_if_needed(); pg.wait_for_timeout(400); s.screenshot(path="cap/svg_desk.png")
    print(s.bounding_box())
    b.close()
