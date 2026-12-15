# Gera o site Dual Drone (página única). Rodar: python3 gerar_site.py
import os,json,hashlib,shutil
from PIL import Image
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/..')+'/'
O=R+'alterados/'
if os.path.exists(O):shutil.rmtree(O)
os.makedirs(O+'img')
WA='5527999453471'  # LEIA: número lido de print borrado — CONFIRMAR com o cliente
BG=(11,36,24)
lg=Image.open(H+'/logo.jpg').convert('RGB')
lg.crop((150,380,1134,980)).save(O+'img/logo.jpg',quality=90)
def ic(s,pad):
    c=Image.new('RGB',(s,s),BG);x=lg.crop((150,380,1134,980));t=s-2*pad;x=x.resize((t,int(t*600/984)));c.paste(x,(pad,(s-x.height)//2));return c
ic(192,10).save(O+'img/icon-192.png');ic(512,30).save(O+'img/icon-512.png');ic(180,10).save(O+'img/apple-touch-icon.png')
def sv(n,src,box,w=1100):
    im=Image.open(H+'/'+src).convert('RGB').crop(box);r=w/im.width;im.resize((w,int(im.height*r)),Image.LANCZOS).save(O+'img/'+n,quality=82,optimize=True)
sv('hero.jpg','slide5.jpg',(0,470,1284,1330),1280)
sv('f1.jpg','slide3.jpg',(0,170,1284,1230))
sv('f2.jpg','slide4.jpg',(0,160,1284,1000))
from PIL import ImageEnhance
_m=Image.open(H+'/slide1.jpg').convert('RGB').crop((100,1040,1190,1290));_m=ImageEnhance.Brightness(_m).enhance(1.9);_m=ImageEnhance.Color(_m).enhance(1.25);_m=ImageEnhance.Contrast(_m).enhance(1.1);_m.save(O+'img/milho.jpg',quality=84,optimize=True)
json.dump({'name':'Dual Drone','short_name':'Dual Drone','start_url':'/','display':'standalone','background_color':'#0b2418','theme_color':'#0b2418','icons':[{'src':'img/icon-192.png','sizes':'192x192','type':'image/png'},{'src':'img/icon-512.png','sizes':'512x512','type':'image/png'}]},open(O+'manifest.webmanifest','w'))
msg='Olá! Vim pelo site da Dual Drone e gostaria de um orçamento.'
html=open(H+'/modelo.html',encoding='utf8').read().replace('%%WA%%',WA).replace('%%MSG%%',__import__('urllib.parse').parse.quote(msg))
open(O+'index.html','w',encoding='utf8').write(html)
fl=[]
for root,_,fs in os.walk(O):
    for f in fs:
        fp=os.path.join(root,f);b=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,O),'sha':hashlib.sha1(b).hexdigest(),'size':len(b)})
json.dump({'name':'dualdrone','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(R+'manifest.json','w'),indent=1)
print('ok',len(fl))
