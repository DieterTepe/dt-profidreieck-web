"""Gemeinsame Werkzeuge für die YouTube-Shorts (1080x1920, fast ohne Text).
Aufnahme: Playwright, Viewport 432x768, Faktor 2.5 -> 1080x1920.
Ablauf je Programm: capture (Bilder + Holds) -> Karten (cairo) -> build (Bildfolge) -> render (ffmpeg + Ton).
"""
import json, os, subprocess, math
import cv2, numpy as np, cairocffi as cairo

LIB = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1920
SC = 2.5
BG = (0.067, 0.102, 0.141); CY = (0.204, 0.765, 0.831); GD = (0.949, 0.722, 0.290)
WH = (0.906, 0.933, 0.957); MU = (0.55, 0.62, 0.70)

# ---------- Aufnahme ----------
RING = """(a)=>{let r=document.getElementById('__ring');if(!r){r=document.createElement('div');r.id='__ring';document.body.appendChild(r)}
 const R=a.pressed?18:24;
 r.style.cssText=`position:fixed;left:${a.x-R}px;top:${a.y-R}px;width:${2*R}px;height:${2*R}px;border-radius:50%;z-index:99999;pointer-events:none;`+
 (a.pressed?'background:rgba(52,195,212,.55);border:3px solid #e7eef4;box-shadow:0 0 0 8px rgba(52,195,212,.25)':'border:4px solid #34c3d4;background:rgba(52,195,212,.15);box-shadow:0 0 14px rgba(52,195,212,.8)');
 r.style.display=a.hide?'none':'block';}"""


class Cap:
    def __init__(self, pg, out):
        self.pg, self.out, self.shots = pg, out, []
        os.makedirs(out, exist_ok=True)

    def shot(self, name, hold, ev=None):
        self.pg.screenshot(path=f"{self.out}/{name}.jpg", type="jpeg", quality=92)
        self.shots.append({"f": name + ".jpg", "hold": hold, "ev": ev})

    def center(self, loc):
        bb = loc.bounding_box(); return bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2

    def tap(self, loc, base, hover=0.45, press=0.2):
        x, y = self.center(loc)
        self.pg.evaluate(RING, {"x": x, "y": y}); self.shot(base + "_h", hover)
        self.pg.evaluate(RING, {"x": x, "y": y, "pressed": True}); self.shot(base + "_p", press, "click")
        self.pg.evaluate(RING, {"x": 0, "y": 0, "hide": True})

    def rect(self, loc):
        """Rechteck eines Elements in Bildpixeln (1080x1920)."""
        bb = loc.bounding_box(); return [bb["x"] * SC, bb["y"] * SC, bb["width"] * SC, bb["height"] * SC]

    def top(self, loc, off=70):
        """Element an den oberen Rand scrollen (off = Abstand in CSS-px)."""
        loc.evaluate("e=>e.scrollIntoView({block:'start'})"); self.pg.evaluate(f"scrollTo(0,scrollY-{off})")
        self.pg.wait_for_timeout(350)

    def save(self, extra=None):
        d = {"shots": self.shots}; d.update(extra or {})
        json.dump(d, open(f"{self.out}/timeline.json", "w"), ensure_ascii=False, indent=1)


def browser(p):
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 432, "height": 768}, device_scale_factor=SC, has_touch=True)
    pg.add_init_script("document.addEventListener('DOMContentLoaded',()=>{const s=document.createElement('style');s.textContent='::-webkit-scrollbar{display:none}';document.head.appendChild(s)})")
    return b, pg


def leaf(pg, scope, text, exact=True):
    """Kleinstes Element mit genau diesem Text (oder enthaltend) unterhalb von scope (CSS-Selektor)."""
    return pg.evaluate("""([s,t,ex])=>{const els=[...document.querySelectorAll(s+' *')].filter(e=>e.children.length==0&&(ex?e.textContent.trim()===t:e.textContent.includes(t))&&e.getBoundingClientRect().height>0);
      if(!els.length)return null;const e=els[0];e.setAttribute('data-sh','1');const id='sh'+Math.random().toString(36).slice(2,8);e.dataset.shid=id;return id}""", [scope, text, exact])


def box_up(pg, shid, levels=5, minh=0):
    """Vom Text-Element nach oben bis zum umrahmten Kasten; Rechteck in Bildpixeln."""
    r = pg.evaluate("""([id,n,minh])=>{let el=document.querySelector(`[data-shid="${id}"]`);
      for(let i=0;i<n&&el.parentElement;i++){const cs=getComputedStyle(el);const r=el.getBoundingClientRect();
        if((parseFloat(cs.borderTopWidth)>0||parseFloat(cs.borderLeftWidth)>0||cs.backgroundColor!='rgba(0, 0, 0, 0)')&&r.height>=minh)break;el=el.parentElement}
      const r=el.getBoundingClientRect();return [r.left,r.top,r.width,r.height]}""", [shid, levels, minh])
    return [v * SC for v in r]


# ---------- Bilder ----------
def hl(src, dst, rects, pad=14):
    """Alles abdunkeln außer den Rechtecken, die gold umrahmt werden."""
    im = cv2.imread(src); out = (im * 0.35).astype(np.uint8)
    rects = [[x, y, min(w, W - x - pad - 24), h] for x, y, w, h in rects]
    for x, y, w, h in rects:
        x0, y0 = max(0, int(x - pad)), max(0, int(y - pad)); x1, y1 = min(W, int(x + w + pad)), min(H, int(y + h + pad))
        out[y0:y1, x0:x1] = im[y0:y1, x0:x1]
    cv2.imwrite(dst + ".png", out)
    s = cairo.ImageSurface.create_from_png(dst + ".png"); c = cairo.Context(s)
    c.set_source_rgb(*GD); c.set_line_width(9)
    for x, y, w, h in rects:
        rrect(c, x - pad, y - pad, w + 2 * pad, h + 2 * pad, 22); c.stroke()
    s.write_to_png(dst + ".png")
    cv2.imwrite(dst + ".jpg", cv2.imread(dst + ".png"), [cv2.IMWRITE_JPEG_QUALITY, 92]); os.remove(dst + ".png")


def rrect(c, x, y, w, h, r):
    c.new_sub_path(); c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 1.5 * math.pi); c.close_path()


def ctx():
    s = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); c = cairo.Context(s)
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, 0.09, 0.14, 0.19); g.add_color_stop_rgb(1, 0.04, 0.06, 0.09)
    c.set_source(g); c.paint(); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); return s, c


def text(c, t, x, y, size, col, weight=cairo.FONT_WEIGHT_BOLD, anchor="c"):
    c.select_font_face("Roboto", cairo.FONT_SLANT_NORMAL, weight); c.set_font_size(size)
    adv = c.text_extents(t)[4]; xx = x - adv / 2 if anchor == "c" else (x if anchor == "l" else x - adv)
    c.move_to(xx, y); c.set_source_rgb(*col); c.show_text(t)


def logo(c, y, size=150):
    im = cairo.ImageSurface.create_from_png(f"{LIB}/logo.png"); sc = size / im.get_width()
    c.save(); c.translate(W / 2 - size / 2, y); c.scale(sc, sc); c.set_source_surface(im, 0, 0); c.paint(); c.restore()


def head(c, name):
    logo(c, 90, 130); text(c, name, W / 2, 300, 58, WH)


def arrow(c, x0, y0, x1, y1, col, lw=9, hs=30):
    c.set_source_rgb(*col); c.set_line_width(lw); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    a = math.atan2(y1 - y0, x1 - x0)
    c.move_to(x1, y1); c.line_to(x1 - hs * math.cos(a - 0.45), y1 - hs * math.sin(a - 0.45))
    c.line_to(x1 - hs * math.cos(a + 0.45), y1 - hs * math.sin(a + 0.45)); c.close_path(); c.fill()


def end_card(path, name, results):
    s, c = ctx(); logo(c, 420, 220); text(c, name, W / 2, 760, 78, WH)
    y = 930
    for r in results:
        text(c, r, W / 2, y, 70, GD); y += 90
    y += 150
    c.move_to(118, y - 44); c.line_to(118, y); c.line_to(156, y - 22); c.close_path(); c.set_source_rgb(*CY); c.fill()
    text(c, "Rechenweg im ganzen Video", W / 2 + 30, y, 62, WH)
    text(c, "dt-profidreieck.de", W / 2, y + 108, 76, CY)
    s.write_to_png(path)


# ---------- Video ----------
def build(work, seq):
    """seq: Liste (bild, dauer, ereignis). Schreibt Bildfolge + events.json, gibt Dauer zurück."""
    out = f"{work}/out"; os.makedirs(out, exist_ok=True)
    lines, ev, tt = [], [], 0.0
    for i, (f, d, e) in enumerate(seq):
        im = cv2.imread(f); assert im is not None and im.shape[:2] == (H, W), (f, None if im is None else im.shape)
        cv2.imwrite(f"{out}/f{i:03d}.jpg", im, [cv2.IMWRITE_JPEG_QUALITY, 92])
        lines.append(f"file 'f{i:03d}.jpg'\nduration {d}")
        if e: ev.append([e, round(tt, 3)])
        tt += d
    lines.append(f"file 'f{len(seq) - 1:03d}.jpg'")
    open(f"{out}/list.txt", "w").write("\n".join(lines) + "\n")
    json.dump({"dur": round(tt, 3), "events": ev}, open(f"{out}/events.json", "w"))
    return tt


def render(work, dur, name):
    out = f"{work}/out"
    run = lambda cmd: subprocess.run(cmd, check=True)
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{out}/list.txt",
         "-vf", f"fps=30,format=yuv420p,fade=t=out:st={dur - 0.65:.2f}:d=0.6", "-c:v", "libx264", "-crf", "18",
         "-preset", "veryfast", "-pix_fmt", "yuv420p", "-r", "30", f"{out}/bild.tmp.mp4"])
    os.replace(f"{out}/bild.tmp.mp4", f"{out}/bild.mp4")
    run(["python3", f"{LIB}/audio_tpl.py", out])
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{out}/bild.mp4", "-i", f"{out}/ton_roh.wav", "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-af", f"loudnorm=I=-16:TP=-1.5,afade=t=out:st={dur - 0.95:.2f}:d=0.9", "-c:a", "aac", "-b:a", "160k",
         "-shortest", f"{out}/s.tmp.mp4"])
    os.replace(f"{out}/s.tmp.mp4", f"{work}/{name}")


def contact(paths, dst, w=270):
    from PIL import Image
    h = w * 16 // 9; im = Image.new("RGB", (len(paths) * (w + 6), h), "white")
    for i, p in enumerate(paths): im.paste(Image.open(p).convert("RGB").resize((w, h)), (i * (w + 6), 0))
    im.save(dst, quality=85)
