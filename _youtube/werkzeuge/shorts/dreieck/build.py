import json, cv2, numpy as np, cairocffi as cairo
GD=(0.949,0.722,0.290)
def hl(src,dst,rects,pad=14):
    im=cv2.imread(src); dim=(im*0.35).astype(np.uint8); out=dim.copy()
    for x,y,w,h in rects:
        x0,y0,x1,y1=[int(v) for v in (x-pad,y-pad,x+w+pad,y+h+pad)]
        out[y0:y1,x0:x1]=im[y0:y1,x0:x1]
    cv2.imwrite(dst+'.png',out)
    s=cairo.ImageSurface.create_from_png(dst+'.png'); c=cairo.Context(s)
    c.set_source_rgb(*GD); c.set_line_width(9)
    for x,y,w,h in rects:
        x0,y0,ww,hh=x-pad,y-pad,w+2*pad,h+2*pad; r=22
        c.new_sub_path(); c.arc(x0+ww-r,y0+r,r,-1.5708,0); c.arc(x0+ww-r,y0+hh-r,r,0,1.5708)
        c.arc(x0+r,y0+hh-r,r,1.5708,3.1416); c.arc(x0+r,y0+r,r,3.1416,4.7124); c.close_path(); c.stroke()
    s.write_to_png(dst+'.png')
    cv2.imwrite(dst+'.jpg',cv2.imread(dst+'.png'),[cv2.IMWRITE_JPEG_QUALITY,92])
t=json.load(open('cap/timeline.json'))
T=lambda k:[v*2.5 for v in t['tiles'][k][:4]]
hl('cap/res.jpg','hl/res',[T('Seite c'),T('Fläche')])
hl('cap/st1.jpg','hl/st1',[(40,165,1000,390)])
hl('cap/st7.jpg','hl/st7',[(40,165,1000,345)])
# Bildfolge
seq=[('cards/cover.png',3.0,None)]
for s in t['shots']:
    if s['f']=='res.jpg': seq+= [('cap/res.jpg',0.7,'chime'),('hl/res.jpg',2.8,'pop')]
    else: seq.append(('cap/'+s['f'],s['hold'],s['ev']))
seq+=[('cap/st1.jpg',0.6,'whoosh'),('hl/st1.jpg',3.4,'pop'),('cap/st7.jpg',0.6,'whoosh'),('hl/st7.jpg',3.4,'pop'),
      ('cap/zeich.jpg',3.0,'whoosh'),('cards/end.png',4.5,'chime')]
# Bilder einheitlich als JPEG 1080x1920
lines=[];ev=[];tt=0
for i,(f,d,e) in enumerate(seq):
    im=cv2.imread(f); assert im.shape[:2]==(1920,1080),(f,im.shape)
    p=f'out/f{i:03d}.jpg'; cv2.imwrite(p,im,[cv2.IMWRITE_JPEG_QUALITY,92])
    lines.append(f"file '{p.split('/')[1]}'\nduration {d}")
    if e: ev.append([e,round(tt,3)])
    tt+=d
lines.append(f"file 'f{len(seq)-1:03d}.jpg'")
open('out/list.txt','w').write('\n'.join(lines)+'\n')
json.dump({'dur':round(tt,3),'events':ev},open('out/events.json','w'))
print('Dauer',round(tt,2),'s, Bilder',len(seq))
