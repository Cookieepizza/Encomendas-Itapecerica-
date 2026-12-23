import subprocess,sys
F=sys.argv[1]; OUT=sys.argv[2]
S=[(153.0,156.0),(0.0,2.85),(6.0,9.0),(13.5,17.5),(37.5,40.5),(47.0,50.0),(58.9,60.85),(72.0,75.5),
   (82.0,85.5),(95.0,98.0),(109.0,113.0),(120.0,123.0),(139.5,143.5),(146.5,150.0),(156.5,161.5)]
inp=[];fl=[]
for i,(a,b) in enumerate(S):
    d=b-a; inp+=['-ss',str(a),'-t',str(d),'-i',F]
    fl.append(f"[{i}:v]setpts=PTS-STARTPTS,scale=1080:1920:flags=lanczos,setsar=1,fps=30,eq=saturation=1.06:contrast=1.03[v{i}]")
    fl.append(f"[{i}:a]asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.04,afade=t=out:st={d-0.05:.3f}:d=0.05[a{i}]")
n=len(S); fl.append(''.join(f'[v{i}][a{i}]' for i in range(n))+f"concat=n={n}:v=1:a=1[v][a0x]")
fl.append("[a0x]loudnorm=I=-18:TP=-2[a]")
cmd=['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fl),'-map','[v]','-map','[a]','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',OUT]
subprocess.run(cmd,check=True); print(round(sum(b-a for a,b in S),1))
