import sys
from common import *
def bggrad(c1=PURPLE,c2=DEEP):
    y=np.linspace(0,1,H)[:,None]; x=np.linspace(-1,1,W)[None,:]
    r=np.clip(np.sqrt(x**2*0.6+(y-0.42)**2*1.6),0,1)
    a=np.array(c1)[None,None,:]*(1-r[...,None])+np.array(c2)[None,None,:]*r[...,None]
    return Image.fromarray(a.astype('uint8')).convert('RGBA')
BG=bggrad()
LOGO=Image.open('logo-white.png').convert('RGBA')
def logo(w): return LOGO.resize((w,int(w*LOGO.size[1]/LOGO.size[0])),Image.LANCZOS)
def fade_from(img,t,dur=0.35,col=DEEP):
    a=clamp(1-t/dur)
    if a>0: img.alpha_composite(Image.new('RGBA',(W,H),col+(int(255*a),)))
def fade_to(img,t,T,dur=0.35,col=DEEP):
    a=clamp((t-(T-dur))/dur)
    if a>0: img.alpha_composite(Image.new('RGBA',(W,H),col+(int(255*a),)))
def rings(img,cx,cy,t,hits,r0=200):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay)
    for h in hits:
        u=(t-h)/1.1
        if 0<=u<=1:
            r=r0+u*380; a=int(200*(1-u)); d.ellipse([cx-r,cy-r,cx+r,cy+r],outline=GOLD+(a,),width=max(2,int(10*(1-u))))
    img.alpha_composite(lay)
# ---------------- S1 logo
def s1(t,T=3.0):
    img=BG.copy(); rings(img,W//2,860,t,[0.25,1.15,2.05])
    s=0.86+0.14*eout(t/0.9); a=clamp(t/0.6); L=logo(int(640*s)); 
    if a<1: L.putalpha(L.getchannel('A').point(lambda v:int(v*a)))
    img.alpha_composite(L,(W//2-L.size[0]//2,860-L.size[1]//2))
    text_c(ImageDraw.Draw(img),1290,'PAPUA NEW GUINEA',40,700,LIGHT,alpha=clamp((t-1.2)/0.5),img=img)
    fade_to(img,t,T,0.3); return img
# ---------------- photo card scenes
_cache={}
def _load(path):
    if path not in _cache:
        im=Image.open(path).convert('RGB'); b=cover(im,W,H).filter(ImageFilter.GaussianBlur(38)).convert('RGBA'); b.alpha_composite(Image.new('RGBA',(W,H),DEEP+(170,))); _cache[path]=(im,b)
    return _cache[path]
def card_scene(path,eyebrow,caption,sub,t,T,fx=0.5,fy=0.5,cardw=980,maxh=760,slide=True,cap_size=84):
    im,b0=_load(path); bg=b0.copy()
    ar=im.size[1]/im.size[0]; ch=min(int(cardw*ar),maxh); z=1.0+0.07*t/T
    card=rounded(cover(im,cardw,ch,z,fx,fy),28)
    u=eout(t/0.45) if slide else 1; x=int((W-cardw)/2+(1-u)*260); y=int(H*0.47-ch/2)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle([x+10,y+18,x+cardw+10,y+ch+18],30,fill=(0,0,0,110)); sh=sh.filter(ImageFilter.GaussianBlur(18))
    bg.alpha_composite(sh); 
    if u<1: card.putalpha(card.getchannel('A').point(lambda v:int(v*u)))
    bg.alpha_composite(card,(x,y))
    d=ImageDraw.Draw(bg)
    text_c(d,y-120,eyebrow,40,800,GOLD,alpha=clamp((t-0.15)/0.4),img=bg)
    # caption lines
    lines=caption.split('\n'); yy=y+ch+70
    for i,l in enumerate(lines):
        text_c(d,yy+i*int(cap_size*1.15),l,cap_size,800,WHITE,alpha=clamp((t-0.35-0.1*i)/0.45),img=bg)
    if sub: text_c(d,yy+len(lines)*int(cap_size*1.15)+30,sub,38,600,LIGHT,alpha=clamp((t-0.7)/0.45),img=bg)
    return bg
def s2(t,T=4.0):
    img=card_scene('hero-group.jpg','EM PLES YA','This is home.','Youth-led · Papua New Guinea',t,T,fy=0.45,slide=False,cap_size=110)
    fade_from(img,t,0.4); fade_to(img,t,T,0.3); return img
CUTS=[('media.jpg','MEDIA LITERACY','Reading the world\ncritically',0.5,0.45),
      ('emplesia-cleanup-2025.webp','ENVIRONMENT','Cleaning up\nour streets',0.4,0.4),
      ('emplesia-radio-maria.webp','ON AIR','Talking plastics on\nRadio Maria',0.25,0.4),
      ('field-sinub.jpg','CLIMATE CHANGE','Listening to\nthe islands',0.5,0.55)]
def s4(t,T=8.0):
    n=len(CUTS); seg=T/n; i=min(n-1,int(t/seg)); tt=t-i*seg
    p,e,c,fx,fy=CUTS[i]; img=card_scene(p,e,c,None,tt,seg,fx,fy,cap_size=78)
    if i==0: fade_from(img,tt,0.3)
    if i==n-1: fade_to(img,t,T,0.3)
    return img
# ---------------- S3 map
PNG_MAIN=[(141.0,-2.6),(141.3,-2.68),(142.35,-3.14),(143.0,-3.4),(143.63,-3.55),(144.55,-3.85),(145.0,-4.3),(145.8,-5.22),(146.47,-5.62),(147.1,-5.95),(147.6,-6.1),(147.85,-6.6),(147.4,-6.75),(147.0,-6.73),(147.05,-7.05),(147.6,-7.75),(148.2,-8.4),(148.4,-8.85),(149.2,-9.0),(149.3,-9.4),(150.05,-9.68),(149.9,-10.0),(150.45,-10.3),(150.9,-10.23),(150.7,-10.6),(150.2,-10.65),(149.6,-10.3),(148.75,-10.18),(147.9,-10.05),(147.15,-9.48),(146.53,-8.82),(145.77,-7.96),(145.0,-7.75),(144.2,-7.6),(143.6,-8.4),(143.2,-9.07),(142.2,-9.2),(141.0,-9.12)]
NBRIT=[(148.4,-5.45),(149.3,-5.55),(150.15,-5.5),(151.0,-5.0),(151.6,-4.9),(152.2,-4.2),(152.4,-4.4),(151.9,-5.0),(151.5,-5.6),(150.8,-6.1),(150.3,-6.3),(149.55,-6.2),(148.8,-6.0),(148.4,-5.8)]
NIRE=[(150.8,-2.57),(151.6,-3.0),(152.4,-3.6),(153.0,-4.3),(153.2,-4.9),(152.9,-4.7),(152.2,-3.9),(151.4,-3.2),(150.7,-2.75)]
BOUG=[(154.65,-5.4),(155.3,-5.8),(155.9,-6.6),(155.8,-6.85),(155.2,-6.5),(154.7,-5.9)]
MANUS=[(146.6,-2.05),(147.1,-1.95),(147.4,-2.05),(147.0,-2.2)]
PLACES=[('Port Moresby',147.15,-9.48,'NCD',(-1,1)),('Madang',145.8,-5.22,None,(1,-1)),('East Sepik',143.63,-3.55,None,(1,-1))]
LON0,LON1,LAT0,LAT1=140.5,156.2,-11.0,-1.6
MX,MY,MW=60,720,960
SC=MW/(LON1-LON0)
def pj(lo,la): return (MX+(lo-LON0)*SC, MY+(-la+LAT1)*SC)
def pathpts(poly,closed=True):
    pts=[pj(*p) for p in poly]+([pj(*poly[0])] if closed else []); return pts
def partial(pts,f):
    L=[math.dist(pts[i],pts[i+1]) for i in range(len(pts)-1)]; tot=sum(L); goal=tot*f; out=[pts[0]]; acc=0
    for i,l in enumerate(L):
        if acc+l<=goal: out.append(pts[i+1]); acc+=l
        else:
            r=(goal-acc)/l if l else 0; a,b=pts[i],pts[i+1]; out.append((a[0]+(b[0]-a[0])*r,a[1]+(b[1]-a[1])*r)); break
    return out
def s3(t,T=6.0):
    img=BG.copy(); d=ImageDraw.Draw(img)
    text_c(d,300,'WHERE WE WORK',40,800,GOLD,alpha=clamp((t-0.1)/0.4),img=img)
    text_c(d,360,'Papua New Guinea',84,800,WHITE,alpha=clamp((t-0.3)/0.4),img=img)
    f=ease((t-0.4)/2.6); fill_a=clamp((t-2.6)/0.6)
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay)
    for poly in [PNG_MAIN,NBRIT,NIRE,BOUG,MANUS]:
        pts=pathpts(poly)
        if fill_a>0: ld.polygon(pts[:-1],fill=(255,255,255,int(45*fill_a)))
        pp=partial(pts,f)
        if len(pp)>1: ld.line(pp,fill=GOLD+(255,),width=6,joint='curve')
    img.alpha_composite(lay)
    # pins
    for k,(name,lo,la,sub,(dx,dy)) in enumerate(PLACES):
        t0=3.2+1.0*k; u=(t-t0)/0.5
        if u<0: continue
        x,y=pj(lo,la); drop=(1-eout(min(1,u)))*-120; bounce=math.sin(min(1,u)*math.pi)*0
        py=y+drop
        pl=Image.new('RGBA',(W,H),(0,0,0,0)); pd=ImageDraw.Draw(pl)
        rr=(t-t0-0.5)
        if 0<rr<0.9: R=18+rr*90; pd.ellipse([x-R,y-R,x+R,y+R],outline=(255,255,255,int(220*(1-rr/0.9))),width=4)
        pd.ellipse([x-16,py-16,x+16,py+16],fill=WHITE+(255,),outline=PURPLE+(255,),width=6)
        a=clamp((t-t0-0.3)/0.4); f1=font(44,800); f2=font(30,600)
        lbl=name; bb=pd.textbbox((0,0),lbl,font=f1); tw=bb[2]-bb[0]
        lx=x+28 if dx>0 else x-28-tw; ly=y-80 if dy<0 else y+24
        pd.rounded_rectangle([lx-14,ly-8,lx+tw+14,ly+56+(34 if sub else 0)],14,fill=DEEP+(int(220*a),))
        pd.text((lx,ly),lbl,font=f1,fill=WHITE+(int(255*a),))
        if sub: pd.text((lx,ly+52),sub,font=f2,fill=GOLD+(int(255*a),))
        img.alpha_composite(pl)
    text_c(ImageDraw.Draw(img),1500,'NCD · Madang · East Sepik',44,700,LIGHT,alpha=clamp((t-6.2)/0.5),img=img)
    fade_from(img,t,0.3); fade_to(img,t,T,0.3); return img
# ---------------- S5 impact
STATS=[(256,'young people reached'),(16,'trainings'),(4,'communities')]
def s5(t,T=5.0):
    img=BG.copy(); d=ImageDraw.Draw(img)
    text_c(d,330,'OUR IMPACT',40,800,GOLD,alpha=clamp(t/0.4),img=img)
    for k,(n,l) in enumerate(STATS):
        t0=0.3+1.2*k; u=eout((t-t0)/1.5)
        if t<t0: continue
        y=560+k*360; v=int(round(n*u))
        text_c(d,y,str(v),190,900,WHITE,alpha=clamp((t-t0)/0.3),img=img)
        text_c(d,y+215,l,48,600,LIGHT,alpha=clamp((t-t0-0.2)/0.4),img=img)
    text_c(d,1680,'across 3 provinces since 2016',38,600,GOLD,alpha=clamp((t-4.6)/0.6),img=img)
    fade_from(img,t,0.3); fade_to(img,t,T,0.3); return img
# ---------------- S6 end
def s6(t,T=4.0):
    img=BG.copy(); rings(img,W//2,760,t,[0.2,4.0])
    L=logo(520); img.alpha_composite(L,(W//2-L.size[0]//2,760-L.size[1]//2))
    d=ImageDraw.Draw(img)
    text_c(d,1130,'Follow us',56,700,WHITE,alpha=clamp((t-0.3)/0.4),img=img)
    text_c(d,1210,'@emplesiapng',96,900,GOLD,alpha=clamp((t-0.5)/0.4),img=img)
    text_c(d,1350,'Facebook · Instagram · YouTube · LinkedIn',38,600,LIGHT,alpha=clamp((t-0.8)/0.4),img=img)
    text_c(d,1560,'Em ples ya · This is home',44,700,WHITE,alpha=clamp((t-1.2)/0.5),img=img)
    fade_from(img,t,0.3); fade_to(img,t,T,0.8); return img
P6=[('media.jpg','Media literacy',0.5,0.45),('emplesia-cleanup-2025.webp','Clean-ups',0.35,0.35),('youth.jpg','Mentoring',0.5,0.45),('emplesia-radio-maria.webp','On air',0.3,0.4),('field-sinub.jpg','Climate stories',0.5,0.5),('emplesia-morata-youth.webp','Community groups',0.5,0.4)]
_src={}
def _img(p):
    if p not in _src: _src[p]=Image.open(p).convert('RGB')
    return _src[p]
def tag(img,x,y,s,size=30,a=1.0):
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(lay); f=font(size,800); bb=d.textbbox((0,0),s,font=f); tw=bb[2]-bb[0]
    d.rounded_rectangle([x,y,x+tw+36,y+size+30],12,fill=PURPLE+(int(255*a),)); d.text((x+18,y+10),s,font=f,fill=WHITE+(int(255*a),)); img.alpha_composite(lay)
TILE_T0=0.6; TILE_GAP=0.6
def s4c(t,T=7.5):
    img=Image.new('RGBA',(W,H),WHITE+(255,)); hh=320; g=6; tw=(W-g)//2; th=(H-hh-g*3)//3
    hy=int(-hh*(1-eout(t/0.5))); d=ImageDraw.Draw(img); d.rectangle([0,hy,W,hy+hh],fill=DEEP)
    text_c(d,hy+hh//2-70,'WHAT WE DO',40,800,GOLD); text_c(d,hy+hh//2-15,'Young people caring for home',52,800,WHITE)
    for i,(p,l,fx,fy) in enumerate(P6):
        t0=TILE_T0+TILE_GAP*i; u=(t-t0)/0.5
        if u<=0: continue
        x=(i%2)*(tw+g); y=hh+g+(i//2)*(th+g)
        z=1.0+0.06*clamp((t-t0)/(T-t0)); sc=0.9+0.1*eout(u)
        tile=cover(_img(p),tw,th,z,fx,fy)
        if sc<1:
            sw,shh=int(tw*sc),int(th*sc); tile=tile.resize((sw,shh)); ox,oy=x+(tw-sw)//2,y+(th-shh)//2
        else: ox,oy=x,y
        tile=tile.convert('RGBA'); a=clamp(u)
        if a<1: tile.putalpha(int(255*a))
        img.alpha_composite(tile,(ox,oy))
        tag(img,x+20,y+th-80,l,30,clamp((t-t0-0.25)/0.3))
    fade_from(img,t,0.3); fade_to(img,t,T,0.35); return img

WM=None
def watermark(img):
    global WM
    if WM is None: WM=logo(150)
    img.alpha_composite(WM,(W-WM.size[0]-40,60))
def hook_scene(path,l1,l2,t,T,fx=0.5,fy=0.5):
    im,b0=_load(path); img=b0.copy()
    cw=W; ch=int(cw*im.size[1]/im.size[0]); z=1.0+0.10*t/T
    card=cover(im,cw,ch,z,fx,fy).convert('RGBA'); y=int(H*0.56-ch/2)
    img.alpha_composite(card,(0,y))
    d=ImageDraw.Draw(img)
    for k,(line,col,t0) in enumerate([(l1,WHITE,0.0),(l2,GOLD,0.3)]):
        u=eout((t-t0)/0.35)
        if u<=0: continue
        lay=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(lay); f=font(96,900)
        bb=ld.textbbox((0,0),line,font=f); x=(W-(bb[2]-bb[0]))//2; yy=y-330+k*115+int((1-u)*40)
        ld.text((x,yy),line,font=f,fill=col+(int(255*clamp(u)),)); img.alpha_composite(lay)
    watermark(img); return img
def h1(t,T=2.5):
    img=hook_scene('erosion.jpg','Our islands are','disappearing.',t,T,0.5,0.5); return img
def h2(t,T=3.0):
    img=hook_scene('field-sinub.jpg','Young people are','telling the story.',t,T,0.5,0.55); fade_to(img,t,T,0.3); return img
SCENES=[('h1',h1,2.5),('h2',h2,3.0),('s2',s2,4.5),('s3',s3,8.0),('s4',s4c,10.0),('s5',s5,6.5),('s6',s6,5.5)]
if __name__=='__main__':
    mode=sys.argv[1]
    if mode=='stills':
        picks=[('h1',0.15),('h1',1.5),('h2',1.5),('s2',2.5)]
        fn={n:(f,T) for n,f,T in SCENES}; ims=[]
        for n,tt in picks:
            f,T=fn[n]; ims.append(f(tt,T).convert('RGB'))
        sheet=Image.new('RGB',(270*len(ims),480),'white')
        for i,im in enumerate(ims): sheet.paste(im.resize((270,480)),(i*270,0))
        sheet.save('/tmp/stills.jpg',quality=88)
        ims[2].save('/tmp/map_full.jpg',quality=88)
    else:
        for n,f,T in SCENES:
            if mode!='all' and n!=mode: continue
            e=Enc(n); N=int(round(T*FPS))
            for i in range(N): e.add(f(i/FPS,T))
            e.close(); print(n,'done',flush=True)
