# Gera o pacote do site "Jequi Açaí" a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo jeq_), função de push (jeq-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'jequiacai/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='Jequi Açaí';WA='5569993645979';IG='jequiacai_o_mellhor_da_cidade';PFX='jeq'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'jequiacai-'+k))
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
# cardápio: 7 sabores em dois tamanhos (500 ml e 300 ml), cada tamanho é um produto separado, como no cardápio de papel
def tam(sz):   # o produto vale o menor tamanho; o grupo "Tamanho" soma a diferença
    base=sz[0][1];return {'id':'tm','name':'Tamanho','min':1,'max':1,'choices':[{'id':'tm%d'%i,'name':l,'price':round(p-base,2)} for i,(l,p) in enumerate(sz)]}
GAR=[('ninho','Creme de Ninho','açaí na garrafa trufada com creme de Ninho.'),('ovomaltine','Creme de Ovomaltine','açaí na garrafa trufada com creme de Ovomaltine.'),
 ('maracuja','Creme de Maracujá','açaí na garrafa trufada com creme de maracujá.'),('cupuacu','Creme de Cupuaçu','açaí na garrafa trufada com creme de cupuaçu.'),('nutella','Nutella','açaí na garrafa trufada com Nutella.')]
PRG={'400':22.0,'500':25.0}
PROD=[]
for t_,cat in (('400','Garrafa gourmet 400 ml'),('500','Garrafa gourmet 500 ml')):
    for k,n,d in GAR:PROD.append(dict(k='gar-%s-%s'%(k,t_),n='%s · %s ml'%(n,t_),p=PRG[t_],c=cat,d='Garrafa gourmet de %s ml: '%t_+d,o=[],av=True))
for t_,pr_ in (('300',27.0),('400',30.0),('500',35.0)):
    PROD.append(dict(k='cp-tapioca-'+t_,n='Açaí Tapioca dos Deuses · copo %s ml'%t_,p=pr_,c='Copos',d='Copo de %s ml: açaí com creme de tapioca e coco, leite ninho, leite condensado e flocos de arroz. Uma combinação perfeita para os amantes de açaí!'%t_,o=[],av=True))
for t_,pr_ in (('300',26.0),('400',28.0),('500',36.0)):
    PROD.append(dict(k='cp-premium2-'+t_,n='Açaí Premium 2 · copo %s ml'%t_,p=pr_,c='Copos',d='Copo de %s ml: açaí premium 2 com creme de cupuaçu, creme de ninho, banana fresca e Nutella. Camadas de prazer que conquistam!'%t_,o=[],av=True))
for t_,pr_ in (('300',24.0),('400',27.0),('500',31.0)):
    PROD.append(dict(k='cp-premium-'+t_,n='Açaí Premium · copo %s ml'%t_,p=pr_,c='Copos',d='Copo de %s ml: açaí premium cremoso com creme de ninho, geleia de morango artesanal e leite em pó para finalizar. Irresistível, leve e cremoso!'%t_,o=[],av=True))
# fotos das garrafas do dono (9:16): (topo, base, esquerda, direita) na escala de ~1125 px de largura
BOX5={'ninho':(260,1860,300,835),'ovomaltine':(215,1905,255,865),'maracuja':(160,1830,285,810),'cupuacu':(140,1870,180,740),'nutella':(130,1750,270,850)}
BOX={'ninho':(95,1845,315,830),'ovomaltine':(100,1890,280,840),'maracuja':(165,1830,305,785),'cupuacu':(165,1850,185,730),'nutella':(145,1760,300,815)}
def _pp(k,n):
    i=k%(2*n);return i if i<n else 2*n-1-i
# copos: recortes dos cartazes (arquivo, esquerda, topo, direita, base)
CP={'cp-premium':('cartaz_premium',358,480,1052,1100),'cp-tapioca':('cartaz_tapioca',0,372,700,1185),'cp-premium2':('cartaz_premium2',545,300,1140,1092)}
def foto(chave,f):
    import numpy as np
    if chave.startswith(('cp-tapioca-','cp-premium2-','cp-premium-')):   # fotos dos copos da tapioca enviadas pelo dono (9:16): quadrado com o copo inteiro; 500 ml ocupa mais que 300 ml
        tp=chave[-3:];fam='gt' if 'tapioca' in chave else ('gp2' if 'premium2' in chave else 'gp');im=Image.open(H+'/fontes/%s_%s.jpg'%(fam,tp)).convert('RGB');W_,H_=im.size;fc=W_/1125
        t,b,l,r={'gt':{'300':(470,1690,160,980),'400':(330,1725,115,1005),'500':(340,1905,15,1120)},'gp2':{'300':(545,1565,225,905),'400':(405,1655,185,935),'500':(420,1690,170,960)},'gp':{'300':(480,1570,255,845),'400':(395,1725,220,885),'500':(275,1655,190,930)}}[fam][tp];t,b,l,r=[int(v*fc) for v in (t,b,l,r)]
        S=int((b-t)/{'300':0.66,'400':0.82,'500':0.97}[tp]);cy=(t+b)//2;top=cy-S//2;a=np.array(im)
        pt=max(0,-top);pb=max(0,top+S-H_)
        if pt or pb:a=np.pad(a,((pt,pb),(0,0),(0,0)),mode='reflect');top+=pt
        a=a[top:top+S];pad=max(0,(S-W_)//2)
        if pad>0:
            pr=S-W_-pad;Lp=np.stack([a[:,_pp(q,max(40,l-10))] for q in range(pad,0,-1)],1);Rp=np.stack([a[:,W_-1-_pp(q,max(40,W_-r-10))] for q in range(pr)],1);a=np.concatenate([Lp,a,Rp],1).astype(float)
            for x in range(pad):a[:,x]*=0.5+0.5*(x/pad)**0.7
            for x in range(pr):a[:,S-1-x]*=0.5+0.5*(x/pr)**0.7
            a=a.clip(0,255).astype('uint8')
        else:
            x0=max(0,min(W_-S,(l+r)//2-S//2));a=a[:,x0:x0+S]
        n_='p_%s-2.jpg'%chave;save(n_,Image.fromarray(a).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    if chave in CP:
        arq,x0,y0,x1,y1=CP[chave];im=Image.open(H+'/fontes/%s.jpg'%arq).convert('RGB').crop((x0,y0,x1,y1));S=900
        sc=min(S*0.90/im.width,S*0.90/im.height);im=im.resize((int(im.width*sc),int(im.height*sc)),Image.LANCZOS)
        bg=Image.new('RGB',(S,S));d=ImageDraw.Draw(bg)
        for y in range(S):k_=y/S;d.line((0,y,S,y),fill=(int(70-30*k_),10,int(100-45*k_)))
        m=Image.new('L',im.size,255);dm=ImageDraw.Draw(m)
        for q in range(34):dm.rectangle((q,q,im.width-1-q,im.height-1-q),outline=int(255*q/34))
        bg.paste(im,((S-im.width)//2,(S-im.height)//2),m);n_='p_%s.jpg'%chave;save(n_,bg,90);return 'fotos/'+n_
    import os
    k,tg=chave[4:].rsplit('-',1);own=tg=='500' and os.path.exists(H+'/fontes/gj5_%s.jpg'%k)
    im=Image.open(H+'/fontes/%s_%s.jpg'%('gj5' if own else 'gj',k)).convert('RGB');W_,H_=im.size;fac=W_/1125
    t,b,l,r=[int(v*fac) for v in (BOX5 if own else BOX)[k]];S=min(int((b-t)/{'400':0.74,'500':0.97 if own else 0.99}[tg]),H_);cy=(t+b)//2;top=max(0,min(H_-S,cy-S//2));a=np.array(im)[top:top+S];pad=(S-W_)//2
    if pad>0:
        pr=S-W_-pad;Lp=np.stack([a[:,_pp(q,l-20)] for q in range(pad,0,-1)],1);Rp=np.stack([a[:,W_-1-_pp(q,W_-r-20)] for q in range(pr)],1);a=np.concatenate([Lp,a,Rp],1).astype(float)
        for x in range(pad):a[:,x]*=0.55+0.45*(x/pad)**0.7
        for x in range(pr):a[:,S-1-x]*=0.55+0.45*(x/pr)**0.7
        a=a.clip(0,255).astype('uint8')
    else:
        x0=max(0,min(W_-S,(l+r)//2-S//2));a=a[:,x0:x0+S]
    n_='p_%s-2.jpg'%chave;save(n_,Image.fromarray(a).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=x['av']))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='açaí cremoso batido na hora: garrafas gourmet trufadas de 400 e 500 ml e copos de 300, 400 e 500 ml. Entrega em Ji-Paraná - RO. Peça pelo site.'
HORA='Seg a sáb 14h–23h · Dom 13h–18h'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Açaí cremoso, batido na hora'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Nosso carro-chefe é o açaí na garrafa gourmet, trufado com cremes artesanais, e temos copos Premium, Tapioca dos Deuses e Premium 2. Peça pelo site.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>O melhor açaí da cidade</h2>'),
      ('<span>Loja delivery</span>','<span>R. Menezes Filho, 3271 · Ji-Paraná - RO</span>'),('Loja delivery','R. Menezes Filho, 3271 · Ji-Paraná - RO'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo.jpg'),
      ('1 garrafa de 500 ml grátis','1 garrafa de 400 ml grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>Na Jequi Açaí você encontra açaí cremoso e saboroso, preparado com carinho: cremes e recheios artesanais, açaí tradicional e gourmet, trufados com Nutella e cremes especiais, e diversos acompanhamentos para você montar do seu gosto. Cada pedido, uma nova experiência. Fica na Rua Menezes Filho, 3271, Casa Preta, em Ji-Paraná. Peça pelo site!</p>',s)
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
s=prefixo(textos(s));s=s.replace('jeq-v28','jeq-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2048/1152!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2048/1152!important}}</style>',1)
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
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('jeq-v29','jeq-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-jeq-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Jequi Açaí: cardápio inicial (garrafa gourmet 400/500 ml e copos 300/400/500 ml). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.jeq_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'jequiacai','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
