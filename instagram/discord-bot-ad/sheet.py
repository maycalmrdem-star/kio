import sys
from PIL import Image, ImageDraw, ImageFont
out, files = sys.argv[1], sys.argv[2:]
w,h=432,540; pad=36; top=70; per=5
rows=(len(files)+per-1)//per; cols=min(per,len(files))
S=Image.new('RGB',(pad+cols*(w+pad), rows*(top+h)+pad),'#1a1b1f'); d=ImageDraw.Draw(S)
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',32)
for i,fn in enumerate(files):
    r,c=divmod(i,per); x=pad+c*(w+pad); y=r*(top+h)+top
    S.paste(Image.open(fn).resize((w,h),Image.LANCZOS),(x,y)); d.text((x+w//2-10,y-50),str(i+1),fill='#ffffff',font=f)
S.save(out)
