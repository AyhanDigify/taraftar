import subprocess
from PIL import Image,ImageDraw,ImageFont
F="/System/Library/Fonts/Supplemental/Impact.ttf";A="/System/Library/Fonts/Supplemental/Arial Black.ttf"
def png(W,H,fs,ty,fs2,by,out):
    im=Image.new("RGBA",(W,H),(0,0,0,0));d=ImageDraw.Draw(im)
    f=ImageFont.truetype(F,fs);f2=ImageFont.truetype(A,fs2)
    for i,(t,c) in enumerate([("KAPINI AÇ,","white"),("TAKIMIN ASFALTTA PARLASIN",(255,179,0))]):
        w=d.textlength(t,font=f);d.text(((W-w)/2,ty+i*fs*1.08),t,font=f,fill=c,stroke_width=5,stroke_fill=(0,0,0))
    t="1.399 TL  ·  2'Lİ SET  ·  5 TAKIM";w=d.textlength(t,font=f2);x=(W-w)/2;y=H-by
    d.rounded_rectangle((x-28,y-18,x+w+28,y+fs2*1.25+18),radius=16,fill=(229,57,53));d.text((x,y),t,font=f2,fill="white")
    im.save(out)
def mk(W,H,out,vy,*a,fill=False):
    png(W,H,*a,"ov.png")
    vf=(f"[0]scale=-2:{H},crop={W}:{H}[v];" if fill else f"[0]scale={W}:-2[v];")+f"color=c=0x07080c:s={W}x{H}:d=16.2[bg];[bg][v]overlay=0:(H-h)/2+{vy}[o];[o][1]overlay=0:0"
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i","../hero.mp4","-i","ov.png","-filter_complex",vf,"-t","16.2","-c:v","libx264","-crf","22","-preset","slow","-pix_fmt","yuv420p","-movflags","+faststart","-an",out],check=True)
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss","6","-i",out,"-frames:v","1","-q:v","3",out.replace(".mp4",".jpg")],check=True)
mk(1080,1350,"montaj_4x5.mp4",95,80,22,38,90)
mk(1080,1920,"montaj_9x16.mp4",0,84,300,40,1380,fill=True)
