# Ilustrações de cookie (provisórias, até o dono mandar fotos reais). Gera fontes/t_<k>.png (800x800) e fontes/banner.jpg
import random,math
from PIL import Image,ImageDraw,ImageFilter,ImageFont
H='fontes/'
CRE=(253,240,230);ROSA=(228,139,177);VIN=(122,29,43)
SAB={ # chave: (massa, [(cor chips, qtd, tamanho)], extra)
 'classico':((196,138,84),[((70,40,28),16,30)],None),
 'nutella':((176,118,70),[((62,34,24),9,28)],'nutella'),
 'oreo-crush':((88,58,44),[((30,22,20),14,30),((246,240,230),10,20)],None),
 'ouro-branco':((214,168,108),[((250,244,232),14,28),((200,150,60),8,18)],None),
 'kit-kat':((190,128,78),[((70,40,28),9,26)],'kitkat'),
 'red-velvet':((168,38,52),[((250,244,232),14,28)],None),
 'kinder-bueno':((204,152,96),[((236,214,176),12,28),((70,40,28),6,24)],'bueno'),
 'alpino-black':((84,52,40),[((250,244,232),12,26),((32,22,20),10,28)],None),
 'pistache':((178,176,104),[((92,140,72),16,22),((120,170,90),10,16)],None)}
def cookie(k,S=800):
    dough,chips,extra=SAB[k];r=random.Random(k);im=Image.new('RGB',(S,S),ROSA);d=ImageDraw.Draw(im)
    for y in range(S):
        t=y/S;d.line((0,y,S,y),fill=(int(236-14*t),int(160-26*t),int(192-20*t)))
    sh=Image.new('RGBA',(S,S),(0,0,0,0));ImageDraw.Draw(sh).ellipse((110,150,S-90,S-60),fill=(70,10,30,110));im.paste(sh.filter(ImageFilter.GaussianBlur(26)),(0,0),sh.filter(ImageFilter.GaussianBlur(26)))
    cx=cy=S//2;R=300;pts=[]
    for a in range(0,360,4):
        rr=R+r.uniform(-14,14);pts.append((cx+rr*math.cos(math.radians(a)),cy-10+rr*0.92*math.sin(math.radians(a))))
    dk=tuple(int(c*0.72) for c in dough);d.polygon([(x+8,y+16) for x,y in pts],fill=dk);d.polygon(pts,fill=dough)
    top=Image.new('RGBA',(S,S),(0,0,0,0));td=ImageDraw.Draw(top)
    for _ in range(260):
        a=r.uniform(0,6.28);rr=r.uniform(0,R-30);x=cx+rr*math.cos(a);y=cy-10+rr*0.9*math.sin(a);s=r.randint(6,14);c=tuple(min(255,int(v*r.uniform(1.0,1.12))) for v in dough);td.ellipse((x-s,y-s,x+s,y+s),fill=c+(110,))
    im.paste(top,(0,0),top);d=ImageDraw.Draw(im)
    if extra=='nutella':
        for i in range(5):
            a=r.uniform(0,6.28);x=cx+r.uniform(-110,110);y=cy+r.uniform(-90,80);d.ellipse((x-60,y-38,x+60,y+38),fill=(70,38,26))
        d.ellipse((cx-90,cy-60,cx+90,cy+50),fill=(58,30,22));d.ellipse((cx-60,cy-46,cx+10,cy-10),fill=(110,70,52))
    if extra=='kitkat':
        for i in range(3):
            x=cx-150+i*100;d.rounded_rectangle((x,cy-120+i*8,x+78,cy+90+i*8),10,fill=(122,74,40),outline=(60,34,20),width=4)
            for j in range(3):d.line((x+4,cy-70+j*60+i*8,x+74,cy-70+j*60+i*8),fill=(60,34,20),width=3)
    if extra=='bueno':
        d.rounded_rectangle((cx-120,cy-70,cx+120,cy+60),18,fill=(130,84,50),outline=(236,214,176),width=6)
    for col,n,s in chips:
        for _ in range(n):
            for t in range(30):
                a=r.uniform(0,6.28);rr=r.uniform(0,R-45);x=cx+rr*math.cos(a);y=cy-10+rr*0.9*math.sin(a)
                if extra in('nutella',) and abs(x-cx)<95 and abs(y-cy)<62:continue
                break
            w=r.randint(int(s*0.7),s);h=r.randint(int(s*0.55),int(s*0.9))
            d.rounded_rectangle((x-w,y-h,x+w,y+h),8,fill=col,outline=tuple(int(c*0.7) for c in col),width=2)
    return im.filter(ImageFilter.UnsharpMask(radius=2,percent=40))
for k in SAB:cookie(k).save(H+'t_%s.png'%k)
# banner 2288x1088: fundo rosa com logo e cookies
W,Hh=2288,1088;B=Image.new('RGB',(W,Hh));d=ImageDraw.Draw(B)
for y in range(Hh):
    t=y/Hh;d.line((0,y,W,y),fill=(int(150-70*t),int(34-14*t),int(62-26*t)))
ov=Image.new('RGBA',(W,Hh),(0,0,0,0));o=ImageDraw.Draw(ov)
for i in range(-3,12):o.polygon([(i*260,0),(i*260+90,0),(i*260+1000,Hh),(i*260+910,Hh)],fill=(255,255,255,12))
B=Image.alpha_composite(B.convert('RGBA'),ov)
lg=Image.open(H+'logo.jpg').convert('RGBA');m=Image.new('L',lg.size,0);ImageDraw.Draw(m).ellipse((0,0,lg.width-1,lg.height-1),fill=255);lg.putalpha(m);big=lg.resize((760,760),Image.LANCZOS)
sh=Image.new('RGBA',(900,900),(0,0,0,0));ImageDraw.Draw(sh).ellipse((60,90,840,870),fill=(0,0,0,130));B.alpha_composite(sh.filter(ImageFilter.GaussianBlur(26)),(Hh//2-60+40,40-20+60-60+60-100+(0)) if False else (150,100));B.alpha_composite(big,(190,160))
pos=[('oreo-crush',1010,70,400),('nutella',1360,300,420),('ouro-branco',1700,60,400),('red-velvet',1130,520,380),('pistache',1560,560,400),('kit-kat',1900,420,340)]
for k,x,y,s in pos:
    c=Image.open(H+'t_%s.png'%k).convert('RGB').resize((s,s),Image.LANCZOS);mm=Image.new('L',(s,s),0);ImageDraw.Draw(mm).ellipse((int(s*0.08),int(s*0.1),int(s*0.94),int(s*0.92)),fill=255);B.paste(c,(x,y),mm.filter(ImageFilter.GaussianBlur(2)))
B.convert('RGB').save(H+'banner.jpg',quality=92)
Image.open(H+'banner.jpg').resize((1144,544)).save('/tmp/claude-0/s/237809744931/scratchpad/crk_banner.jpg')
sheet=Image.new('RGB',(900,300),(30,30,30))
for i,k in enumerate(['classico','nutella','oreo-crush','ouro-branco','kit-kat','red-velvet','kinder-bueno','alpino-black','pistache']):
    sheet.paste(Image.open(H+'t_%s.png'%k).resize((100,100)),((i%9)*100,0))
sheet.crop((0,0,900,100)).save('/tmp/claude-0/s/237809744931/scratchpad/crk_sheet.jpg')
