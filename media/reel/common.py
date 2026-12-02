import numpy as np, math, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
PURPLE=(96,14,150); DEEP=(46,15,74); GOLD=(255,191,0); WHITE=(255,255,255); LIGHT=(230,218,242)
FP='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
_fc={}
def font(size,w=800):
    k=(size,w)
    if k not in _fc:
        f=ImageFont.truetype(FP,size); f.set_variation_by_axes([w]); _fc[k]=f
    return _fc[k]
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def eout(t): t=max(0,min(1,t)); return 1-(1-t)**3
def clamp(t): return max(0,min(1,t))
def text_c(d,y,s,size,w=800,fill=WHITE,alpha=1.0,img=None):
    f=font(size,w); bb=d.textbbox((0,0),s,font=f); x=(W-(bb[2]-bb[0]))//2
    if alpha>=1: d.text((x,y),s,font=f,fill=fill); return
    lay=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(lay).text((x,y),s,font=f,fill=fill+(int(255*alpha),))
    img.alpha_composite(lay)
def cover(im,w,h,zoom=1.0,fx=0.5,fy=0.5):
    iw,ih=im.size; s=max(w/iw,h/ih)*zoom; nw,nh=int(iw*s+0.5),int(ih*s+0.5)
    r=im.resize((nw,nh),Image.BICUBIC); x=int((nw-w)*fx); y=int((nh-h)*fy); return r.crop((x,y,x+w,y+h))
def rounded(im,rad):
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).rounded_rectangle([0,0,im.size[0]-1,im.size[1]-1],rad,fill=255); o=im.convert('RGBA'); o.putalpha(m); return o
class Enc:
    def __init__(s,name): 
        s.name=name; s.tmp=name+'.part.mp4'
        s.p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-r',str(FPS),s.tmp],stdin=subprocess.PIPE)
    def add(s,img): s.p.stdin.write(img.convert('RGB').tobytes())
    def close(s):
        s.p.stdin.close(); 
        if s.p.wait()==0: os.replace(s.tmp,s.name+'.mp4')
        else: raise SystemExit('ffmpeg failed '+s.name)
