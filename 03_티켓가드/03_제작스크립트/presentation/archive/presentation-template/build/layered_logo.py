from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np
import json,shutil

root=Path('C:/workspace/Ticket_Guard/output/presentation-template/deliverables/intro-animation')
assets=root/'logo-layers';assets.mkdir(exist_ok=True)
for name in ['z4.png','z3.png','Z.png']:
    shutil.copy2(Path('C:/Users/Playdata/Downloads')/name,assets/name)
W,H=1280,720
yy,xx=np.mgrid[0:H,0:W]
rad=np.clip(np.sqrt(((xx-640)/850)**2+((yy-300)/650)**2),0,1)
top=np.array([246,244,255]);edge=np.array([225,220,246])
bg=Image.fromarray((top[None,None,:]*(1-rad[:,:,None])+edge[None,None,:]*rad[:,:,None]).astype('uint8')).convert('RGBA')
original=[Image.open(assets/n).convert('RGBA') for n in ['Z.png','z4.png','z3.png']]
bbox=original[2].getbbox()
layers=[im.crop(bbox).resize((320,364),Image.Resampling.LANCZOS) for im in original]
font=ImageFont.truetype('C:/Windows/Fonts/malgunbd.ttf',55)
subfont=ImageFont.truetype('C:/Windows/Fonts/malgun.ttf',21)
def ease(t):
    t=max(0,min(1,t));return 1-(1-t)**3
def smooth(t):
    t=max(0,min(1,t));return t*t*(3-2*t)
def opacity(im,a):
    q=im.copy();q.putalpha(q.getchannel('A').point(lambda v:round(v*max(0,min(1,a)))));return q
def frame(t):
    im=bg.copy()
    arrival=ease(t/1.7)
    settle=smooth((t-1.5)/.8)
    x,y=480,104
    # Preserve each supplied layer. Offset silhouettes converge into one mark.
    black=opacity(layers[0],(.35*(1-settle)+.10*settle)*ease(t/.4))
    white=opacity(layers[1],.94*ease((t-.12)/.45))
    purple=opacity(layers[2],ease((t-.3)/.65))
    im.alpha_composite(black,(round(x+98*(1-arrival)+6*settle),round(y+55*(1-arrival)+9*settle)))
    im.alpha_composite(white,(round(x-76*(1-arrival)+3*settle),round(y-38*(1-arrival)+4*settle)))
    im.alpha_composite(purple,(x,round(y+18*(1-arrival))))
    # A narrow, low-opacity pass of the supplied white mark adds a light sweep.
    if 1.75<t<2.7:
        sweep=layers[1].copy()
        sx=(t-1.75)/.95*480-80
        gy,gx=np.mgrid[0:364,0:320]
        a=np.exp(-((gx+.3*gy-sx)/28)**2)*.26
        alpha=np.asarray(sweep.getchannel('A')).astype(float)*a
        sweep.putalpha(Image.fromarray(alpha.astype('uint8')))
        im.alpha_composite(sweep,(x,y))
    textalpha=smooth((t-1.0)/1.0)
    txt=Image.new('RGBA',(W,H));d=ImageDraw.Draw(txt)
    ty=round(517+16*(1-textalpha))
    d.text((640,ty),'TicketGuard',font=font,fill=(31,27,48,round(255*textalpha)),anchor='mt')
    d.text((640,605),'공정한 예매를 위한 데이터 분석',font=subfont,fill=(106,89,154,round(255*smooth((t-1.5)/.8))),anchor='mt')
    im=Image.alpha_composite(im,txt)
    return im.convert('RGB')

logo=[frame(i/20) for i in range(90)]
logo[-1].save(root/'TicketGuard_layered_logo_final.png')
logo[16].save(root/'TicketGuard_layered_logo_motion.png')
news=[Image.open(root/f'intro-{i:02}.png').convert('RGB') for i in [1,2]]
full=[]
for im in news:
    if not full:
        full.extend([im.copy() for _ in range(38)])
    else:
        full.extend([Image.blend(news[0],im,smooth((j+1)/14)) for j in range(14)])
        full.extend([im.copy() for _ in range(38)])
for j in range(14):full.append(Image.blend(news[1],logo[j],smooth((j+1)/14)))
full.extend(logo[14:])
palette_source=Image.new('RGB',(640,360*4))
for i,im in enumerate([news[0],news[1],logo[16],logo[-1]]):palette_source.paste(im.resize((640,360)),(0,360*i))
pal=palette_source.quantize(colors=256,method=Image.Quantize.MEDIANCUT)
def encode(frames,path,loop=False):
    seq=[im.quantize(palette=pal,dither=Image.Dither.NONE) for im in frames]
    kwargs={'loop':0} if loop else {}
    seq[0].save(path,save_all=True,append_images=seq[1:],duration=50,disposal=1,optimize=True,**kwargs)
    with Image.open(path) as im:
        ms=0
        for n in range(im.n_frames):im.seek(n);ms+=im.info['duration']
        return dict(file=path.name,frames=im.n_frames,milliseconds=ms,bytes=path.stat().st_size)
results=[]
results.append(encode(logo,root/'TicketGuard_layered_logo_once.gif'))
loop=logo+[Image.blend(logo[-1],logo[0],smooth((i+1)/14)) for i in range(14)]
results.append(encode(loop,root/'TicketGuard_layered_logo_loop.gif',True))
results.append(encode(full,root/'TicketGuard_intro_layered_once.gif'))
print(json.dumps(results))
