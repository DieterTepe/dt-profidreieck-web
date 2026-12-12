import math, cairocffi as cairo
W,H=1080,1920
BG=(0.067,0.102,0.141); CY=(0.204,0.765,0.831); GD=(0.949,0.722,0.290); WH=(0.906,0.933,0.957); MU=(0.55,0.62,0.70)
def ctx():
    s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H); c=cairo.Context(s)
    g=cairo.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,0.09,0.14,0.19); g.add_color_stop_rgb(1,0.04,0.06,0.09)
    c.set_source(g); c.paint(); return s,c
def text(c,t,x,y,size,col,weight=cairo.FONT_WEIGHT_BOLD,anchor="c",fam="Roboto"):
    c.select_font_face(fam,cairo.FONT_SLANT_NORMAL,weight); c.set_font_size(size)
    adv=c.text_extents(t)[4]; xx=x-adv/2 if anchor=="c" else (x if anchor=="l" else x-adv)
    c.move_to(xx,y); c.set_source_rgb(*col); c.show_text(t)
def logo(c,y,size=150):
    im=cairo.ImageSurface.create_from_png("logo.png"); sc=size/im.get_width()
    c.save(); c.translate(W/2-size/2,y); c.scale(sc,sc); c.set_source_surface(im,0,0); c.paint(); c.restore()
def head(c):
    logo(c,90,130); text(c,"DT-ProfiDreieck",W/2,300,58,WH)
def tri(c):
    # C oben links, CB und CA mit 70° dazwischen; a=CB=400, b=CA=250
    a,b,g=400,250,math.radians(70)
    C=(0,0); B=(a,0); A=(b*math.cos(g),b*math.sin(g))
    xs=[C[0],B[0],A[0]]; ys=[C[1],B[1],A[1]]
    sc=620/(max(xs)-min(xs)); ox=W/2+40-(max(xs)+min(xs))/2*sc; oy=640
    P=lambda p:(ox+p[0]*sc,oy+p[1]*sc)
    pC,pB,pA=P(C),P(B),P(A)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*pC); c.line_to(*pB); c.line_to(*pA); c.close_path()
    c.set_source_rgba(*CY,0.10); c.fill_preserve(); c.set_source_rgb(*CY); c.set_line_width(9); c.stroke()
    # unbekannte Seite c gestrichelt gold
    c.set_dash([26,18]); c.set_source_rgb(*GD); c.set_line_width(10); c.move_to(*pA); c.line_to(*pB); c.stroke(); c.set_dash([])
    # Winkelbogen bei C
    c.set_source_rgb(*WH); c.set_line_width(5); c.arc(pC[0],pC[1],95,0,g); c.stroke()
    for p in (pA,pB,pC):
        c.arc(p[0],p[1],12,0,2*math.pi); c.set_source_rgb(*WH); c.fill()
    text(c,"a = 400",(pC[0]+pB[0])/2,pC[1]-40,72,WH)
    mx,my=(pC[0]+pA[0])/2,(pC[1]+pA[1])/2; text(c,"b = 250",mx-30,my+25,72,WH,anchor="r")
    text(c,"γ = 70°",pC[0]+105,pC[1]+95,56,WH,anchor="l")
    mx,my=(pA[0]+pB[0])/2,(pA[1]+pB[1])/2; text(c,"c",mx+55,my+55,80,GD,anchor="l")
    cx,cy=(pA[0]+pB[0]+pC[0])/3,(pA[1]+pB[1]+pC[1])/3; text(c,"A",cx+30,cy+60,80,GD)
    return max(pA[1],pB[1])
def cover():
    s,c=ctx(); head(c); y=tri(c); text(c,"Maße in mm",W/2,y+110,44,MU,cairo.FONT_WEIGHT_NORMAL)
    text(c,"c = ?",W/2,y+330,130,GD); text(c,"A = ?",W/2,y+500,130,GD)
    s.write_to_png("cards/cover.png")
def end():
    s,c=ctx(); logo(c,420,220); text(c,"DT-ProfiDreieck",W/2,760,78,WH)
    text(c,"c = 392,55 mm",W/2,930,70,GD); text(c,"A = 46.984,63 mm²",W/2,1020,70,GD)
    c.move_to(118,1218); c.line_to(118,1262); c.line_to(156,1240); c.close_path(); c.set_source_rgb(*CY); c.fill()
    text(c,"Rechenweg im ganzen Video",W/2+30,1262,62,WH)
    text(c,"dt-profidreieck.de",W/2,1370,76,CY)
    s.write_to_png("cards/end.png")
import os; os.makedirs("cards",exist_ok=True); cover(); end()
