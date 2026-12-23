import subprocess,sys
F=sys.argv[1]; OUT=sys.argv[2]
S=[(153.0,155.4,1.2),(0.0,12.0,4),(13.0,45.0,8),(45.0,58.0,6.5),(59.0,61.5,1.25),(62.0,80.0,6),
   (80.0,108.0,8),(108.0,125.0,6),(125.0,139.0,7),(139.5,145.0,1.8),(145.5,152.0,2.2),(156.5,161.5,1.0)]
inp=[];fl=[]
for i,(a,b,sp) in enumerate(S):
    inp+=['-ss',str(a),'-t',str(b-a),'-i',F]
    fl.append(f"[{i}:v]setpts=(PTS-STARTPTS)/{sp},scale=1080:1920:flags=lanczos,setsar=1,fps=30,eq=saturation=1.06:contrast=1.03[v{i}]")
n=len(S); fl.append(''.join(f'[v{i}]' for i in range(n))+f"concat=n={n}:v=1:a=0[v]")
tot=sum((b-a)/sp for a,b,sp in S)
cmd=['ffmpeg','-v','error','-y']+inp+['-f','lavfi','-t',f'{tot:.2f}','-i','anullsrc=r=48000:cl=stereo','-filter_complex',';'.join(fl),'-map','[v]','-map',f'{n}:a','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',OUT]
subprocess.run(cmd,check=True); print(round(tot,1))
