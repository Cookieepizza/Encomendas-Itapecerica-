import subprocess, os, sys
from PIL import Image, ImageDraw, ImageFont
U='/root/.claude/uploads/98eb6bad-0ba8-5c6e-8324-c42d6fde1fa9/'
C1=U+'f6e1a45b-SaveClip.App_AQOspca7t9Qf4z2mjPeNKzk7XURTRz3O2SpHIZjRg0FblK1RlMvFDTB2zietTUo-UauJSve4u03HmhnKlFRI_G_bwiezqPAqgDIgnFg.mp4'
C6=U+'683467b2-snapinsta-1797865628452.mp4'
TTS='/tmp/claude-0/s/040840960250/scratchpad/tts/'
W='/tmp/claude-0/s/040840960250/scratchpad/itap/wk/'
OUT=sys.argv[1]
FD='/usr/share/fonts/opentype/inter/'
BLK=ImageFont.truetype(FD+'InterDisplay-Black.otf',96)
XB=ImageFont.truetype(FD+'InterDisplay-ExtraBold.otf',70)
durs=[2.05,3.26,3.63,2.12,1.97,2.89]; gap=0.25; t=0.2; starts=[]
for d in durs: starts.append(round(t,2)); t+=d+gap
END=round(t+0.6,2)
# text cards: (lines, t0, t1)
bounds=[0]+[s-0.05 for s in starts[1:]]+[END]
TX=[[("OLÁ, ITAPECERICA",BLK),("DA SERRA!",BLK)],
    [("ESTAMOS",BLK),("CHEGANDOOO",BLK),("pela 1ª vez com pizza na cidade",XB)],
    [("SÓ 2 DOMINGOS",BLK),("27/12 e 03/01",BLK)],
    [("das 18h às 22h",BLK)],
    [("RETIRADA",BLK),("E ENTREGA",BLK),("(a combinar)",XB)],
    [("FAÇA JÁ SUA",BLK),("ENCOMENDA",BLK),("link fixado na bio",XB)]]
CH=(58,34,24); CREAM=(251,244,233)
def card(lines,path):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    hs=[];ws=[]
    for s,f in lines:
        b=d.textbbox((0,0),s,font=f); ws.append(b[2]-b[0]); hs.append(f.size*1.12)
    H=sum(hs)+90; Wd=max(max(ws)+120,940)
    y0=960-H/2; x0=540-Wd/2
    d.rounded_rectangle([x0,y0,x0+Wd,y0+H],radius=46,fill=CH+(240,))
    y=y0+45
    for (s,f),w,h in zip(lines,ws,hs):
        col=(255,255,255) if f is BLK else (233,163,182)
        d.text((540-w/2,y-f.size*0.12),s,font=f,fill=col); y+=h
    im.save(path)
cards=[]
for i,l in enumerate(TX):
    p=W+f'card{i}.png'; card(l,p); cards.append((p,bounds[i],bounds[i+1]))
# shots: (src, ss, out_dur)
cuts=[0,2.4,4.3,6.1,8.0,9.9,12.3,14.5,END]
src=[(C1,1.0),(C6,3.0),(C6,11.0),(C6,19.5),(C6,27.0),(C6,33.5),(C1,5.0),(C1,9.5)]
inputs=[];fl=[]
for i,((s,ss),a,b) in enumerate(zip(src,cuts,cuts[1:])):
    inputs+=['-ss',str(ss),'-t',str(b-a),'-i',s]
    fl.append(f"[{i}:v]scale=1080:1920,setsar=1,fps=30,eq=saturation=1.08:contrast=1.03,setpts=PTS-STARTPTS[v{i}]")
n=len(src)
fl.append(''.join(f'[v{i}]' for i in range(n))+f"concat=n={n}:v=1:a=0[bg]")
last='bg'
for j,(p,a,b) in enumerate(cards):
    inputs+=['-i',p]
    fl.append(f"[{last}][{n+j}:v]overlay=0:0:enable='between(t,{a:.2f},{b:.2f})'[o{j}]"); last=f'o{j}'
voice=sys.argv[2]; k0=n+len(cards)
for i,s in enumerate(starts):
    inputs+=['-i',TTS+f'{voice}_{i}.wav']
    fl.append(f"[{k0+i}:a]aresample=48000,adelay={int(s*1000)}:all=1[a{i}]")
fl.append(''.join(f'[a{i}]' for i in range(len(starts)))+f"amix=inputs={len(starts)}:normalize=0,apad,atrim=0:{END},acompressor=threshold=-18dB:ratio=3,loudnorm=I=-15:TP=-1.5[aout]")
cmd=['ffmpeg','-v','error','-y']+inputs+['-filter_complex',';'.join(fl),'-map',f'[{last}]','-map','[aout]','-t',str(END),'-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-movflags','+faststart',OUT]
subprocess.run(cmd,check=True); print(OUT,END,starts)
