from pathlib import Path
from PIL import Image
import json

root=Path('C:/workspace/Ticket_Guard/output/presentation-template/deliverables/intro-animation')
W,H=1280,720
shots=[Image.open(root/f'intro-{i:02}.png').convert('RGB') for i in range(1,4)]
bg=Image.new('RGB',(W,H),'#F0EEFC')
FPS=20
DT=50

def ease(t):
    t=max(0,min(1,t))
    return t*t*(3-2*t)

def scene(index,t):
    # Restrained camera motion keeps all source text inside the safe area.
    if index<2:
        scale=1+0.012*ease(t)
        sw,sh=round(W*scale),round(H*scale)
        im=shots[index].resize((sw,sh),Image.Resampling.LANCZOS)
        x,y=(sw-W)//2,(sh-H)//2
        return im.crop((x,y,x+W,y+H))
    # Logo settles upward gently as it appears, with no bounce.
    y=round(20*(1-ease(min(t*2,1))))
    im=bg.copy()
    im.paste(shots[index],(0,y))
    return im

frames=[]
# Each news screen starts 2.5 seconds after the previous one.
for n in range(10):
    frames.append(Image.blend(bg,scene(0,0),ease(n/9)))
for i in range(2):
    for n in range(37):
        frames.append(scene(i,n/49))
    for n in range(13):
        frames.append(Image.blend(scene(i,(37+n)/49),scene(i+1,n/49),ease((n+1)/13)))
for n in range(50):
    frames.append(scene(2,(13+n)/49))

# A shared palette prevents changes in the color palette between frames.
sheet=Image.new('RGB',(640,360*3),'#F0EEFC')
for i,im in enumerate(shots):
    sheet.paste(im.resize((640,360),Image.Resampling.LANCZOS),(0,360*i))
palette=sheet.quantize(colors=256,method=Image.Quantize.MEDIANCUT)
encoded=[f.quantize(palette=palette,dither=Image.Dither.NONE) for f in frames]
encoded[0].save(root/'TicketGuard_intro_smooth_once.gif',save_all=True,append_images=encoded[1:],duration=DT,disposal=1,optimize=True)
loopframes=encoded.copy()
for n in range(14):
    f=Image.blend(scene(2,1),scene(0,0),ease((n+1)/14))
    loopframes.append(f.quantize(palette=palette,dither=Image.Dither.NONE))
loopframes[0].save(root/'TicketGuard_intro_smooth_loop.gif',save_all=True,append_images=loopframes[1:],duration=DT,disposal=1,optimize=True,loop=0)
frames[46].save(root/'smooth-transition-preview.png')
checks=[]
for name in ['TicketGuard_intro_smooth_once.gif','TicketGuard_intro_smooth_loop.gif']:
    with Image.open(root/name) as im:
        total=0
        for i in range(im.n_frames):
            im.seek(i)
            total+=im.info['duration']
        assert im.size==(W,H)
        checks.append(dict(file=name,frames=im.n_frames,duration_ms=total,loop=im.info.get('loop','once'),bytes=(root/name).stat().st_size))
print(json.dumps(checks))
