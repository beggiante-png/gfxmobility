# Gera o pacote do site "Açaí do Dan" a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo dan_), função de push (dan-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'acaidodan/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='Açaí do Dan';WA='5514997095619';IG='dan_acaiteria';PFX='dan'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'acaidodan-'+k))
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
lg=L0.convert('RGBA');m=Image.new('L',lg.size,0);ImageDraw.Draw(m).ellipse((0,0,lg.width-1,lg.height-1),fill=255);lg.putalpha(m)
lg.resize((512,512),Image.LANCZOS).save(OUT+'fotos/logo.png')
def icon(s,pad):
    c=Image.new('RGB',(s,s),(59,15,107));t=s-2*pad;x=lg.resize((t,t),Image.LANCZOS);c.paste(x,(pad,pad),x);return c
icon(192,8).save(OUT+'icone-192.png');icon(512,20).save(OUT+'icone-512.png');icon(512,80).save(OUT+'icone-maskable-512.png')
_l=Image.new('RGB',(700,700),BG);_x=lg.resize((620,620),Image.LANCZOS);_l.paste(_x,(40,40),_x)
_h=Image.new('RGB',(1000,1000),BG);_y=lg.resize((900,900),Image.LANCZOS);_h.paste(_y,(50,50),_y);save('hero.jpg',_h,86);save('sobre.jpg',_l.resize((1000,1000)),84);save('p_logo.jpg',_l,86)
# banner do topo (degradê roxo com o logo)
B=Image.new('RGB',(1600,900));d=ImageDraw.Draw(B)
for y in range(900):k=y/900;d.line((0,y,1600,y),fill=(int(92-50*k),int(18-6*k),int(150-70*k)))
ov=Image.new('RGBA',(1600,900),(0,0,0,0));o=ImageDraw.Draw(ov)
for i in range(-3,9):o.polygon([(i*260,0),(i*260+90,0),(i*260+990,900),(i*260+900,900)],fill=(255,255,255,12))
B=Image.alpha_composite(B.convert('RGBA'),ov);big=lg.resize((780,780),Image.LANCZOS);sh=Image.new('RGBA',(900,900),(0,0,0,0));ImageDraw.Draw(sh).ellipse((60,90,840,870),fill=(0,0,0,120));B.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)),(350,0));B.alpha_composite(big,(410,60));B.convert('RGB').save(OUT+'fotos/banner.jpg',quality=86,optimize=True)
# ---------- cardápio
# cada sabor tem tamanhos com preços diferentes: o produto vale o menor tamanho e o grupo "Tamanho" soma a diferença
def brlv(v):return ('%.2f'%v).replace('.',',')
def tamanho(sz):
    base=sz[0][1];return {'id':'tm','name':'Tamanho','min':1,'max':1,'choices':[{'id':'tm%d'%i,'name':l,'price':round(p-base,2)} for i,(l,p) in enumerate(sz)]}
CP='Promoções';TR='Açaí tradicional';CR='Açaí com cremes';DB='Açaí com doces e bombons';RL='Roleta de açaí';BB='Bombons de açaí'
S3=lambda a,b_,c:[('300 ml',a),('500 ml',b_),('700 ml',c)];S2=lambda a,b_:[('300 ml',a),('500 ml',b_)]
SAB=[('puro','Açaí puro',TR,'Delicioso açaí natural.',[('300 ml',15),('500 ml',18),('700 ml',23),('1 L',30)],'puro'),
('tradicional','Açaí tradicional',TR,'Açaí, leite em pó, leite condensado, granola, banana e morango.',[('300 ml',21),('500 ml',26),('700 ml',32),('1 L',40)],'tradicional'),
('banana','Açaí banana',TR,'Açaí, leite em pó, leite condensado, granola e banana.',S3(17,21,25),'banana'),
('morango','Açaí morango',TR,'Açaí, leite em pó, leite condensado, granola e morango.',S3(19,23,28),'morango'),
('simples','Açaí simples',TR,'Açaí, leite condensado, leite em pó e granola.',[('300 ml',19.9),('500 ml',22),('700 ml',28)],'simples'),
('creme-ninho','Creme de ninho',CR,'Açaí, leite em pó, leite condensado e creme de ninho.',S3(23,27,31),'creme_ninho'),
('creme-avela','Creme de avelã',CR,'Açaí, leite em pó, leite condensado e creme de avelã.',S3(26,30,33),'creme_avela'),
('creme-morango','Creme de morango',CR,'Açaí, creme de morango, calda de morango e morango.',S3(21,24,29),'creme_morango'),
('creme-amendoim','Creme de amendoim',CR,'Açaí, creme de amendoim, calda de caramelo e amendoim triturado.',S3(21,24,29),'creme_amendoim'),
('avela-morango','Creme de avelã com morango',CR,'Açaí, creme de avelã e morangos.',S3(29,32,38),'avela_morango'),
('napolitano','Napolitano',CR,'Açaí, creme de morango, creme de ninho e creme de avelã.',S2(28,31),'napolitano'),
('dois-amores','Dois amores',CR,'Açaí, creme de ninho e creme de avelã.',S2(27,30),'dois_amores'),
('limoninho','Açaí limoninho',CR,'Açaí, leite em pó, creme de ninho, creme de limão e raspas de limão.',S2(22,26),'limoninho'),
('sonho-valsa','Sonho de Valsa',DB,'Açaí, leite em pó, leite condensado, creme de avelã e bombom Sonho de Valsa.',S2(25,30),'sonho_valsa'),
('ouro-branco','Ouro Branco',DB,'Açaí, leite em pó, leite condensado, creme de ninho e bombom Ouro Branco.',S2(29,30),'ouro_branco'),
('ferrero','Ferrero',DB,'Açaí, Nutella, amendoim triturado e o delicioso bombom Ferrero Rocher.',S2(28,33),'ferrero'),
('cravejado','Cravejado',DB,'Açaí, chocolate branco com cravejado, leite em pó e morango.',S2(25,30),'cravejado'),
('disquete','Disquete',DB,'Açaí, leite condensado e disquete.',S3(18,21,25),'disquete'),
('chocoball','Chocoball',DB,'Açaí, leite condensado e muito chocoball.',S3(18,21,25),'chocoball'),
('pacoca','Paçoca',DB,'Açaí, leite condensado e paçoca triturada.',S3(18,21,25),'pacoca'),
('bis','Bis',DB,'Açaí, leite em pó, leite condensado, creme bueno e BIS (branco ou preto).',S2(23,26),'bis'),
('kitkat','Kit Kat',DB,'Açaí, creme de Kit Kat e Kit Kat em pedaços.',S2(28,32),'kitkat')]
ACOMP=[('Creme de ninho',5),('Creme de avelã',5),('Creme de morango',4),('Creme de amendoim',4),('Creme bueno',4),('Disquete',3),('Chocoball',3),('Paçoca',3),('Leite em pó',2.5),('Granola',3)]
PROD=[]
PROD.append(dict(k='simples-promo',n='Açaí simples · 300 ml (promoção de dezembro)',p=9.9,c=CP,d='Novidade de dezembro: açaí simples de 300 ml por apenas R$ 9,90 cada, todos os dias.',f='simples_promo',o=[],av=True))
PROD.append(dict(k='domingo-1l',n='Açaí tradicional 1 L (promoção de domingo)',p=36.9,c=CP,d='Domingo também é dia de promoção: açaí tamanho família, 1 L tradicional, por apenas R$ 36,90. Válida aos domingos.',f='domingo_1l',o=[],av=False))
for k,n,c,ing,sz,f in SAB:
    PROD.append(dict(k=k,n=n,p=float(sz[0][1]),c=c,d=ing+' '+' · '.join('%s R$ %s'%(l,brlv(p)) for l,p in sz),f=f,o=[tamanho(sz)],av=True))
PROD.append(dict(k='roleta',n='Roleta de açaí',p=19.9,c=RL,d='Roleta de açaí com 4 compartimentos para você montar do seu jeito. Brinde: leite condensado. Escolha os acompanhamentos e as frutas.',f='roleta',av=True,
 o=[{'id':'ac','name':'Acompanhamentos (até 4)','min':0,'max':4,'choices':[{'id':'ac%d'%i,'name':n_,'price':p_} for i,(n_,p_) in enumerate(ACOMP)]},{'id':'fr','name':'Frutas (opcional)','min':0,'max':2,'choices':[{'id':'fr0','name':'Morango','price':3.5},{'id':'fr1','name':'Banana','price':2.5}]}]))
PROD.append(dict(k='bombom-acai',n='Bombom de açaí',p=12.9,c=BB,d='Bombom de açaí com cobertura de chocolate ao leite e creme de avelã.',f='bombom_acai',o=[],av=True))
PROD.append(dict(k='bombom-cravejado',n='Bombom cravejado de açaí',p=14.9,c=BB,d='Bombom cravejado de açaí com creme de ninho.',f='bombom_cravejado',o=[],av=True))
CPR=[CP,TR,CR,DB,RL,BB];PROD.sort(key=lambda x:CPR.index(x['c']))
def foto(chave,f):
    im=Image.open(H+'/fontes/%s.jpg'%f).convert('RGB');t=im.resize((700,700),Image.LANCZOS)
    t=t.filter(ImageFilter.UnsharpMask(radius=1.5,percent=40,threshold=2));n='p_%s.jpg'%chave;save(n,t,90);return 'fotos/'+n
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],x['f']),d=x['d'],o=x['o'],av=x['av']))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='açaí em copos de 300 ml a 1 L, com cremes, doces e bombons, roleta de açaí e bombons de açaí. Delivery pelo WhatsApp. Peça pelo site.'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery'),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h','Delivery pelo WhatsApp'),
      ('Nosso sabor adoçando sua vida.','Mais sabor em cada copo!'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Açaí puro, tradicional, com cremes, doces e bombons, roleta de açaí e muito mais. Escolha o tamanho, de 300 ml a 1 L, e peça pelo site com delivery.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Açaí é sempre uma boa ideia!</h2>'),
      ('<span>Loja delivery</span>','<span>Delivery · (14) 99709-5619</span>'),('Loja delivery','Delivery · (14) 99709-5619'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/banner.jpg'),
      ('1 garrafa de 500 ml grátis','1 açaí de 300 ml grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>O Açaí do Dan é o sabor que você já conhece e ama: açaí puro e tradicional, cremes, doces e bombons, a divertida Roleta de Açaí e bombons de açaí. Escolha o tamanho (300 ml, 500 ml, 700 ml ou 1 L) e peça pelo site, com delivery.</p>',s)
    s=s.replace('Açaí na Garrafa',NOME)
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
mm=re.search(r'(id="mvp-menu">)(.*?)(</script>)',s,re.S);menu=json.loads(mm.group(2));menu['products']={p['id']:{'n':p['n'],'p':p['p'],'d':p['d'],'c':p['c'],'i':p['img'],'o':p['o']} for p in P}
s=s[:mm.start(2)]+json.dumps(menu,ensure_ascii=False)+s[mm.end(2):]
s=prefixo(textos(s));s=s.replace('dan-v28','dan-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}</style>',1)
open(OUT+'index.html','w',encoding='utf8').write(s)
# ---------- painel.html
p=open(SS+'painel.html',encoding='utf8').read()
def jget(t,marker):
    j=t.index(marker)+(len(marker) if marker.endswith('>') else len(marker)-1);o,e=json.JSONDecoder().raw_decode(t[j:]);return j,e,o
def jrep(t,marker,obj):
    j,e,_=jget(t,marker);return t[:j]+json.dumps(obj,ensure_ascii=False)+t[j+e:]
j,e,store=jget(p,'id="mvp-store">');store['name']=NOME;store['wa']=WA;store['products']=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
p=p[:j]+json.dumps(store,ensure_ascii=False)+p[j+e:]
p=jrep(p,'DEF={',{x['id']:x['o'] for x in P});p=jrep(p,'NAMES={',{x['id']:x['n'] for x in P});p=jrep(p,'OPT={',{x['id']:{"n":"","o":[]} for x in P})
p=prefixo(textos(p));pass
open(OUT+'painel.html','w',encoding='utf8').write(p)
for f in ('adm/index.html','admin/index.html','sw.js','painel-sw.js','manifest.webmanifest','painel.webmanifest'):
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('dan-v29','dan-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-dan-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Açaí do Dan: cardápio inicial (24 sabores com tamanhos, roleta, promoções e bombons). As opções de tamanho ficam no próprio site. Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.dan_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'acaidodan','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
