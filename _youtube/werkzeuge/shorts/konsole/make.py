import sys, json; sys.path.insert(0,'/home/claude/sh/lib')
from shortlib import *
os.makedirs("cards",exist_ok=True); os.makedirs("hl",exist_ok=True)
s,c=ctx(); head(c,"DT-ProfiSchweissnaht")
# Wandplatte links
px=230; c.rectangle(px-60,600,60,760); c.set_source_rgba(*MU,0.25); c.fill_preserve(); c.set_source_rgb(*MU); c.set_line_width(5); c.stroke()
for y in range(620,1360,60):
    c.move_to(px-60,y+30); c.line_to(px-90,y); c.stroke()
L=620; top=900; hh=220; tf=24
c.set_source_rgba(*CY,0.18); c.rectangle(px,top,L,hh); c.fill()
c.set_source_rgb(*CY); c.set_line_width(6); c.rectangle(px,top,L,hh); c.stroke()
c.set_line_width(4); c.move_to(px,top+tf); c.line_to(px+L,top+tf); c.move_to(px,top+hh-tf); c.line_to(px+L,top+hh-tf); c.stroke()
for y,sg in ((top,-1),(top+hh,1)):
    c.move_to(px,y); c.line_to(px,y+sg*46); c.line_to(px+46,y); c.close_path(); c.set_source_rgb(*GD); c.fill()
ex=px+L-50; arrow(c,ex,top-210,ex,top-12,WH,lw=9,hs=34)
text(c,"Q = 40 kN",ex-20,top-240,60,WH)
mx,my,r=px+130,top+hh+150,58
c.new_path(); c.set_source_rgb(*WH); c.set_line_width(8); c.arc(mx,my,r,math.radians(-200),math.radians(60)); c.stroke()
a2=math.radians(60); x1,y1=mx+r*math.cos(a2),my+r*math.sin(a2)
arrow(c,x1+26,y1-22,x1-6,y1+6,WH,lw=8,hs=28)
text(c,"M = 35 kNm",mx+100,my+22,60,WH,anchor="l")
text(c,"I 100 × 200",px+L/2,top+hh/2+20,56,WH)
text(c,"S355",px+L/2,top+hh+300,50,MU)
text(c,"Konsole",W/2,540,90,MU)
text(c,"a = ?",W/2,1680,150,GD)
s.write_to_png("cards/cover.png")
end_card("cards/end.png","DT-ProfiSchweissnaht",["a = 3 mm (erf. 2,5 mm)","η = 0,842"])
t=json.load(open("cap/timeline.json"))
ok=t["ok"]; ok=[90,ok[1],520,ok[3]]
hl("cap/res.jpg","hl/res",[ok]+t["tiles"])
hl("cap/o_acc_naht.jpg","hl/naht_a",[[80,1270,640,230]])
hl("cap/st_erf.jpg","hl/st_erf",[[137.5,176,805,1222]])
skip={"st_gew","st_eta"}
seq=[("cards/cover.png",3.0,None)]
for sh in t["shots"]:
    f="cap/"+sh["f"]; n=sh["f"][:-4]
    if n in skip: continue
    if n=="res": seq+=[(f,0.6,"chime"),("hl/res.jpg",3.2,"pop")]
    elif n=="naht": seq.append((f,2.4,"whoosh"))
    elif n=="o_acc_naht": seq+=[(f,0.9,None),("hl/naht_a.jpg",2.0,"pop")]
    elif n=="st_erf": seq+=[(f,0.5,"whoosh"),("hl/st_erf.jpg",4.2,"pop")]
    else: seq.append((f,sh["hold"],sh["ev"]))
seq.append(("cards/end.png",4.5,"chime"))
d=build(".",seq); print("Dauer",round(d,2)); json.dump({"dur":d},open("dur.json","w"))
contact(["cards/cover.png","hl/naht_a.jpg","hl/res.jpg","cap/naht.jpg","hl/st_erf.jpg","cards/end.png"],"k.jpg",250)
