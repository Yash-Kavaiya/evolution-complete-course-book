from PIL import Image, ImageDraw, ImageFont
import os
os.chdir("/workspace/books/evolution")
W,H=1700,2210; navy=(8,14,32); teal=(64,200,200); amber=(245,180,80)
c=Image.new("RGB",(W,H),navy); d=ImageDraw.Draw(c)
art=Image.open("cover_art.jpg").convert("RGB").resize((1300,1300),Image.LANCZOS)
c.paste(art,(200,740))
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def ctr(t,y,f,col):
    w=d.textlength(t,font=f); d.text(((W-w)/2,y),t,font=f,fill=col)
d.rectangle([150,150,W-150,158],fill=teal)
ctr("EVOLUTION",205,ImageFont.truetype(B,170),(255,255,255))
ctr("THE COMPLETE COURSE",400,ImageFont.truetype(B,84),teal)
ctr("Natural selection, speciation, the origin of life,",540,ImageFont.truetype(R,48),amber)
ctr("mutations, retroviruses and the great debates",610,ImageFont.truetype(R,48),(200,215,235))
d.rectangle([150,705,W-150,713],fill=teal)
ctr("ARPIT EXPLAINS",2060,ImageFont.truetype(B,88),(255,255,255))
ctr("Book edition by Yash Kavaiya",2160,ImageFont.truetype(R,38),(200,215,235))
c.save("cover.png"); print("ok")
