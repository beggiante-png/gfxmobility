# Gera o pacote do site "Gourmet da Drica" (Rondonópolis-MT) a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo gdd_), função de push (gdd-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'gourmetdadrica/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='Gourmet da Drica';WA='5566992659393';IG='gourmet_dadrica';PFX='gdd'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'gourmetdadrica-'+k))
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
Image.open(H+'/fontes/topo.jpg').convert('RGB').resize((1800,int(1800*1152/2048)),Image.LANCZOS).save(OUT+'fotos/topo.jpg',quality=86,optimize=True)
# ---------- cardápio
# cada sabor tem tamanhos com preços diferentes: o produto vale o menor tamanho e o grupo "Tamanho" soma a diferença
def brlv(v):return ('%.2f'%v).replace('.',',')
def tamanho(sz):
    base=sz[0][1];return {'id':'tm','name':'Tamanho','min':1,'max':1,'choices':[{'id':'tm%d'%i,'name':l,'price':round(p-base,2)} for i,(l,p) in enumerate(sz)]}
CT1='Açaí na garrafa 300 ml';CT2='Açaí na garrafa 500 ml';CT3='Açaí no copo';CT4='Geladinho gourmet'
SABG=[('ninho','Creme de ninho'),('morango','Creme de morango'),('pacoca','Creme de paçoca'),('banana','Creme de banana'),('oreo','Creme de Oreo')]
GRATIS=['Leite condensado','Leite em pó','Granola','Paçoca','Chocoball','M&M','Banana']
PAGOS=[('Creme de ninho',5),('Creme de morango',5),('Nutella',5),('Morango (fruta)',3),('Ovomaltine',3),('Canudo',2)]
def og():  # garrafa: já vem com leite em pó, leite condensado e ovomaltine; Nutella é adicional pago
    return [{'id':'ad','name':'Adicional pago','min':0,'max':1,'choices':[{'id':'ad0','name':'Nutella','price':3}]}]
def oc():  # copo: até 3 adicionais grátis + adicionais pagos
    return [{'id':'gr','name':'Adicionais grátis (até 3)','min':0,'max':3,'choices':[{'id':'gr%d'%i,'name':n_,'price':0} for i,n_ in enumerate(GRATIS)]},
            {'id':'pg','name':'Adicionais pagos','min':0,'max':6,'choices':[{'id':'pg%d'%i,'name':n_,'price':p_} for i,(n_,p_) in enumerate(PAGOS)]}]
PROD=[]
for tam,pr,ct in (('300 ml',18,CT1),('500 ml',22,CT2)):
    for k,n in SABG:
        PROD.append(dict(k='gar-%s-%s'%(k,tam[:3]),n='Açaí na garrafa · %s · %s'%(n,tam),p=float(pr),c=ct,d='Açaí na garrafa de %s sabor %s. Já acompanha leite em pó, leite condensado e Ovomaltine.'%(tam,n.lower()),o=og(),av=True))
for tam,pr in (('300 ml',15),('500 ml',20)):
    PROD.append(dict(k='copo-%s'%tam[:3],n='Açaí no copo · %s'%tam,p=float(pr),c=CT3,d='Açaí no copo de %s com até 3 adicionais grátis à sua escolha.'%tam,o=oc(),av=True))
GEL=[('ninho-nutela','Ninho / Nutela',10),('ninho-morango','Ninho / Morango',10),('morango-pedacos','Morango com pedaços de morango',10),('morango-nutela','Morango / Nutela',10),
 ('maracuja-trufado','Maracujá trufado',10),('chocolate-trufado','Chocolate trufado',10),('prestigio','Prestígio',10),('pudim','Pudim',12)]
for k,n,pr in GEL:
    PROD.append(dict(k='gel-'+k,n='Geladinho gourmet · '+n,p=float(pr),c=CT4,d='Geladinho gourmet sabor %s.'%n.lower(),o=[],av=True))
# fotos de cada sabor enviadas pelo dono: a garrafa inteira no quadrado, menor no 300 ml e maior no 500 ml; sobras completadas com o fundo da foto (espelhado, sem desfoque)
BOX5={'ninho':(55,1705,470,950),'morango':(25,1700,490,985),'pacoca':(40,1730,440,940),'banana':(55,1720,455,930),'oreo':(45,1695,465,930)}  # fotos próprias de 500 ml
BOXG={'ninho':(310,1590,495,880),'morango':(310,1560,525,920),'pacoca':(195,1590,575,1020),'banana':(230,1570,510,925),'oreo':(222,1610,490,915)}
def _pp(k,n):
    i=k%(2*n);return i if i<n else 2*n-1-i
COPOS={'300':(195,1650,150,1220),'500':(15,1745,90,1290)}  # (topo, base, esquerda, direita) do copo em cada foto enviada
FCOPO={'300':0.70,'500':0.99}
def foto(chave,f):
    if chave.startswith('copo-'):
        import numpy as np
        tam=chave[5:8];t,bt,l,r=COPOS[tam];im=Image.open(H+'/fontes/cp_%s.jpg'%tam).convert('RGB');W_,H_=im.size
        S=int((bt-t)/FCOPO[tam]);cy=(t+bt)//2;top=cy-S//2;a=np.array(im)
        if tam=='500':S=min(S,H_);top=0
        if top<0 or top+S>H_:
            pt=max(0,-top);pb=max(0,top+S-H_);a=np.pad(a,((pt,pb),(0,0),(0,0)),mode='reflect');top+=pt
        a=a[top:top+S];pad=max(0,(S-W_)//2);pr=max(0,S-W_-pad);l2=l-25;r2=r+25
        if pad>0 or pr>0:
            Lp=np.stack([a[:,_pp(q,l2)] for q in range(pad,0,-1)],1);Rp=np.stack([a[:,W_-1-_pp(q,W_-r2)] for q in range(pr)],1);a=np.concatenate([Lp,a,Rp],1)
        else:
            x0=(l+r)//2-S//2;x0=max(0,min(W_-S,x0));a=a[:,x0:x0+S]
        n_='p_%s-13.jpg'%chave;save(n_,Image.fromarray(a).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    if chave.startswith('gar-') and chave[4:].rsplit('-',1)[0] in BOXG:
        import numpy as np
        k,tam=chave[4:].rsplit('-',1)
        if tam=='500' and k in BOX5:t,bt,l,r=BOX5[k];im=Image.open(H+'/fontes/gf5_%s.jpg'%k).convert('RGB')
        else:t,bt,l,r=BOXG[k];im=Image.open(H+'/fontes/gf_%s.jpg'%k).convert('RGB')
        W_,H_=im.size
        S=int((bt-t)/(0.92 if tam=='500' else 0.80));cy=(t+bt)//2;top=cy-S//2;a=np.array(im)
        if top<0 or top+S>H_:
            pt=max(0,-top);pb=max(0,top+S-H_);a=np.pad(a,((pt,pb),(0,0),(0,0)),mode='reflect');top+=pt
        a=a[top:top+S];pad=max(0,(S-W_)//2);pr=max(0,S-W_-pad);l2=l-25;r2=r+25
        if pad>0 or pr>0:
            Lp=np.stack([a[:,_pp(q,l2)] for q in range(pad,0,-1)],1);Rp=np.stack([a[:,W_-1-_pp(q,W_-r2)] for q in range(pr)],1);a=np.concatenate([Lp,a,Rp],1)
        else:
            x0=(l+r)//2-S//2;x0=max(0,min(W_-S,x0));a=a[:,x0:x0+S]
        n_='p_%s-11.jpg'%chave;save(n_,Image.fromarray(a).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    # fotos recortadas dos cartazes da loja, num quadrado com o fundo do próprio cartaz nas sobras (sem desfoque)
    if chave=='gel-ninho-nutela':   # foto própria do geladinho: recorte quadrado com o geladinho inteiro
        im=Image.open(H+'/fontes/gel_ninho_nutela.jpg').convert('RGB');W_=im.width;y0=240
        n_='p_gel-ninho-nutela.jpg';save(n_,im.crop((0,y0,W_,y0+W_)).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    if chave=='gel-morango-pedacos':   # foto própria do geladinho: recorte quadrado com o geladinho e os morangos
        im=Image.open(H+'/fontes/gel_morango_pedacos.jpg').convert('RGB');W_=im.width;y0=min(im.height-W_,360)
        n_='p_gel-morango-pedacos.jpg';save(n_,im.crop((0,y0,W_,y0+W_)).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    if chave in ('gel-morango-nutela','gel-ninho-morango','gel-maracuja-trufado','gel-chocolate-trufado','gel-prestigio','gel-pudim'):   # fotos próprias dos geladinhos: recorte quadrado com o geladinho inteiro
        arq_={'gel-morango-nutela':('gel_morango_nutela',330),'gel-ninho-morango':('gel_ninho_morango',380),'gel-maracuja-trufado':('gel_maracuja_trufado',420),'gel-chocolate-trufado':('gel_chocolate_trufado',330),'gel-prestigio':('gel_prestigio',330),'gel-pudim':('gel_pudim',420)}[chave]
        im=Image.open(H+'/fontes/%s.jpg'%arq_[0]).convert('RGB');W_=im.width;y0=min(im.height-W_,arq_[1])
        n_='p_%s.jpg'%chave;save(n_,im.crop((0,y0,W_,y0+W_)).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    arq='garrafa' if chave.startswith('gar-') else ('copo' if chave.startswith('copo-') else 'geladinhos')
    im=Image.open(H+'/fontes/%s.jpg'%arq).convert('RGB')
    if arq=='copo':   # recorte da logo: tira o que está fora do círculo
        lg_=Image.open(H+'/fontes/logo_orig.jpg').convert('RGB');m_=Image.new('L',lg_.size,0);ImageDraw.Draw(m_).ellipse((8,8,1272,1272),fill=255)
        bgc=Image.new('RGB',lg_.size,(50,6,52));bgc.paste(lg_,(0,0),m_);im=bgc.crop((60,715,625,1255))
    bgcol={'garrafa':(79,10,39),'copo':(50,6,52),'geladinhos':(252,222,234)}[arq]
    S=max(im.size);cv=Image.new('RGB',(S,S),bgcol);cv.paste(im,((S-im.width)//2,(S-im.height)//2))
    n='p_%s.jpg'%arq;save(n,cv.resize((800,800),Image.LANCZOS),88);return 'fotos/'+n
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=True))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='açaí na garrafa, açaí no copo e geladinho gourmet. Delivery e retirada em Rondonópolis - MT. Peça pelo site.'
HORA='Ter a dom 14h–22h · Seg fechado'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Um pedacinho de felicidade, feito com carinho.'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Geladinho gourmet e açaí na garrafa e no copo. Escolha, peça pelo site e receba em casa em Rondonópolis, ou retire na loja.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Geladinho gourmet e açaí, feitos com carinho</h2>'),
      ('<span>Loja delivery</span>','<span>Rondonópolis - MT · Delivery e retirada</span>'),('Loja delivery','Rondonópolis - MT · Delivery e retirada'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo.jpg'),
      ('1 garrafa de 500 ml grátis','1 garrafa de 300 ml grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>A Gourmet da Drica faz geladinho gourmet e açaí com muito carinho: açaí na garrafa (300 ml e 500 ml), açaí no copo (300 ml e 500 ml) e geladinhos gourmet. Peça pelo site, com entrega ou retirada em Rondonópolis!</p>',s)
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
s=prefixo(textos(s));s=s.replace('gdd-v28','gdd-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2048/1152!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2048/1152!important}}</style>',1)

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
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('gdd-v29','gdd-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-gdd-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Gourmet da Drica (Rondonópolis-MT): cardápio inicial (garrafa, copo e geladinho gourmet). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.gdd_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'gourmetdadrica','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
