import sys, json; sys.path.insert(0,'/home/claude/sh/lib')
from shortlib import *
os.makedirs("cards",exist_ok=True); os.makedirs("hl",exist_ok=True)
s,c=ctx(); head(c,"DT-ProfiDreieck")
k=0.48; C=(170,1230); A=(170+1600*k,1230); B=(170,1230-900*k)
# Pfosten (a) und Riegel (b) als Profile
c.set_source_rgba(*MU,0.25); c.rectangle(C[0]-34,B[1]-30,34,C[1]-B[1]+64); c.fill()
c.rectangle(C[0]-34,C[1],A[0]-C[0]+64,34); c.fill()
c.move_to(*C); c.line_to(*A); c.line_to(*B); c.close_path()
c.set_source_rgba(*CY,0.10); c.fill_preserve(); c.set_source_rgb(*CY); c.set_line_width(9); c.stroke()
# Strebe c
c.set_dash([26,18]); c.set_source_rgb(*WH); c.set_line_width(12); c.move_to(*A); c.line_to(*B); c.stroke(); c.set_dash([])
for p in (A,B,C): c.arc(p[0],p[1],12,0,2*math.pi); c.set_source_rgb(*WH); c.fill()
# rechter Winkel bei C
c.set_source_rgb(*WH); c.set_line_width(5); c.rectangle(C[0],C[1]-60,60,60); c.stroke()
# Winkelbogen bei A (Sägewinkel)
ang=math.atan2(B[1]-A[1],B[0]-A[0])
c.set_source_rgb(*GD); c.set_line_width(8); c.arc_negative(A[0],A[1],170,ang,-math.pi); c.stroke()
text(c,"a = 900",C[0]+40,(B[1]+C[1])/2+20,62,WH,anchor="l")
text(c,"b = 1600",(C[0]+A[0])/2+60,C[1]+110,66,WH)
text(c,"γ = 90°",C[0]+80,C[1]-80,50,MU,anchor="l")
text(c,"c = ?",(A[0]+B[0])/2+40,(A[1]+B[1])/2-70,78,GD,anchor="l")
text(c,"α = ?",A[0]-200,A[1]-40,64,GD,anchor="r")
text(c,"Strebe",W/2,560,90,MU)
text(c,"Länge + Winkel?",W/2,1580,100,GD)
s.write_to_png("cards/cover.png")
end_card("cards/end.png","DT-ProfiDreieck",["c = 1835,76 mm","α = 29,36° · β = 60,64°"])
t=json.load(open("cap/timeline.json"))
T=lambda k:[v*SC for v in t["tiles"][k][:4]]
hl("cap/res.jpg","hl/res",[T("Seite c"),T("Winkel α"),T("Winkel β")])
hl("cap/st1.jpg","hl/st1",[(40,165,1000,470)])
hl("cap/st2.jpg","hl/st2",[(40,165,1000,812)])
seq=[("cards/cover.png",3.0,None)]
for sh in t["shots"]:
    f="cap/"+sh["f"]
    if sh["f"]=="res.jpg": seq+=[(f,0.7,"chime"),("hl/res.jpg",3.2,"pop")]
    else: seq.append((f,sh["hold"],sh["ev"]))
seq+=[("cap/st1.jpg",0.6,"whoosh"),("hl/st1.jpg",3.2,"pop"),("cap/st2.jpg",0.6,"whoosh"),("hl/st2.jpg",3.4,"pop"),
      ("cap/zeich.jpg",3.0,"whoosh"),("cards/end.png",4.5,"chime")]
d=build(".",seq); print("Dauer",round(d,2))
json.dump({"dur":d},open("dur.json","w"))
contact(["cards/cover.png","hl/res.jpg","hl/st1.jpg","hl/st2.jpg","cap/zeich.jpg","cards/end.png"],"k.jpg",250)
