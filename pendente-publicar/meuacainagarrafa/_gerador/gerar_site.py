# Gera o pacote do site "Meu Açaí na Garrafa" (Cacoal-RO) a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo mag_), função de push (mag-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'meuacainagarrafa/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='Meu Açaí na Garrafa';WA='5569981068893';IG='meuacai10';PFX='mag'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'meuacai-'+k))
# ---------- limpa e copia a base (sem o gerador e sem SQL específico do outro site)
if os.path.exists(DST+'alterados'):shutil.rmtree(DST+'alterados')
shutil.copytree(SRC+'alterados',DST+'alterados')
if os.path.exists(DST+'push'):shutil.rmtree(DST+'push')
os.makedirs(DST+'push')
for f in os.listdir(OUT+'fotos'):os.remove(OUT+'fotos/'+f)
BG=(24,10,40)
def save(n,im,q=88):im.convert('RGB').save(OUT+'fotos/'+n,quality=q,optimize=True)
# ---------- logo (foto de perfil redonda) e ícones
L0=Image.open(H+'/fontes/logo.jpg').convert('RGB')
lg=L0.crop((218,68,1066,916)).convert('RGBA');m=Image.new('L',lg.size,0);ImageDraw.Draw(m).ellipse((0,0,lg.width-1,lg.height-1),fill=255);lg.putalpha(m)
lg.resize((512,512),Image.LANCZOS).save(OUT+'fotos/logo.png')
def icon(s,pad):
    c=Image.new('RGB',(s,s),(59,15,107));t=s-2*pad;x=lg.resize((t,t),Image.LANCZOS);c.paste(x,(pad,pad),x);return c
icon(192,8).save(OUT+'icone-192.png');icon(512,20).save(OUT+'icone-512.png');icon(512,80).save(OUT+'icone-maskable-512.png')
_l=Image.new('RGB',(700,700),BG);_x=lg.resize((620,620),Image.LANCZOS);_l.paste(_x,(40,40),_x)
_h=Image.new('RGB',(1000,1000),BG);_y=lg.resize((900,900),Image.LANCZOS);_h.paste(_y,(50,50),_y);save('hero.jpg',_h,86);save('sobre.jpg',_l.resize((1000,1000)),84);save('p_logo.jpg',_l,86)
# (topo agora usa fontes/topo.jpg, copiado para fotos/topo.jpg) banner antigo (degradê roxo com o logo)
B=Image.new('RGB',(1600,900));d=ImageDraw.Draw(B)
for y in range(900):k=y/900;d.line((0,y,1600,y),fill=(int(92-50*k),int(18-6*k),int(150-70*k)))
ov=Image.new('RGBA',(1600,900),(0,0,0,0));o=ImageDraw.Draw(ov)
for i in range(-3,9):o.polygon([(i*260,0),(i*260+90,0),(i*260+990,900),(i*260+900,900)],fill=(255,255,255,12))
B=Image.alpha_composite(B.convert('RGBA'),ov);big=lg.resize((780,780),Image.LANCZOS);sh=Image.new('RGBA',(900,900),(0,0,0,0));ImageDraw.Draw(sh).ellipse((60,90,840,870),fill=(0,0,0,120));B.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)),(350,0));B.alpha_composite(big,(410,60));B.convert('RGB').save(OUT+'fotos/banner.jpg',quality=86,optimize=True)
Image.open(H+'/fontes/topo.jpg').convert('RGB').resize((1600,900),Image.LANCZOS).save(OUT+'fotos/topo.jpg',quality=86,optimize=True)
# ---------- cardápio
# (chave, nome, preço, categoria, descrição, foto: (menu, posição 0-4) ou 'pote')
G='Açaí na garrafa de 300 ml, gelado e cremoso, '
PROD=[('tradicional','Açaí tradicional com leite em pó e leite condensado',15,'Garrafas R$ 15',G+'tradicional, com leite em pó e leite condensado.',('menu1',0)),
('pacoca-lc','Açaí com paçoca e leite condensado',15,'Garrafas R$ 15',G+'com paçoca e leite condensado.',('menu1',1)),
('nutella','Açaí com Nutella',18,'Garrafas R$ 18',G+'com Nutella.',('menu1',2)),
('nutella-ninho','Açaí com Nutella e creme ninho',18,'Garrafas R$ 18',G+'com Nutella e creme ninho.',('menu1',3)),
('ninho-lp','Açaí com creme ninho e leite em pó',18,'Garrafas R$ 18',G+'com creme ninho e leite em pó.',('menu1',4)),
('ovomaltine-lc','Açaí com ovomaltine e leite condensado',18,'Garrafas R$ 18',G+'com ovomaltine e leite condensado.',('menu2',0)),
('maracuja','Açaí com creme de maracujá',18,'Garrafas R$ 18',G+'com creme de maracujá.',('menu2',1)),
('cupuacu','Açaí com creme de cupuaçu',18,'Garrafas R$ 18',G+'com creme de cupuaçu.',('menu2',2)),
('morango','Açaí com creme de morango',18,'Garrafas R$ 18',G+'com creme de morango.',('menu2',3)),
('tentacao','Açaí tentação',20,'Garrafas R$ 20',G+'tentação: creme ninho, creme de morango e Nutella.',('menu2',4)),
('maracuja-nutella','Açaí com creme de maracujá e Nutella',20,'Garrafas R$ 20',G+'com creme de maracujá e Nutella.',('menu3',0)),
('morango-nutella','Açaí com creme de morango e Nutella',20,'Garrafas R$ 20',G+'com creme de morango e Nutella.',('menu3',1)),
('cupuacu-nutella','Açaí com creme de cupuaçu e Nutella',20,'Garrafas R$ 20',G+'com creme de cupuaçu e Nutella.',('menu3',2)),
('tres-leite','Açaí três leite',20,'Garrafas R$ 20',G+'três leite: creme ninho, leite em pó e leite condensado.',('menu3',3)),
('nutella-ovomaltine','Açaí Nutella e ovomaltine',20,'Garrafas R$ 20',G+'com Nutella e ovomaltine.',('menu3',4)),
('pote','Açaí no pote',35,'Açaí no pote','Açaí no pote de 1 kg, sem xarope de guaraná. Prontinho para comer com frutas, granola ou leite condensado.','pote')]
CEN={'menu1':(7*[0]) ,}
YS={'menu1':[604,889,1170,1450,1773],'menu2':[595,875,1165,1445,1745],'menu3':[598,870,1160,1440,1755]};WS={'menu1':1155,'menu2':1150,'menu3':1157}
def foto(chave,ref):
    if ref=='pote':
        im=Image.open(H+'/fontes/pote.jpg').convert('RGB');c=im.crop((40,1060,1244,1620));S=max(c.width,c.height);bgc=Image.new('RGB',(S,S),(40,20,70));bgc.paste(c,((S-c.width)//2,(S-c.height)//2));t=bgc.resize((700,700),Image.LANCZOS)
    else:
        mk,i=ref;im=Image.open(H+'/fontes/%s.jpg'%mk).convert('RGB');s=im.width/WS[mk];cx,cy=int(228*s),int(YS[mk][i]*s);Rr=int(98*s);t=im.crop((cx-Rr,cy-Rr,cx+Rr,cy+Rr)).resize((700,700),Image.LANCZOS)
    t=t.filter(ImageFilter.UnsharpMask(radius=2,percent=70,threshold=2))
    if ref!='pote':
        mk_=Image.new('L',(700,700),0);ImageDraw.Draw(mk_).ellipse((8,8,692,692),fill=255);cv=Image.new('RGB',(700,700),(40,16,70));cv.paste(t,(0,0),mk_);t=cv
    n='p_%s.jpg'%chave;save(n,t,90);return 'fotos/'+n
P=[]
for k,n,pr,c,d,ref in PROD:
    nm=n+(' · 1 kg' if k=='pote' else ' · 300 ml');P.append(dict(id=uid(k),n=nm,p=float(pr),c=c,img=foto(k,ref),d=d,o=[]))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='O açaí na garrafa mais cremoso de Cacoal, sem xarope de guaraná. Garrafas de 300 ml e açaí no pote de 1 kg. Peça pelo site, com delivery.'
HORA1='Seg a qua e sex 13h–20h · Qui e sáb 13h–18h'
def textos(s):
    for a,b in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('Açaí na Garrafa: nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA1),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA1+' · Dom fechado'),
      ('Nosso sabor adoçando sua vida.','O açaí na garrafa mais cremoso de Cacoal.'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Sem xarope de guaraná, mais sabor e cremosidade em cada gole. São 15 sabores de garrafa de 300 ml e o açaí no pote de 1 kg. Peça pelo site e receba rápido.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Cremoso, geladinho e sem xarope de guaraná</h2>'),
      ('<span>Loja delivery</span>','<span>Cacoal - RO · Delivery</span>'),('Loja delivery','Cacoal - RO · Delivery'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo.jpg'),
      ('1 garrafa de 500 ml grátis','1 garrafa de 300 ml grátis')]:s=s.replace(a,b)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>O Meu Açaí na Garrafa é o açaí na garrafa mais cremoso de Cacoal: geladinho, saboroso e sem xarope de guaraná. São 15 sabores de garrafa de 300 ml, de R$ 15 a R$ 20, e o açaí no pote de 1 kg por R$ 35. Peça pelo site e receba em casa!</p>',s)
    s=re.sub(r'(?<!Meu )Açaí na Garrafa',NOME,s)
    return s
def prefixo(s):return re.sub(r'(?<![A-Za-z])gar(?![A-Za-z])',PFX,s)
# ---------- index.html
s=open(SS+'index.html',encoding='utf8').read()
a=s.index('<div class="bt-grid">')+len('<div class="bt-grid">');b=s.index('</div><p class="empty"',a)
arts=re.findall(r'<article class="bt-card rv".*?</article>',s[a:b],re.S);assert ''.join(arts)==s[a:b]
mod=arts[0];p0=json.loads(re.search(r'id="mvp-menu">(.*?)</script>',s,re.S).group(1))['products']
antigo=[v for v in p0.values() if v['n'].startswith('Açaí natural')][0]
def card(i,p):
    c=mod
    for x,y in [(antigo['n'],p['n']),(antigo['d'],p['d']),('R$ 20,00',brl(p['p'])),('"20.0"','"%s"'%p['p']),('cat-tradicionais',slug(p['c'])),('fotos/p_gar.jpg',p['img'])]:c=c.replace(x,y)
    c=re.sub(r'data-add="[^"]+"','data-add="%s"'%p['id'],c);c=re.sub(r'--dl:[\d.]+s','--dl:%.2fs'%((i%6)*0.06),c,count=1);return c
s=s[:a]+''.join(card(i,p) for i,p in enumerate(P))+s[b:]
chips='<button type="button" data-filter="all" aria-pressed="true">Todos</button>'+''.join(f'<button type="button" data-filter="{slug(c)}" aria-pressed="false">{c}</button>' for c in cats)
s=re.sub(r'<div class="chips bt-chips".*?</div>(?=<div class="bt-grid">)','<div class="chips bt-chips" role="group" aria-label="Categorias">'+chips+'</div>',s,count=1,flags=re.S)
mm=re.search(r'(id="mvp-menu">)(.*?)(</script>)',s,re.S);menu=json.loads(mm.group(2));menu['products']={p['id']:{'n':p['n'],'p':p['p'],'d':p['d'],'c':p['c'],'i':p['img'],'o':[]} for p in P}
s=s[:mm.start(2)]+json.dumps(menu,ensure_ascii=False)+s[mm.end(2):]
s=prefixo(textos(s));s=s.replace('mag-v28','mag-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}</style>',1)
open(OUT+'index.html','w',encoding='utf8').write(s)
# ---------- painel.html
p=open(SS+'painel.html',encoding='utf8').read()
def jget(t,marker):
    j=t.index(marker)+(len(marker) if marker.endswith('>') else len(marker)-1);o,e=json.JSONDecoder().raw_decode(t[j:]);return j,e,o
def jrep(t,marker,obj):
    j,e,_=jget(t,marker);return t[:j]+json.dumps(obj,ensure_ascii=False)+t[j+e:]
j,e,store=jget(p,'id="mvp-store">');store['name']=NOME;store['wa']=WA;store['products']=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":True} for x in P]
p=p[:j]+json.dumps(store,ensure_ascii=False)+p[j+e:]
p=jrep(p,'DEF={',{x['id']:x['o'] for x in P});p=jrep(p,'NAMES={',{x['id']:x['n'] for x in P});p=jrep(p,'OPT={',{x['id']:{"n":"","o":[]} for x in P})
p=prefixo(textos(p));p=p.replace('Painel Açaí na Garrafa','Painel Meu Açaí na Garrafa')
open(OUT+'painel.html','w',encoding='utf8').write(p)
for f in ('adm/index.html','admin/index.html','sw.js','painel-sw.js','manifest.webmanifest','painel.webmanifest'):
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('mag-v29','mag-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo mag)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-mag-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":True} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Meu Açaí na Garrafa: cardápio inicial (15 garrafas de 300 ml + açaí no pote de 1 kg). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.mag_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'meuacainagarrafa','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
