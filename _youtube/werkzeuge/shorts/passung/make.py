import sys, json; sys.path.insert(0,'/home/claude/sh/lib')
from shortlib import *
import cv2
os.makedirs("cards",exist_ok=True); os.makedirs("hl",exist_ok=True)
GR=(0.30,0.75,0.40); BL=(0.30,0.60,0.90)
m=cv2.imread('cap/viz.jpg'); s=cv2.imread('cap/viz_desk.png')
out=np.zeros_like(m); out[:]=m[1800,500]; out[:180]=m[:180]
w=1040; h=round(s.shape[0]*w/s.shape[1]); out[380:380+h,20:20+w]=cv2.resize(s,(w,h),interpolation=cv2.INTER_AREA)
cv2.imwrite('cap/viz2.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,92])
# Titelbild: Nabe (Bohrung H7) mit Welle (g6), Längsschnitt
s,c=ctx(); head(c,"DT-ProfiPassung")
cx=W/2; cy=820; hw=300; hh=330; sr=105; gap=16
for sgn in (-1,1):   # Nabe oben/unten
    y0=cy+sgn*(sr+gap); y1=cy+sgn*hh
    c.rectangle(cx-hw/2,min(y0,y1),hw,abs(y1-y0)); c.set_source_rgba(*GR,0.22); c.fill_preserve(); c.set_source_rgb(*GR); c.set_line_width(6); c.stroke()
c.rectangle(cx-380,cy-sr,760,2*sr); c.set_source_rgba(*BL,0.25); c.fill_preserve(); c.set_source_rgb(*BL); c.set_line_width(6); c.stroke()
c.set_source_rgb(*MU); c.set_line_width(3); c.set_dash([30,12,6,12]); c.move_to(cx-430,cy); c.line_to(cx+430,cy); c.stroke(); c.set_dash([])
text(c,"Ø25",cx,cy+22,76,WH)
text(c,"H7",cx,cy-hh-30,80,GR); text(c,"g6",cx+300,cy-sr-30,80,BL)
text(c,"Spiel = ?",W/2,1450,130,GD)
s.write_to_png("cards/cover.png")
end_card("cards/end.png","DT-ProfiPassung",["Ø25 H7/g6","Spiel = 7 … 41 µm"])
t=json.load(open("cap/timeline.json"))
hl("cap/res.jpg","hl/res",t["tiles"]+[t["art"]])
hl("cap/steps.jpg","hl/steps",[t["steps"]])
seq=[("cards/cover.png",3.5,None)]
for sh in t["shots"]:
    f="cap/"+sh["f"]; n=sh["f"][:-4]
    if n=="res": seq+=[(f,0.6,"whoosh"),("hl/res.jpg",3.8,"pop")]
    elif n=="steps": seq+=[(f,0.5,"whoosh"),("hl/steps.jpg",4.0,"pop")]
    elif n=="viz": seq.append(("cap/viz2.jpg",3.6,"whoosh"))
    elif n=="typed": seq.append((f,1.2,"chime"))
    else: seq.append((f,sh["hold"],sh["ev"]))
seq.append(("cards/end.png",5.0,"chime"))
d=build(".",seq); print("Dauer",round(d,2))
contact(["cards/cover.png","cap/typed.jpg","hl/res.jpg","hl/steps.jpg","cap/viz2.jpg","cards/end.png"],"k.jpg",260)
