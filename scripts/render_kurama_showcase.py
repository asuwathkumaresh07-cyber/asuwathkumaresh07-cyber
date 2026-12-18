"""Large text-free Kurama motion portrait, using the calendar's shared geometry."""
from pathlib import Path
import math
from PIL import Image,ImageDraw
from gif_activity import actor, body_pose, MOTION_FRAMES

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/naruto/gif'
body=Image.open(ROOT/'assets/aot/live/kurama-body.png').convert('RGBA')
frames=[]
sheet=Image.new('RGBA',(320*8,176*8))
for frame in range(MOTION_FRAMES):sheet.alpha_composite(body_pose(frame),((frame%8)*320,(frame//8)*176))
sheet.save(ROOT/'assets/aot/live/kurama-motion.png',optimize=True)
for i in range(64):
    t=i/64;phase=t*math.tau
    image=Image.new('RGBA',(640,400),'#14151a');d=ImageDraw.Draw(image)
    for radius in range(170,40,-4):
        strength=round(9*(1-radius/180));colour=(30+strength*3,23+strength,24,255)
        d.ellipse((285-radius,205-radius,285+radius,205+radius),fill=colour)
    for k in range(16):
        x=(k*67+math.sin(phase+k)*12)%540+10;y=(k*29-t*370)%370+15
        a=round(100+80*math.sin(phase+k));d.ellipse((x,y,x+2,y+2),fill=(255,157,45,max(40,a)))
    fox,anchor=actor(body,phase/.48,0,1,3.2)
    image.alpha_composite(fox,(round(550-anchor[0]),round(203-anchor[1]+math.sin(phase*2)*2)))
    frames.append(image.convert('RGB').quantize(colors=192,dither=Image.Dither.NONE))
OUT.mkdir(parents=True,exist_ok=True)
frames[0].save(OUT/'kurama-showcase.gif',save_all=True,append_images=frames[1:],duration=60,loop=0,optimize=True,disposal=1)
frames[0].save(OUT/'kurama-showcase-still.gif')
preview=Image.new('RGB',(640*2,400*2))
for cell,frame in enumerate([0,16,32,48]):preview.paste(frames[frame].convert('RGB'),((cell%2)*640,(cell//2)*400))
(ROOT/'.preview').mkdir(exist_ok=True)
preview.save(ROOT/'.preview/kurama-body-motion-contact.png')
print('Kurama showcase:',(OUT/'kurama-showcase.gif').stat().st_size,'bytes;64 moving frames.')
