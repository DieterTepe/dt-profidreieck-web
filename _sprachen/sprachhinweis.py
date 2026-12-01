"""Sprachhinweis fuer alle Startseiten (DE/EN/PT).

Ist der Browser auf eine andere Sprache eingestellt als die Seite und gibt es
diese Fassung (hreflang-Link im Kopf), erscheint unten ein kleiner Hinweis
in der Browsersprache, z. B. "This page is also available in English → Switch".
Keine automatische Weiterleitung (Google rät davon ab).
Wer wechselt, den Hinweis schliesst oder selbst eine Flagge antippt, sieht ihn
nicht wieder (localStorage "dtp-sprache").

Wird von sprachen.py und startseiten.py vor </body> eingesetzt; idempotent.
"""
import re

ANFANG, ENDE = "<!-- SPRACHHINWEIS -->", "<!-- /SPRACHHINWEIS -->"

BLOCK = ANFANG + """
<style>
  .dtp-sh { position:fixed; left:50%; bottom:16px; transform:translateX(-50%); z-index:9999;
    width:calc(100% - 24px); max-width:520px; box-sizing:border-box;
    display:flex; align-items:center; gap:10px; padding:10px 10px 10px 16px;
    background:#0f1b2d; color:#f2f7fb; border:1px solid #2b3d52; border-radius:14px;
    box-shadow:0 10px 30px rgba(0,0,0,.35); font:500 15px/1.35 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; }
  .dtp-sh span { flex:1; }
  .dtp-sh a { flex:none; background:#34c3d4; color:#062128; font-weight:800; text-decoration:none;
    padding:8px 14px; border-radius:999px; }
  .dtp-sh button { flex:none; background:none; border:0; color:#b4c4d1; font-size:22px; line-height:1;
    padding:4px 8px; cursor:pointer; }
  @media print { .dtp-sh { display:none; } }
</style>
<script>
(function () {
  var TXT = {
    de: ["Diese Seite gibt es auch auf Deutsch.", "Wechseln", "Schließen"],
    en: ["This page is also available in English.", "Switch", "Close"],
    pt: ["Esta página também está disponível em português.", "Mudar", "Fechar"]
  };
  var KEY = "dtp-sprache";
  function merken(v) { try { localStorage.setItem(KEY, v); } catch (e) {} }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("body a[hreflang]");
    if (a) merken(a.getAttribute("hreflang"));
  });
  try { if (localStorage.getItem(KEY)) return; } catch (e) { return; }
  var seite = (document.documentElement.lang || "de").slice(0, 2).toLowerCase();
  var liste = navigator.languages && navigator.languages.length ? navigator.languages : [navigator.language || ""];
  var ziel = null;
  for (var i = 0; i < liste.length; i++) {
    var l = String(liste[i]).slice(0, 2).toLowerCase();
    if (TXT[l]) { ziel = l; break; }
  }
  if (!ziel || ziel === seite) return;
  var link = document.querySelector('link[rel="alternate"][hreflang="' + ziel + '"]');
  if (!link) return;
  var t = TXT[ziel], box = document.createElement("div");
  box.className = "dtp-sh"; box.lang = ziel; box.setAttribute("role", "region"); box.setAttribute("aria-label", t[0]);
  var s = document.createElement("span"); s.textContent = t[0];
  var a = document.createElement("a"); a.href = link.href; a.hreflang = ziel; a.textContent = t[1] + " \\u2192";
  var b = document.createElement("button"); b.type = "button"; b.setAttribute("aria-label", t[2]); b.textContent = "\\u00d7";
  b.onclick = function () { merken(seite); box.remove(); };
  box.appendChild(s); box.appendChild(a); box.appendChild(b);
  document.body.appendChild(box);
})();
</script>
""" + ENDE + "\n"


def entfernen(html):
    return re.sub(re.escape(ANFANG) + r".*?" + re.escape(ENDE) + r"\n?", "", html, flags=re.S)


def einsetzen(html):
    html = entfernen(html)
    i = html.rfind("</body>")
    if i < 0:
        raise SystemExit("Sprachhinweis: </body> nicht gefunden")
    return html[:i] + BLOCK + html[i:]
