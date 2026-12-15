import subprocess, os, sys, json, datetime as dt
from PIL import Image, ImageDraw, ImageFont
BASE=os.path.dirname(os.path.abspath(__file__)); DL=os.path.join(BASE,'dl'); WK=os.path.join(BASE,'work'); OUT=sys.argv[1]
os.makedirs(WK,exist_ok=True); os.makedirs(OUT,exist_ok=True)
FD="/usr/share/fonts/opentype/inter/"
def F(n,s): return ImageFont.truetype(FD+n,s)
BLK="InterDisplay-Black.otf"; XB="InterDisplay-ExtraBold.otf"; SB="Inter-SemiBold.otf"
W,H=1080,1920
CRE={}  # creation times BRT seconds of day
def ctime(src):
    if src not in CRE:
        s=subprocess.check_output(['ffprobe','-v','error','-show_entries','format_tags=creation_time','-of','csv=p=0',os.path.join(DL,src)]).decode().strip()
        t=dt.datetime.fromisoformat(s.replace('Z','+00:00'))-dt.timedelta(hours=3)
        CRE[src]=t.hour*3600+t.minute*60+t.second
    return CRE[src]

def card(lines, path, y=330, style='white'):
    """lines: list of (text, size, font). Rounded pills, centered."""
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for txt,size,fn in lines:
        f=F(fn,size)
        while d.textlength(txt,font=f)>W-170: size-=4; f=F(fn,size)
        l,t,r,b=d.textbbox((0,0),txt,font=f); w,h=r-l,b-t; px,py=28,18
        x=(W-w)//2
        bg=(255,255,255,240) if style=='white' else (58,34,24,235)
        fg=(40,22,15,255) if style=='white' else (255,255,255,255)
        d.rounded_rectangle([x-px,y-py,x+w+px,y+h+py],radius=22,fill=bg)
        d.text((x-l,y-t),txt,font=f,fill=fg)
        y+=h+2*py+10
    im.save(path)

def render(name, segs, audio, clock=False):
    parts=[]
    for i,s in enumerate(segs):
        src,ss,dur,sp=s['src'],s['ss'],s['dur'],s['speed']
        outdur=dur/sp; seg=os.path.join(WK,f'{name}_{i:02d}.mp4')
        vf=[f"setpts=(PTS-STARTPTS)/{sp}","scale=1080:1920:flags=lanczos","format=yuv420p","eq=saturation=1.12:contrast=1.03","fps=30"]
        if s.get('zoom'):
            z=s['zoom']; vf.insert(2,f"crop=iw/{z}:ih/{z}")
        inputs=['-ss',str(ss),'-t',str(dur),'-i',os.path.join(DL,src)]
        fc=f"[0:v]{','.join(vf)}[v0]"; last='v0'; k=1
        for j,(png,a,b) in enumerate(s.get('cards',[])):
            inputs+=['-loop','1','-t',str(outdur),'-i',png]
            fc+=f";[{last}][{k}:v]overlay=0:0:enable='between(t,{a},{b})'[v{k}]"; last=f'v{k}'; k+=1
        if clock:
            B=ctime(src)+ss
            txt="%{eif\\:mod(trunc(("+str(B)+"+t*"+str(sp)+")/3600)\\,24)\\:d\\:2}h%{eif\\:mod(trunc(("+str(B)+"+t*"+str(sp)+")/60)\\,60)\\:d\\:2}"
            fc+=f";[{last}]drawtext=fontfile={FD}{BLK}:text='{txt}':fontsize=96:fontcolor=white:box=1:boxcolor=0x3a2218@0.85:boxborderw=24:x=(w-text_w)/2:y=1380[vc]"; last='vc'
        if audio:
            at=[]; r=sp
            while r>2.0: at.append('atempo=2.0'); r/=2
            at.append(f'atempo={r}')
            fc+=f";[0:a]asetpts=PTS-STARTPTS,{','.join(at)},volume={s.get('vol',1.0)}[a]"
            amap=['-map','[a]','-c:a','aac','-b:a','160k','-ar','48000','-ac','2']
        else:
            inputs+=['-f','lavfi','-t',str(outdur),'-i','anullsrc=r=48000:cl=stereo']
            amap=['-map',f'{k}:a','-c:a','aac','-b:a','128k']
        cmd=['ffmpeg','-v','error','-y']+inputs+['-filter_complex',fc,'-map',f'[{last}]']+amap+['-t',str(outdur),'-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709',seg]
        subprocess.run(cmd,check=True); parts.append(seg)
    lst=os.path.join(WK,f'{name}.txt'); open(lst,'w').write(''.join(f"file '{p}'\n" for p in parts))
    out=os.path.join(OUT,f'{name}.mp4')
    subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',lst,'-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',out],check=True)
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',out]))
    print(name,round(d,1),'s')

C=lambda n:os.path.join(WK,n)
which=sys.argv[2:] or ['A','B','C']

if 'A' in which:
    card([("35 COOKIETONES",110,BLK),("do zero ao laço",60,XB)],C('A_hook.png'),y=300)
    card([("um por um na bandeja",54,XB)],C('A_1.png'),y=300)
    card([("pistache por cima (sem dó)",54,XB)],C('A_2.png'),y=300)
    card([("gotas de chocolate, uma a uma",54,XB)],C('A_3.png'),y=300)
    card([("olha esse topo",54,XB)],C('A_4.png'),y=300)
    card([("agora embalar os 35",54,XB)],C('A_5.png'),y=300)
    card([("tag de Boas festas em cada um",54,XB)],C('A_6.png'),y=300)
    card([("e laço nas caixas",54,XB)],C('A_7.png'),y=300)
    card([("pronto pra virar presente",58,XB),("qual você levaria?",58,XB)],C('A_end.png'),y=300,style='choc')
    A=[dict(src='IMG_8090.MOV',ss=0,dur=6,speed=2.0,cards=[(C('A_hook.png'),0,3)]),
       dict(src='IMG_8069.MOV',ss=35,dur=60,speed=15,cards=[(C('A_1.png'),0,4)]),
       dict(src='IMG_8078.MOV',ss=48,dur=20,speed=5,cards=[(C('A_2.png'),0,4)]),
       dict(src='IMG_6742.MOV',ss=2,dur=12,speed=3,cards=[(C('A_3.png'),0,4)]),
       dict(src='IMG_8086.MOV',ss=71,dur=6,speed=1.5,cards=[(C('A_4.png'),0,4)]),
       dict(src='IMG_8085.MOV',ss=10,dur=180,speed=45,cards=[(C('A_5.png'),0,4)]),
       dict(src='IMG_8087.MOV',ss=20,dur=16,speed=4,cards=[(C('A_6.png'),0,4)]),
       dict(src='IMG_8083.MOV',ss=15,dur=66,speed=16.5,cards=[(C('A_7.png'),0,4)]),
       dict(src='IMG_8090.MOV',ss=6,dur=7,speed=1.2,cards=[(C('A_end.png'),1.2,6)])]
    render('Opcao-A-35-cookietones-em-35s',A,audio=False)

if 'B' in which:
    card([("35 desses saindo hoje",70,BLK)],C('B_hook.png'),y=330)
    card([("qual você escolheria?",64,XB)],C('B_end.png'),y=330,style='choc')
    B=[dict(src='IMG_8086.MOV',ss=71,dur=4.5,speed=1.0,cards=[(C('B_hook.png'),0,4.5)]),
       dict(src='IMG_8078.MOV',ss=52,dur=8,speed=1.4),
       dict(src='IMG_6742.MOV',ss=2,dur=7.5,speed=1.5),
       dict(src='IMG_8087.MOV',ss=24,dur=9,speed=1.5),
       dict(src='IMG_8083.MOV',ss=18,dur=15,speed=2.0),
       dict(src='IMG_8089.MOV',ss=0,dur=4,speed=1.0),
       dict(src='IMG_8090.MOV',ss=0,dur=13,speed=1.3,cards=[(C('B_end.png'),5,10)])]
    render('Opcao-B-ASMR-satisfatorio',B,audio=True)

if 'C' in which:
    card([("Quanto tempo leva pra",60,XB),("finalizar e embalar",60,XB),("35 COOKIETONES?",84,BLK)],C('C_hook.png'),y=280)
    card([("3 horas depois...",70,BLK)],C('C_end1.png'),y=300,style='choc')
    card([("3 horas depois...",70,BLK),("e você, quanto tempo",54,XB),("leva pra comer 1?",54,XB)],C('C_end2.png'),y=300,style='choc')
    Cs=[dict(src='IMG_8069.MOV',ss=0,dur=116,speed=25,cards=[(C('C_hook.png'),0,4.6)]),
        dict(src='IMG_8078.MOV',ss=0,dur=104,speed=30),
        dict(src='IMG_8079.MOV',ss=8,dur=32,speed=9),
        dict(src='IMG_8082.MOV',ss=30,dur=60,speed=20),
        dict(src='IMG_8084.MOV',ss=0,dur=190,speed=60),
        dict(src='IMG_8085.MOV',ss=0,dur=198,speed=55),
        dict(src='IMG_8087.MOV',ss=0,dur=108,speed=36),
        dict(src='IMG_8088.MOV',ss=60,dur=88,speed=30),
        dict(src='IMG_8089.MOV',ss=0,dur=580,speed=160),
        dict(src='IMG_8090.MOV',ss=0,dur=13,speed=1.4,cards=[(C('C_end1.png'),0,3),(C('C_end2.png'),3,9.3)])]
    render('Opcao-C-quanto-tempo-leva',Cs,audio=False,clock=True)

if 'D' in which:
    t=lambda s,n: card([(s,56,XB)],C(n),y=300)
    card([("bora finalizar e embalar",62,XB),("35 COOKIETONES",104,BLK),("comigo?",62,XB)],C('D_hook.png'),y=280)
    t("primeiro, as bandejas",'D_1.png'); t("um por um no lugar",'D_2.png')
    t("pistache por cima (sem dó)",'D_3.png'); t("olha esse topo",'D_4.png')
    t("agora os de chocolate",'D_5.png'); t("gota por gota",'D_6.png')
    t("embalando os 35",'D_7.png'); t("tag de Boas festas em cada um",'D_8.png')
    t("pesa e finaliza um por um",'D_9.png'); t("e esse vermelho aqui...",'D_10.png')
    t("laço nas caixas",'D_11.png')
    card([("pronto pra virar presente",58,XB),("qual você levaria?",58,XB)],C('D_end.png'),y=300,style='choc')
    D=[dict(src='IMG_8090.MOV',ss=0,dur=3.5,speed=1.5,cards=[(C('D_hook.png'),0,2.33)]),
       dict(src='IMG_8076.MOV',ss=0,dur=22,speed=11,cards=[(C('D_1.png'),0,2)]),
       dict(src='IMG_8069.MOV',ss=30,dur=80,speed=20,cards=[(C('D_2.png'),0,4)]),
       dict(src='IMG_8078.MOV',ss=48,dur=52,speed=10,cards=[(C('D_3.png'),0,5.2)]),
       dict(src='IMG_8086.MOV',ss=71,dur=6,speed=1.5,cards=[(C('D_4.png'),0,4)]),
       dict(src='IMG_8082.MOV',ss=40,dur=40,speed=13,cards=[(C('D_5.png'),0,3)]),
       dict(src='IMG_6742.MOV',ss=2,dur=12,speed=3,cards=[(C('D_6.png'),0,4)]),
       dict(src='IMG_8085.MOV',ss=10,dur=180,speed=60,cards=[(C('D_7.png'),0,3)]),
       dict(src='IMG_8087.MOV',ss=20,dur=16,speed=4,cards=[(C('D_8.png'),0,4)]),
       dict(src='IMG_8089.MOV',ss=60,dur=75,speed=25,cards=[(C('D_9.png'),0,3)]),
       dict(src='IMG_8089.MOV',ss=139,dur=7,speed=1.5,cards=[(C('D_10.png'),0,4.6)]),
       dict(src='IMG_8083.MOV',ss=15,dur=66,speed=17,cards=[(C('D_11.png'),0,3.8)]),
       dict(src='IMG_8090.MOV',ss=6,dur=7,speed=1.2,cards=[(C('D_end.png'),1.0,5.8)])]
    render('Opcao-D-estilo-de-voces-melhorado',D,audio=False)
