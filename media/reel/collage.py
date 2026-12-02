from common import *
from scenes import BG
P4=[('media.jpg','Media literacy',0.5,0.45),('emplesia-cleanup-2025.webp','Clean-ups',0.35,0.35),('emplesia-radio-maria.webp','On air',0.3,0.4),('field-sinub.jpg','Climate stories',0.5,0.5)]
P6=P4[:2]+[('youth.jpg','Mentoring',0.5,0.45)]+P4[2:]+[('emplesia-morata-youth.webp','Community groups',0.5,0.4)]
def tag(img,x,y,s,size=36):
    d=ImageDraw.Draw(img); f=font(size,800); bb=d.textbbox((0,0),s,font=f); tw=bb[2]-bb[0]
    d.rounded_rectangle([x,y,x+tw+36,y+size+30],12,fill=PURPLE+(255,)); d.text((x+18,y+10),s,font=f,fill=WHITE)
def heading(img,h,y0=0):
    d=ImageDraw.Draw(img); d.rectangle([0,y0,W,y0+h],fill=DEEP+(255,))
    text_c(d,y0+h//2-70,'WHAT WE DO',40,800,GOLD); text_c(d,y0+h//2-15,'Young people caring for home',52,800,WHITE)
def opt1():
    img=Image.new('RGBA',(W,H),WHITE+(255,)); g=6; tw,th=(W-g)//2,(H-g)//2
    for i,(p,l,fx,fy) in enumerate(P4):
        x=(i%2)*(tw+g); y=(i//2)*(th+g); img.paste(cover(Image.open(p).convert('RGB'),tw,th,1,fx,fy),(x,y)); tag(img,x+24,y+th-90,l,32)
    d=ImageDraw.Draw(img); bh=230; d.rectangle([0,H//2-bh//2,W,H//2+bh//2],fill=DEEP); text_c(d,H//2-70,'WHAT WE DO',40,800,GOLD); text_c(d,H//2-15,'Young people caring for home',52,800,WHITE)
    return img
def opt2():
    img=Image.new('RGBA',(W,H),WHITE+(255,)); hh=320; heading(img,hh); g=6; sh=(H-hh-g*4)//4
    for i,(p,l,fx,fy) in enumerate(P4):
        y=hh+g+i*(sh+g); img.paste(cover(Image.open(p).convert('RGB'),W,sh,1,fx,fy),(0,y)); tag(img,28,y+sh-88,l,36)
    return img
def opt3():
    img=Image.new('RGBA',(W,H),WHITE+(255,)); hh=320; heading(img,hh); g=6; tw=(W-g)//2; th=(H-hh-g*3)//3
    for i,(p,l,fx,fy) in enumerate(P6):
        x=(i%2)*(tw+g); y=hh+g+(i//2)*(th+g); img.paste(cover(Image.open(p).convert('RGB'),tw,th,1,fx,fy),(x,y)); tag(img,x+20,y+th-80,l,30)
    return img
ims=[opt1(),opt2(),opt3()]; labs=['1  Four tall tiles (2×2)','2  Four wide strips (recommended)','3  Six square tiles (3×2)']
sw,sh_=540,960; sheet=Image.new('RGB',(sw*3+80,sh_+110),'white'); d=ImageDraw.Draw(sheet)
for i,(im,l) in enumerate(zip(ims,labs)):
    x=20+i*(sw+20); d.text((x,20),l,font=font(30,700),fill=(30,30,30)); sheet.paste(im.convert('RGB').resize((sw,sh_)),(x,80))
sheet.save('/mnt/user-data/outputs/emplesia-reel-collage-options.jpg',quality=88); print(sheet.size)
