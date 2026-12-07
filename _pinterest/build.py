from PIL import Image, ImageDraw, ImageFont, ImageFilter
C="/home/claude/pins/cap/"; R="/home/claude/dt-profidreieck-web/"
F="/usr/share/fonts/opentype/inter/"
def f(n,s): return ImageFont.truetype(F+n,s)
W,H=1000,1500
BG1=(10,18,32); BG2=(19,32,43); TU=(52,195,212); GO=(226,182,90); WH=(240,245,248); GR=(148,164,178)
def logo(sz):
    S=sz*4; im=Image.new("RGBA",(S,S),(0,0,0,0)); d=ImageDraw.Draw(im); k=S/512
    d.rounded_rectangle([0,0,S-1,S-1],radius=int(104*k),fill=(10,18,32,255),outline=(40,60,75,255),width=int(6*k))
    d.line([(256*k,92*k),(438*k,420*k),(74*k,420*k),(256*k,92*k)],fill=TU,width=int(34*k),joint="curve")
    for x,y in [(256,92),(438,420),(74,420)]: d.ellipse([(x-17)*k,(y-17)*k,(x+17)*k,(y+17)*k],fill=TU)
    d.ellipse([(256-96)*k,(330-96)*k,(256+96)*k,(330+96)*k],outline=(202,160,74),width=int(22*k))
    return im.resize((sz,sz),Image.LANCZOS)
def bg():
    im=Image.new("RGB",(W,H),BG1); px=im.load()
    top=Image.linear_gradient("L").resize((W,H))
    im=Image.composite(Image.new("RGB",(W,H),BG2),im,top)
    d=ImageDraw.Draw(im)
    for x in range(0,W,50): d.line([(x,0),(x,H)],fill=(24,38,50))
    for y in range(0,H,50): d.line([(0,y),(W,y)],fill=(24,38,50))
    return im
def fit(d,txt,font,size,maxw):
    while size>20:
        ft=f(font,size)
        if d.textlength(txt,font=ft)<=maxw: return ft
        size-=2
    return f(font,size)
def pin(name,head,sub,img,crop,gold,cta,prog):
    im=bg(); d=ImageDraw.Draw(im)
    im.paste(lg:=logo(84),(52,46),lg)
    d.text((152,56),"DT-Profi",font=f("InterDisplay-ExtraBold.otf",40),fill=WH)
    x=152+d.textlength("DT-Profi",font=f("InterDisplay-ExtraBold.otf",40))
    d.text((x,56),"Tools",font=f("InterDisplay-ExtraBold.otf",40),fill=TU)
    d.text((153,104),prog,font=f("Inter-SemiBold.otf",22),fill=GR)
    y=172
    for line in head:
        ft=fit(d,line,"InterDisplay-Black.otf",92,W-104)
        d.text((52,y),line,font=ft,fill=WH); y+=ft.size+8
    y+=6
    for line in sub:
        ft=fit(d,line,"InterDisplay-Bold.otf",44,W-104)
        d.text((52,y),line,font=ft,fill=TU); y+=ft.size+10
    y+=22
    # screenshot
    s=Image.open(img).convert("RGB")
    if crop: s=s.crop(crop)
    bottom_reserved=215+len(gold)*76+34
    maxw,maxh=W-80,H-y-bottom_reserved
    sc=min(maxw/s.width,maxh/s.height); s=s.resize((int(s.width*sc),int(s.height*sc)),Image.LANCZOS)
    goldh=len(gold)*76
    avail=(H-215)-y; block=s.height+34+goldh
    y=y+max(0,(avail-block)//2)
    sx=(W-s.width)//2
    sh=Image.new("RGBA",(s.width+60,s.height+60),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([30,30,s.width+30,s.height+30],24,fill=(0,0,0,170))
    sh=sh.filter(ImageFilter.GaussianBlur(14)); im.paste(sh,(sx-30,y-18),sh)
    m=Image.new("L",s.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,s.width-1,s.height-1],20,fill=255)
    im.paste(s,(sx,y),m); d=ImageDraw.Draw(im)
    d.rounded_rectangle([sx-3,y-3,sx+s.width+2,y+s.height+2],22,outline=TU,width=4)
    y2=y+s.height+34
    # gold result
    for line in gold:
        ft=fit(d,line,"InterDisplay-ExtraBold.otf",60,W-104)
        tw=d.textlength(line,font=ft); d.text(((W-tw)/2,y2),line,font=ft,fill=GO); y2+=ft.size+12
    # footer
    fy=H-158
    d.rounded_rectangle([52,fy,W-52,fy+84],42,fill=TU)
    ft=fit(d,cta,"InterDisplay-ExtraBold.otf",38,W-170)
    tw=d.textlength(cta,font=ft); d.text(((W-tw)/2,fy+42),cta,font=ft,fill=BG1,anchor="lm")
    ft=f("Inter-SemiBold.otf",26); t="dt-profidreieck.de"
    d.text(((W-d.textlength(t,font=ft))/2,H-42),t,font=ft,fill=GR,anchor="lm")
    q=88
    while True:
        im.save(f"out/{name}.jpg",quality=q,optimize=True,progressive=True)
        import os
        if os.path.getsize(f"out/{name}.jpg")<290_000 or q<60: break
        q-=4
    print(name,q,os.path.getsize(f"out/{name}.jpg")//1024,"KB")
P=R
PD="/home/claude/pins/cap/"
DE_CTA="Kostenlos testen – ohne Anmeldung"; EN_CTA="Free trial – no sign-up"; VID="▶ Video mit Rechenweg ansehen"
pins=[
("pin-dreieck-de",["DREIECK","BERECHNEN"],["aus 3 Seiten – Winkel, Fläche & Höhe"],C+"dreieck_de_erg.png",(0,0,1356,1080),["A = 14,70 mm²  ·  α = 78,46°"],DE_CTA,"DT-ProfiDreieck · mit Rechenweg"),
("pin-dreieck-en",["TRIANGLE","CALCULATOR"],["3 sides → angles, area & height"],C+"dreieck_en_graph.png",(0,90,1356,1230),["Area 14.70 mm²  ·  α = 78.46°"],EN_CTA,"DT-ProfiDreieck · step by step"),
("pin-dreieck-video",["KNOTENBLECH","→ DXF"],["für Laser, Plasma & CNC"],R+"Dreieck_Daten/bilder/poster-knotenblech-dxf.jpg",(300,20,1200,580),["c = 392,55 mm","A = 46.984,63 mm²"],VID,"DT-ProfiDreieck · Video"),
("pin-schraube-de",["SCHRAUBEN-","BERECHNUNG"],["nach VDI 2230 – Beispiel M12 10.9"],C+"schraube_de_res.png",(0,0,1320,860),["M_A = 103,4 N·m  ·  S_F = 1,23"],DE_CTA,"DT-ProfiSchraube · mit Rechenweg"),
("pin-schraube-en",["BOLT","CALCULATOR"],["VDI 2230 – M16 10.9 example"],C+"schraube_en_dia.png",None,["Tightening torque 274 N·m"],EN_CTA,"DT-ProfiSchraube · step by step"),
("pin-schraube-video",["SCHRAUBE","M16 10.9"],["Video: VDI 2230 Schritt für Schritt"],C+"schraube_m16_res.png",(0,0,1320,878),["S_F 1,25 · S_P 1,38 · S_G 1,30"],VID,"DT-ProfiSchraube · Video"),
("pin-passung-de",["PASSUNGS-","RECHNER"],["ISO 286 – Passung H7/g6"],C+"passung_de_erg.png",(0,0,1290,1080),["25 H7/g6: Spiel 7 … 41 µm"],DE_CTA,"DT-ProfiPassung · mit Rechenweg"),
("pin-passung-en",["ISO 286 FIT","CALCULATOR"],["H7/g6 clearance & press fits"],C+"passung_en_viz.png",None,["25 H7/g6: clearance 7 … 41 µm"],EN_CTA,"DT-ProfiPassung · step by step"),
("pin-passung-video",["PRESSVERBAND","H7/s6"],["Video: ISO 286 & DIN 7190"],C+"passung_pv_box.png",None,["Fugendruck 24,3 … 88,6 N/mm²"],VID,"DT-ProfiPassung · Video"),
("pin-schweissnaht-de",["SCHWEISSNAHT","BERECHNEN"],["Kehlnaht nach EN 1993-1-8"],C+"schweiss_de_erg.png",(0,0,1358,700),["σ_v = 196,3 ≤ 360 N/mm²"],DE_CTA,"DT-ProfiSchweißnaht · mit Rechenweg"),
("pin-schweissnaht-en",["WELD STRESS","CALCULATOR"],["Fillet welds to EN 1993-1-8"],C+"schweiss_en_formel.png",(0,552,726,1044),["τ‖ = 125 N/mm²  ·  η = 0.60"],EN_CTA,"DT-ProfiSchweissnaht · step by step"),
("pin-schweissnaht-video",["ROHR UNTER","TORSION"],["Video: Kehlnaht nach EN 1993-1-8"],C+"schweiss_weg.png",(0,7540,1358,8570),["τ‖ = 113,3 N/mm²  ·  η = 0,55"],VID,"DT-ProfiSchweißnaht · Video"),
]
import sys
only=sys.argv[1:]
# Schraube crops: result panel
k=2800/876/1.03*1.03  # approx
CROPS={"pin-schraube-de":None,"pin-schraube-en":None}
for p in pins:
    if only and p[0] not in only: continue
    pin(*p)
