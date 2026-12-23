# Gera o pacote do site "Açaí da Lo" a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo alo_), função de push (alo-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'acaidalo/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='Açaí da Lo';WA='5567992121783';IG='acailooh';PFX='alo'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'acaidalo-'+k))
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
Image.open(H+'/fontes/topo.jpg').convert('RGB').resize((1800,int(1800*1088/2288)),Image.LANCZOS).save(OUT+'fotos/topo.jpg',quality=86,optimize=True)
# ---------- cardápio
# cada sabor tem tamanhos com preços diferentes: o produto vale o menor tamanho e o grupo "Tamanho" soma a diferença
def brlv(v):return ('%.2f'%v).replace('.',',')
def tamanho(sz):
    base=sz[0][1];return {'id':'tm','name':'Tamanho','min':1,'max':1,'choices':[{'id':'tm%d'%i,'name':l,'price':round(p-base,2)} for i,(l,p) in enumerate(sz)]}
CT0='Promoção de Natal';CT1='Açaí no copo';CT2='Marmita';
ACOMP=['Granulado','Granola','Chocobol','Confete','Castanha de caju','Flocos de cereais','Gotas de chocolate','Paçoca','Amendoim','Leite em pó','Ovomaltine','Leite condensado']
COBERT=['Cobertura de morango','Cobertura de chocolate','Chantilly','Mel','Calda de caramelo']
FRUTAS=['Morango','Banana','Kiwi','Maçã','Abacaxi','Uva','Manga']
CREMES=['Chocolate com avelã','Creme de ninho','Doce de leite']
def itens(pre):  # escolha incluída: acompanhamentos, coberturas e frutas
    out=[]
    for g,l in (('Acompanhamento',ACOMP),('Cobertura',COBERT),('Fruta',FRUTAS)):
        out+=[{'id':'%s%s%d'%(pre,g[0].lower(),i),'name':n_,'price':0} for i,n_ in enumerate(l)]
    return out
def grupos(n,pre=''):
    return [{'id':pre+'in','name':'Escolha até %d (acompanhamentos, coberturas e frutas)'%n,'min':0,'max':n,'choices':itens(pre)},
            {'id':pre+'af','name':'Fruta adicional (+ R$ 2,00 cada)','min':0,'max':4,'choices':[{'id':pre+'af%d'%i,'name':n_,'price':2} for i,n_ in enumerate(FRUTAS)]},
            {'id':pre+'ad','name':'Doce adicional (+ R$ 2,00 cada)','min':0,'max':4,'choices':[{'id':pre+'ad%d'%i,'name':n_,'price':2} for i,n_ in enumerate(ACOMP+COBERT)]},
            {'id':pre+'nu','name':'Nutella (+ R$ 5,00)','min':0,'max':1,'choices':[{'id':pre+'nu0','name':'Nutella','price':5}]},
            {'id':pre+'cr','name':'Cremes (+ R$ 5,00 cada)','min':0,'max':3,'choices':[{'id':pre+'cr%d'%i,'name':n_,'price':5} for i,n_ in enumerate(CREMES)]}]
PROD=[dict(k='promo-natal',n='Promoção da Looh · 2 copos de 500 ml',p=39.99,c=CT0,d='Especial de Natal: dois copos de 500 ml por apenas R$ 39,99. Monte cada copo do seu jeito.',o=grupos(4,'a')+[dict(g) for g in []],av=True)]
# promoção: dois copos, cada um com a sua escolha
g1=grupos(4,'a');g2=grupos(4,'b')
for g in g1:g['name']='Copo 1 · '+g['name']
for g in g2:g['name']='Copo 2 · '+g['name']
PROD[0]['o']=[g1[0],g2[0]]+g1[1:]+g2[1:]
for k,n,pr,nn,ct in (('copo-300','Açaí no copo · 300 ml',15,4,CT1),('copo-500','Açaí no copo · 500 ml',22,4,CT1),('copo-700','Açaí no copo · 700 ml',28,5,CT1),('marmita','Marmita de açaí · 1.100 ml',45,6,CT2)):
    PROD.append(dict(k=k,n=n,p=float(pr),c=ct,d='%s com %d acompanhamentos à sua escolha (acompanhamentos, coberturas ou frutas). Monte do seu jeitinho!'%(n.split(' · ')[1],nn),o=grupos(nn),av=True))
# fotos dos tamanhos enviadas pelo dono: (arquivo, topo, base, esquerda, direita do copo, fração da altura do quadrado)
# 300 ml menor, 500 ml médio, 700 ml grande; a marmita é recortada em quadrado
COPOS={'copo-300':('copo300',505,1415,300,1085,0.66),'copo-500':('copo500',320,1600,275,1125,0.84),'copo-700':('copo700',50,1570,210,1230,0.97)}
def _pp(k,n):
    i=k%(2*n);return i if i<n else 2*n-1-i
def foto(chave,f):
    import numpy as np
    if chave=='promo-natal':   # foto dos 2 copos de 500 ml: recorte quadrado com os dois copos inteiros
        im=Image.open(H+'/fontes/dois_copos.jpg').convert('RGB');W_=im.width;y0=330
        n_='p_promo-natal-2.jpg';save(n_,im.crop((0,y0,W_,y0+W_)).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    if chave=='marmita':
        im=Image.open(H+'/fontes/marmita.jpg').convert('RGB');W_=im.width;y0=im.height-W_
        n_='p_marmita.jpg';save(n_,im.crop((0,y0,W_,y0+W_)).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    arq,t,bt,l,r,fill=COPOS[chave];im=Image.open(H+'/fontes/%s.jpg'%arq).convert('RGB');W_,H_=im.size
    S=int((bt-t)/fill);cy=(t+bt)//2;top=cy-S//2;a=np.array(im)
    if top<0 or top+S>H_:
        pt=max(0,-top);pb=max(0,top+S-H_);a=np.pad(a,((pt,pb),(0,0),(0,0)),mode='reflect');top+=pt
    a=a[top:top+S];pad=max(0,(S-W_)//2);pr=max(0,S-W_-pad);l2=l-25;r2=r+25
    if pad>0 or pr>0:
        Lp=np.stack([a[:,_pp(q,l2)] for q in range(pad,0,-1)],1);Rp=np.stack([a[:,W_-1-_pp(q,W_-r2)] for q in range(pr)],1);a=np.concatenate([Lp,a,Rp],1)
    else:
        x0=(l+r)//2-S//2;x0=max(0,min(W_-S,x0));a=a[:,x0:x0+S]
    n_='p_%s.jpg'%chave;save(n_,Image.fromarray(a).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=True))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='açaí no copo e na marmita, com acompanhamentos, coberturas e frutas à sua escolha. Entrega com taxa e retirada. Peça pelo site.'
HORA='Entrega com taxa · Retirada: Rua Abauna, 323 - Santa Emília'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Seu momento mais gostoso!'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Monte o seu açaí do seu jeitinho: copos de 300, 500 e 700 ml ou marmita de 1.100 ml, com muitas opções de acompanhamentos, coberturas e frutas.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Monte do seu jeitinho!</h2>'),
      ('<span>Loja delivery</span>','<span>Rua Abauna, 323 · Santa Emília</span>'),('Loja delivery','Rua Abauna, 323 · Santa Emília'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo.jpg'),
      ('1 garrafa de 500 ml grátis','1 açaí de 300 ml grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>O Açaí da Lo é o seu momento mais gostoso: copos de 300, 500 e 700 ml e marmita de 1.100 ml, com muito açaí, muitos doces e frutas, tudo montado do seu jeitinho. Entregamos com taxa e você também pode retirar na Rua Abauna, 323, no Santa Emília. Aceitamos todas as formas de pagamento. Peça pelo site!</p>',s)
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
s=prefixo(textos(s));s=s.replace('alo-v28','alo-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2288/1088!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2288/1088!important}}</style>',1)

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
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('alo-v29','alo-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-alo-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Gourmet da Drica (Rondonópolis-MT): cardápio inicial (garrafa, copo e geladinho gourmet). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.alo_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'acaidalo','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
