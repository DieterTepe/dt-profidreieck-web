import sys, json; sys.path.insert(0,'/home/claude/sh/lib')
from shortlib import *
os.makedirs("cards",exist_ok=True); os.makedirs("hl",exist_ok=True)
# Titelbild: Schraube durch zwei Platten (Schnitt)
s,c=ctx(); head(c,"DT-ProfiSchraube")
cx=W/2; top=700; pl=150   # Plattendicke
pw=500
for i,yy in enumerate([top,top+pl]):
    c.rectangle(cx-pw/2,yy,pw,pl); c.set_source_rgba(*MU,0.18); c.fill_preserve(); c.set_source_rgb(*MU); c.set_line_width(4); c.stroke()
# Schraube
bw=90
c.rectangle(cx-bw/2,top-40,bw,2*pl+110); c.set_source_rgba(*CY,0.25); c.fill_preserve(); c.set_source_rgb(*CY); c.set_line_width(6); c.stroke()
c.rectangle(cx-95,top-110,190,70); c.set_source_rgba(*CY,0.25); c.fill_preserve(); c.set_source_rgb(*CY); c.stroke()   # Kopf
c.rectangle(cx-95,top+2*pl,190,60); c.set_source_rgba(*CY,0.25); c.fill_preserve(); c.set_source_rgb(*CY); c.stroke()  # Mutter
text(c,"M16 · 10.9",cx,top-300,72,WH)
# F_A axial
arrow(c,cx,top+2*pl+70,cx,top+2*pl+230,WH); arrow(c,cx,top-115,cx,top-240,WH)
text(c,"F_A = 12 kN",cx+40,top+2*pl+200,60,WH,anchor="l")
# F_Q quer
arrow(c,cx+pw/2+20,top+pl/2,cx+pw/2-140,top+pl/2,WH); arrow(c,cx-pw/2-20,top+1.5*pl,cx-pw/2+140,top+1.5*pl,WH)
text(c,"F_Q = 4 kN",150,top+2*pl+95,52,WH,anchor="l")
# l_K Maß
x=cx-pw/2-60; c.set_source_rgb(*MU); c.set_line_width(4); c.move_to(x,top); c.line_to(x,top+2*pl); c.stroke()
for yy in (top,top+2*pl): c.move_to(x-20,yy); c.line_to(x+20,yy); c.stroke()
text(c,"l_K = 40",x+10,top-36,52,WH)
text(c,"M_A = ?",W/2,1450,130,GD); text(c,"S_F = ?",W/2,1620,130,GD)
s.write_to_png("cards/cover.png")
end_card("cards/end.png","DT-ProfiSchraube",["M_A = 274,0 N·m","S_F = 1,25"])
t=json.load(open("cap/timeline.json"))
hl("cap/res.jpg","hl/res",t["tiles"])
hl("cap/ma.jpg","hl/ma",[t["ma"]])
hl("cap/st_ma.jpg","hl/st_ma",[t["st_ma"]])
hl("cap/st_sf.jpg","hl/st_sf",[t["st_sf"]])
seq=[("cards/cover.png",3.0,None)]
for sh in t["shots"]:
    f="cap/"+sh["f"]; n=sh["f"][:-4]
    if n=="res": seq+=[(f,0.6,"chime"),("hl/res.jpg",2.8,"pop")]
    elif n=="ma": seq+=[(f,0.5,"whoosh"),("hl/ma.jpg",2.4,"pop")]
    elif n in("st_ma","st_sf"): seq+=[(f,0.5,"whoosh"),(f"hl/{n}.jpg",3.2,"pop")]
    elif n=="viz": seq.append(("cap/viz2.jpg",3.0,"whoosh"))
    else: seq.append((f,sh["hold"],sh["ev"]))
seq.append(("cards/end.png",4.5,"chime"))
d=build(".",seq); print("Dauer",round(d,2))
contact(["cards/cover.png","hl/res.jpg","hl/ma.jpg","hl/st_ma.jpg","hl/st_sf.jpg","cards/end.png"],"k.jpg",260)
