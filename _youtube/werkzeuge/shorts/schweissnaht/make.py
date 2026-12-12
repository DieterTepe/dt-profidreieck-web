import sys, json; sys.path.insert(0,'/home/claude/sh/lib')
from shortlib import *
os.makedirs("cards",exist_ok=True); os.makedirs("hl",exist_ok=True)
s,c=ctx(); head(c,"DT-ProfiSchweissnaht")
cx=W/2; base=1080; pw=260; ph=420
# Platte
c.rectangle(cx-380,base,760,70); c.set_source_rgba(*MU,0.2); c.fill_preserve(); c.set_source_rgb(*MU); c.set_line_width(5); c.stroke()
# Rohr (Ansicht) mit Wanddicke
c.rectangle(cx-pw/2,base-ph,pw,ph); c.set_source_rgba(*CY,0.18); c.fill_preserve(); c.set_source_rgb(*CY); c.set_line_width(6); c.stroke()
c.set_source_rgba(*CY,0.6); c.set_line_width(3); c.set_dash([16,10])
for x in (cx-pw/2+28,cx+pw/2-28): c.move_to(x,base-ph); c.line_to(x,base); c.stroke()
c.set_dash([])
# Kehlnähte
for sgn in (-1,1):
    x=cx+sgn*pw/2; c.move_to(x,base); c.line_to(x,base-60); c.line_to(x+sgn*60,base); c.close_path(); c.set_source_rgb(*GD); c.fill()
# Torsionspfeil (Ellipse oben)
c.save(); c.translate(cx,base-ph-60); c.scale(1,0.32); c.set_source_rgb(*WH); c.set_line_width(9/0.32*0.4)
c.arc(0,0,230,math.radians(200),math.radians(520)); c.stroke(); c.restore()
a=math.radians(520); ex,ey=cx+230*math.cos(a),base-ph-60+230*0.32*math.sin(a)
arrow(c,ex+40,ey+6,ex-6,ey,WH,lw=8,hs=34)
text(c,"T = 9 kNm",cx,base-ph-170,72,WH)
text(c,"Ø114,3 × 6",cx+pw/2+30,base-ph/2,54,WH,anchor="l")
text(c,"a = 4",cx-pw/2-80,base-80,54,GD,anchor="r")
text(c,"S235",cx,base+150,54,MU)
text(c,"σ_v = ?",W/2,1460,130,GD); text(c,"η = ?",W/2,1630,130,GD)
s.write_to_png("cards/cover.png")
end_card("cards/end.png","DT-ProfiSchweissnaht",["σ_v = 196,3 N/mm²","η = 0,545"])
t=json.load(open("cap/timeline.json"))
ok=t["ok"]; ok=[90,ok[1],520,ok[3]]
hl("cap/res.jpg","hl/res",[ok]+t["tiles"])
hl("cap/st_v.jpg","hl/st_v",[t["st_v"]]); hl("cap/st_eta.jpg","hl/st_eta",[t["st_eta"]])
seq=[("cards/cover.png",3.0,None)]
for sh in t["shots"]:
    f="cap/"+sh["f"]; n=sh["f"][:-4]
    if n=="res": seq+=[(f,0.6,"chime"),("hl/res.jpg",3.0,"pop")]
    elif n=="naht": seq.append((f,2.6,"whoosh"))
    elif n in("st_v","st_eta"): seq+=[(f,0.5,"whoosh"),(f"hl/{n}.jpg",3.2,"pop")]
    else: seq.append((f,sh["hold"],sh["ev"]))
seq.append(("cards/end.png",4.5,"chime"))
d=build(".",seq); print("Dauer",round(d,2))
contact(["cards/cover.png","hl/res.jpg","cap/naht.jpg","hl/st_v.jpg","hl/st_eta.jpg","cards/end.png"],"k.jpg",260)
