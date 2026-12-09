# Gera o pacote do site Fresh Açaí (modelo: pacote do Açaí do Tubarão atual). Rodar: python3 gerar_site.py
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaidotubarao/alterados/.vercel/output/static/'
OUT=R+'freshacai/alterados/.vercel/output/static/'
if os.path.exists(R+'freshacai/alterados'):shutil.rmtree(R+'freshacai/alterados')
os.makedirs(OUT+'fotos');os.makedirs(OUT+'adm');os.makedirs(OUT+'admin')
shutil.copy(SRC+'../config.json',OUT+'../config.json')
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'fresh-'+k))
G=Image.open(H+'/fontes/garrafa.jpg').convert('RGB');FD=Image.open(H+'/fontes/fondue.jpg').convert('RGB');CV=Image.open(H+'/fontes/cravejado.jpg').convert('RGB');L0=Image.open(H+'/fontes/logo_origem.jpg').convert('RGB')
BG=(20,9,31)
def save(n,im,q=86):im.convert('RGB').save(OUT+'fotos/'+n,quality=q,optimize=True)
# logo e ícones
lg=L0.crop((218,48,1064,895)).convert('RGBA');m=Image.new('L',lg.size,0);ImageDraw.Draw(m).ellipse((0,0,lg.width-1,lg.height-1),fill=255);lg.putalpha(m)
lg.resize((512,512),Image.LANCZOS).save(OUT+'fotos/logo.png')
def icon(s,pad):
    c=Image.new('RGB',(s,s),(59,15,107));t=s-2*pad;x=lg.resize((t,t),Image.LANCZOS);c.paste(x,(pad,pad),x);return c
icon(192,8).save(OUT+'icone-192.png');icon(512,20).save(OUT+'icone-512.png');icon(512,80).save(OUT+'icone-maskable-512.png')
def square(im,s=700):
    c=Image.new('RGB',(s,s),BG);r=min(s/im.width,s/im.height);x=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS);c.paste(x,((s-x.width)//2,(s-x.height)//2));return c
def fruta(box):
    im=G.crop(box);s=700;bg=im.resize((s,s),Image.LANCZOS).filter(ImageFilter.GaussianBlur(40));r=min(520/im.width,520/im.height);x=im.resize((int(im.width*r),int(im.height*r)),Image.LANCZOS);bg.paste(x,((s-x.width)//2,(s-x.height)//2));return bg
save('p_garrafa.jpg',square(G.crop((25,485,565,1765))),86)
save('p_fondue.jpg',square(FD.crop((540,470,1284,1250))),86)
save('p_cravejado.jpg',square(CV.crop((70,500,870,1300))),86)
save('p_morango.jpg',fruta((85,1825,245,1960)));save('p_maracuja.jpg',fruta((525,1862,665,1948)));save('p_limao.jpg',fruta((915,1825,1045,1960)))
_h=Image.open(H+'/fontes/hero.jpg').convert('RGB');save('hero.jpg',_h.resize((1400,int(_h.height*1400/_h.width)),Image.LANCZOS),85)
save('sobre.jpg',square(G.crop((0,470,600,1780)),1000),84)
# ---------- produtos ----------
def grp(gid,name,mn,mx,ch):return {'id':gid,'name':name,'min':mn,'max':mx,'choices':[{'id':f'{gid}{i}','name':n,'price':0} for i,n in enumerate(ch)]}
P=[]
def add(key,n,p,c,img,d,o=None):P.append(dict(id=uid(key),n=n,p=p,c=c,img='fotos/'+img,d=d,o=o or []))
for n in ['Tradicional','Moranguete','Maracujudo']:add('s-'+n,n,17.99,'Sabores 500 ml','p_garrafa.jpg',f'Açaí na garrafa de 500 ml, sabor {n.lower()}.')
add('fit','Açaí turbinado (Fit)',21.99,'Fit','p_garrafa.jpg','Açaí na garrafa de 500 ml, versão fit turbinada.')
for n,novo in [('Morango c/ ninho',0),('Maracujá c/ ninho',0),('Ovomaltine c/ ninho',0),('Bis c/ Nutella',1),('Ninho c/ Nutella',0),('Três amores',1),('Ferrero Rocher',0),('Bala baiana',1)]:
    add('pr-'+n,n,19.99,'Sabores premium','p_garrafa.jpg',f'Açaí na garrafa de 500 ml, sabor {n.lower()}.'+(' Sabor novo!' if novo else ''))
add('monte','Monte sua garrafa',20.99,'Monte sua garrafa','p_garrafa.jpg','Garrafa de 500 ml do seu jeito: até 2 cremes, 2 recheios e 1 geleia.',[
 grp('a','Escolha até 2 cremes',1,2,['Maracujá','Morango','Ninho','Nutella','Doce de leite','Creme de paçoca']),
 grp('b','Escolha 2 recheios',2,2,['Ovomaltine','Bis','Neston','Leite em pó','M&Ms','Paçoca']),
 grp('c','Escolha 1 geleia',1,1,['Geleia de maracujá','Geleia de morango','Cocada cremosa'])])
for n,i in [('Morango','p_morango.jpg'),('Maracujá','p_maracuja.jpg'),('Limão','p_limao.jpg')]:add('bat-'+n,f'Batidinha de {n.lower()}',18.99,'Batidinhas',i,f'Batidinha de {n.lower()} de 500 ml. Escolha se quer com ou sem álcool.',[grp('t','Escolha o tipo',1,1,['Sem álcool','Com álcool'])])
add('fondue','Fondue no copo',22.99,'Fondue no copo','p_fondue.jpg','Copo de 400 ml, monte do seu jeito: fruta, creme e crocante.',[
 grp('f','Escolha sua fruta',1,1,['Morango','Uva','Misto']),
 grp('c','Escolha seu creme',1,1,['Creme de ninho cravejado','Creme de leitinho','Creme de chocolate black','Misto (leitinho + chocolate black)']),
 grp('k','Escolha seu crocante',1,1,['M&M\'s','Paçoca','Ovomaltine','Dubai'])])
add('cravejado','Açaí cravejado',19.99,'Açaí no copo','p_cravejado.jpg','Copo de 400 ml com creme de ninho cravejado, morango e açaí tradicional.')
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- index ----------
s=open(SRC+'index.html',encoding='utf8').read()
a=s.index('<style>.lfa-pov');e2=s.index('</script>',s.index('/*tub-km*/'))+9;s=s[:a]+s[e2:]
chips='<button type="button" data-filter="all" aria-pressed="true">Todos</button>'+''.join(f'<button type="button" data-filter="{slug(c)}" aria-pressed="false">{c}</button>' for c in cats)
s=re.sub(r'<div class="chips bt-chips".*?</div>(?=<div class="bt-grid">)','<div class="chips bt-chips" role="group" aria-label="Categorias">'+chips+'</div>',s,count=1,flags=re.S)
PLUS='<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-plus"><path d="M5 12h14"></path><path d="M12 5v14"></path></svg>'
def card(i,p):
    n=p['n'];d=p['d']
    return (f'<article class="bt-card rv" style="--dl:{(i%6)*0.06:.2f}s" data-item="true" data-cat="{slug(p["c"])}" data-text="{n} {d}"><div class="bt-card-img"><img src="{p["img"]}" alt="{n}" loading="lazy"/></div><div class="bt-card-body"><h3>{n}</h3><p>{d}</p><div class="bt-card-foot"><span class="price bt-price">{brl(p["p"])}</span><button type="button" class="add " data-add="{p["id"]}" data-name="{n}" data-price="{p["p"]}" aria-label="Adicionar {n} ao pedido">{PLUS}<span class="add-qty" hidden=""></span></button></div></div></article>')
grid='<div class="bt-grid">'+''.join(card(i,p) for i,p in enumerate(P))+'</div><p class="empty"'
s=re.sub(r'<div class="bt-grid">.*?</div><p class="empty"',lambda m:grid,s,count=1,flags=re.S)
menu={'notes':True,'upsell':[],'promos':[],'products':{p['id']:{'n':p['n'],'p':p['p'],'d':p['d'],'c':p['c'],'i':p['img'],'o':p['o']} for p in P}}
s=re.sub(r'(<script type="application/json" id="mvp-menu">).*?(</script>)',lambda m:m.group(1)+json.dumps(menu,ensure_ascii=False)+m.group(2),s,count=1,flags=re.S)
DESC='Fresh Açaí: gelado, cremoso e premium. Açaí na garrafa, fondue no copo e batidinhas em Lauro de Freitas. Delivery e retirada.'
HRS='Quarta a sábado · 16h às 00h'
R_=[('o açaí mais viciante de Porto Velho! Garrafas de 300 ml em 7 sabores e combo 2 açaí com taxa grátis até 5 km. Entrega rápida, aberto das 13h30 às 20h30.',DESC),
('Porto Velho · Aberto das 13h30 às 20h30','Lauro de Freitas · Gelado e cremoso'),
('O açaí mais viciante de Porto Velho.','Energia que bate diferente.'),
('Garrafas de 300 ml em 7 sabores cremosos e o combo 2 açaí com taxa grátis até 5 km. Peça pelo site e receba rápido.','Açaí na garrafa de 500 ml, fondue no copo e batidinhas. Monte do seu jeito e peça pelo site.'),
('Aberto todos os dias · 13h30 às 20h30','Quarta a sábado · 16h às 00h'),
('Mordida de tubarão em cada gole','Gelado, cremoso e premium'),
('O Açaí do Tubarão é o açaí mais viciante de Porto Velho. São garrafas de 300 ml em 7 sabores irresistíveis, como Nutella com Ninho, Ninho com morango e açaí com mousse de maracujá ou cupuaçu, sempre geladas e cremosas. Entrega rápida, aberto das 13h30 às 20h30, e taxa grátis em pedidos de 2 açaí até 5 km. Peça já o seu!','A Fresh Açaí faz açaí na garrafa de 500 ml em sabores tradicionais e premium, fondue no copo e batidinhas, tudo gelado e cremoso. Você ainda pode montar sua garrafa do seu jeito. Atendemos de quarta a sábado, das 16h às 00h, com delivery e retirada. Peça pelo site!'),
('Av. Mamoré, 5220 · Esperança da Comunidade, Porto Velho - RO','Rua do Imperador, 10 · Vilas de Abrantes, Lauro de Freitas - BA'),
('Av.+Mamor%C3%A9+5220+Porto+Velho+RO','Rua+do+Imperador+10+Vilas+de+Abrantes+Lauro+de+Freitas+BA'),
('https://www.instagram.com/acaidotubarao01/','https://www.instagram.com/fresh_acai19/'),
('5569993906216','5571982248214'),
('Açaí do Tubarão','Fresh Açaí'),('t_logo.jpg','hero.jpg'),('t_tigela.jpg','sobre.jpg'),
('#f5b800','#8bc34a'),('#f5b400','#8bc34a')]
for a_,b_ in R_:
    if a_ not in s:print('FALTOU',a_[:60])
    s=s.replace(a_,b_)
s=s.replace('.bt-hero .bt-bigpic{aspect-ratio:4/3}','.bt-hero .bt-bigpic{aspect-ratio:16/10}')
s=s.replace('Tubarão','Fresh Açaí').replace('tubarão','Fresh Açaí').replace('tub','fre')
print('restos index:',[m.group(0) for m in re.finditer(r'.{30}(?i:tub|porto velho|mamor|13h30|ldc).{30}',s)][:6])
open(OUT+'index.html','w',encoding='utf8').write(s)
# ---------- painel ----------
def jrep(p,marker,obj):
    j=p.index(marker)+(len(marker) if marker.endswith('>') else len(marker)-1);o,e=json.JSONDecoder().raw_decode(p[j:]);return p[:j]+json.dumps(obj,ensure_ascii=False)+p[j+e:]
p=open(SRC+'painel.html',encoding='utf8').read()
store={"name":"Fresh Açaí","logo":"fotos/logo.png","wa":"5571982248214","niche":"","demo":False,"cfg":{"open":True,"fee":0,"min":0,"eta":"30-45 min"},"coupons":[],"inbox":[],"orders":[],"panel":{"hide":[],"labels":{},"links":[],"style":"","cls":"pnl","button":True},"products":[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":True} for x in P]}
p=jrep(p,'id="mvp-store">',store)
p=jrep(p,'DEF={',{x['id']:x['o'] for x in P});p=jrep(p,'NAMES={',{x['id']:x['n'] for x in P});p=jrep(p,'OPT={',{x['id']:{"n":"","o":[]} for x in P})
p=p.replace('CID="Porto Velho - RO"','CID="Lauro de Freitas - BA"').replace('PREMIO0="1 copo de açaí de 300 ml grátis"','PREMIO0="1 garrafa de açaí grátis"')
p=p.replace('Açaí do Tubarão','Fresh Açaí').replace('Painel Tubarão','Painel Fresh Açaí').replace('Tubarão','Fresh Açaí').replace('5569993906216','5571982248214').replace('tub','fre')
print('restos painel:',[m.group(0) for m in re.finditer(r'.{25}(?i:tub|porto velho|mamor).{25}',p)][:6])
open(OUT+'painel.html','w',encoding='utf8').write(p)
for d in ('adm','admin'):
    x=open(SRC+d+'/index.html',encoding='utf8').read().replace('Açaí do Tubarão','Fresh Açaí');open(OUT+d+'/index.html','w',encoding='utf8').write(x)
for f in ('sw.js','painel-sw.js','manifest.webmanifest','painel.webmanifest'):
    x=open(SRC+f,encoding='utf8').read()
    x=x.replace('tub-v17','fre-v1').replace('o açaí mais viciante de Porto Velho! Garrafas de 300 ml em 7 sabores e combo 2 açaí com taxa grátis até 5 km. Entrega rápida, aberto das 13h30 às 20h30.',DESC)
    x=x.replace('Açaí do Tubarão','Fresh Açaí').replace('Painel Tubarão','Painel Fresh Açaí').replace('Tubarão','Fresh Açaí').replace('tub','fre')
    open(OUT+f,'w',encoding='utf8').write(x)
base=R+'freshacai/alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b).hexdigest(),'size':len(b)})
json.dump({'name':'freshacai','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(R+'freshacai/manifest.json','w'),indent=1)
print('ok',len(fl))
