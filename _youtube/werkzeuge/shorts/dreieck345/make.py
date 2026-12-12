import sys, json; sys.path.insert(0,'/home/claude/sh/lib')
from shortlib import *
os.makedirs("cards",exist_ok=True); os.makedirs("hl",exist_ok=True)
s,c=ctx(); head(c,"DT-ProfiDreieck")
# rechtwinkliges Dreieck: a = 60 waagerecht? Rechter Winkel gamma zwischen a und b
k=6.2; C=(250,1150); B=(250+80*k,1150); A=(250,1150-60*k)   # b=80 waagerecht (C-A? ) -> wir beschriften frei
c.move_to(*C); c.line_to(*B); c.line_to(*A); c.close_path()
c.set_source_rgba(*CY,0.10); c.fill_preserve(); c.set_source_rgb(*CY); c.set_line_width(9); c.stroke()
c.set_dash([26,18]); c.set_source_rgb(*WH); c.set_line_width(10); c.move_to(*A); c.line_to(*B); c.stroke(); c.set_dash([])
for p in (A,B,C): c.arc(p[0],p[1],12,0,2*math.pi); c.set_source_rgb(*WH); c.fill()
# Winkelbogen bei C (ohne Quadrat – der rechte Winkel ist die Frage)
c.set_source_rgb(*GD); c.set_line_width(7); c.arc(C[0],C[1],90,-math.pi/2,0); c.stroke()
text(c,"a = 60",C[0]-30,(A[1]+C[1])/2+20,70,WH,anchor="r")
text(c,"b = 80",(C[0]+B[0])/2,C[1]+95,70,WH)
text(c,"c = 100",(A[0]+B[0])/2+60,(A[1]+B[1])/2-60,70,WH,anchor="l")
text(c,"γ = ?",C[0]+110,C[1]-110,70,GD,anchor="l")
text(c,"3 : 4 : 5",W/2,560,90,MU)
text(c,"rechter Winkel?",W/2,1560,110,GD)
s.write_to_png("cards/cover.png")
end_card("cards/end.png","DT-ProfiDreieck",["γ = 90,00°","3 : 4 : 5 = rechter Winkel"])
t=json.load(open("cap/timeline.json"))
T=lambda k:[v*SC for v in t["tiles"][k][:4]]
hl("cap/res.jpg","hl/res",[T("Winkel γ"),(293,215,246,62)])
hl("cap/st3.jpg","hl/st3",[(40,165,1000,390)])
hl("cap/st4.jpg","hl/st4",[(40,165,1000,300)])
seq=[("cards/cover.png",3.0,None)]
for sh in t["shots"]:
    f="cap/"+sh["f"]
    if sh["f"]=="res.jpg": seq+=[(f,0.7,"chime"),("hl/res.jpg",3.0,"pop")]
    else: seq.append((f,sh["hold"],sh["ev"]))
seq+=[("cap/st3.jpg",0.6,"whoosh"),("hl/st3.jpg",3.4,"pop"),("cap/st4.jpg",0.6,"whoosh"),("hl/st4.jpg",3.0,"pop"),
      ("cap/zeich.jpg",3.0,"whoosh"),("cards/end.png",4.5,"chime")]
d=build(".",seq); print("Dauer",round(d,2))
contact(["cards/cover.png","hl/res.jpg","hl/st3.jpg","hl/st4.jpg","cap/zeich.jpg","cards/end.png"],"k.jpg",250)
