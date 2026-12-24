# Gera o pacote do site "Açaí do Carvalho" a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo acv_), função de push (acv-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'acaidocarvalho/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='Açaí do Carvalho';WA='5569992362908';IG='acai_do_carvalhoo';PFX='acv'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'acaidocarvalho-'+k))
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
SAB=[('ninho','Ninho','mousse de Ninho'),('morango','Morango','mousse de morango'),('maracuja','Maracujá','mousse de maracujá'),('pacoca','Paçoca','mousse de paçoca'),('oreo','Oreo','mousse de Oreo')]
CTP=['Ninho','Morango','Maracujá','Maracujá e morango','Napolitano']
PREC={'300':14.0,'500':16.0}   # garrafa de 400 ml: R$ 16 do cartaz
PROD=[]
TL={'300':'300','500':'400'}   # a garrafa maior é de 400 ml (o código interno '500' só nomeia os arquivos de foto)
for tam,cat in (('300','Garrafinhas 300 ml'),('500','Garrafinhas 400 ml')):
    for k,n,d in SAB:PROD.append(dict(k=k+'-'+tam,n=n+' · '+TL[tam]+' ml',p=PREC[tam],c=cat,d='Garrafinha de %s ml: açaí 100%% natural, cremoso e saboroso, com %s.'%(TL[tam],d),o=[],av=True))
PROD.append(dict(k='copo-440',n='Copo trufado · 440 ml',p=20.0,c='Copos trufados',d='Copo de 440 ml: todo o sabor do açaí com cremosidade única. Cremoso, gelado e irresistível! Pode escolher até 2 sabores.',
  o=[{'id':'cp','name':'Escolha até 2 sabores','min':1,'max':2,'choices':[{'id':'cp%d'%i,'name':n_,'price':0} for i,n_ in enumerate(CTP)]}],av=True))
# fotos do dono (9:16). (arquivo, fator display->pixel, (topo, base, esquerda, direita) da garrafa na foto)
BOX={'300':{'ninho':('g300_ninho',1.12,(170,1760,190,725)),'morango':('g300_morango',1.2,(380,1700,140,580)),'maracuja':('g300_maracuja',1.0,(95,1780,350,930)),'pacoca':('g300_pacoca',1.024,(145,1810,270,850)),'oreo':('g300_oreo',1.0,(130,1680,375,945))},
     '500':{'ninho':('g500_ninho',1.024,(175,1810,250,835)),'morango':('g500_morango',1.024,(145,1800,265,810)),'maracuja':('g500_maracuja',1.024,(75,1830,245,840)),'pacoca':('g500_pacoca',1.024,(145,1810,285,835)),'oreo':('g500_oreo',1.024,(85,1790,245,860))}}
FILL={'300':0.80,'500':0.97}   # a de 500 ml ocupa mais do quadrado: fica nítido que é maior
K=1284/924
def _pp(k,n):
    i=k%(2*n);return i if i<n else 2*n-1-i
def foto(chave,f):
    import numpy as np
    k,tam=chave.rsplit('-',1)
    if k=='copo':   # foto do copo trufado enviada pelo dono (9:16): quadrado com o copo inteiro, lados completados com o fundo espelhado
        im=Image.open(H+'/fontes/copo440.jpg').convert('RGB');W_,H_=im.size;f_=W_/1125;t,b,l,r=[int(v*f_) for v in (320,1755,50,955)]
        S=min(int((b-t)/0.92),H_);cy=(t+b)//2;top=max(0,min(H_-S,cy-S//2));a=np.array(im)[top:top+S];pad=(S-W_)//2
        if pad>0:
            pr=S-W_-pad;Lp=np.stack([a[:,_pp(q,max(2,l-5))] for q in range(pad,0,-1)],1);Rp=np.stack([a[:,W_-1-_pp(q,max(2,W_-r-5))] for q in range(pr)],1);a=np.concatenate([Lp,a,Rp],1)
        else:
            x0=max(0,min(W_-S,(l+r)//2-S//2));a=a[:,x0:x0+S]
        n_='p_copo-440-2.jpg';save(n_,Image.fromarray(a).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    arq,fac,(t,b,l,r)=BOX[tam][k];im=Image.open(H+'/fontes/%s.jpg'%arq).convert('RGB');W_,H_=im.size
    t,b,l,r=[int(v*fac) for v in (t,b,l,r)];S=min(int((b-t)/FILL[tam]),H_);cy=(t+b)//2;top=max(0,min(H_-S,cy-S//2));a=np.array(im)
    pt=max(0,-top);pb=max(0,top+S-H_)
    if pt or pb:a=np.pad(a,((pt,pb),(0,0),(0,0)),mode='reflect');top+=pt
    a=a[top:top+S];pad=(S-W_)//2
    if pad>0:
        pr=S-W_-pad;Lp=np.stack([a[:,_pp(q,l-20)] for q in range(pad,0,-1)],1);Rp=np.stack([a[:,W_-1-_pp(q,W_-r-20)] for q in range(pr)],1);a=np.concatenate([Lp,a,Rp],1).astype(float)
        for x in range(pad):a[:,x]*=0.5+0.5*(x/pad)**0.7
        for x in range(pr):a[:,S-1-x]*=0.5+0.5*(x/pr)**0.7
        a=a.clip(0,255).astype('uint8')
    else:
        x0=max(0,min(W_-S,(l+r)//2-S//2));a=a[:,x0:x0+S]
    n_='p_%s-%s-2.jpg'%(k,tam);save(n_,Image.fromarray(a).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=x['av']))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='garrafinhas de açaí de 300 e 400 ml em 5 sabores de mousse e copos trufados de 440 ml. Delivery em Porto Velho - RO. Peça pelo site.'
HORA='Seg, ter, qua e sex 13h–23h · Qui 14h–23h · Sáb 9h–18h · Dom 12h40–23h'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Sua dose diária de felicidade!'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Cremoso, saboroso e irresistível: garrafinhas de 300 e 400 ml com o mousse que você escolher e copos trufados de 440 ml. Peça pelo site.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Sua dose diária de felicidade</h2>'),
      ('<span>Loja delivery</span>','<span>Porto Velho - RO · Delivery</span>'),('Loja delivery','Porto Velho - RO · Delivery'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo.jpg'),
      ('1 garrafa de 500 ml grátis','1 garrafinha de 300 ml grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>O Açaí do Carvalho é a sua dose diária de felicidade: açaí 100% natural, feito com amor, em garrafinhas de 300 e 400 ml com mousse de Ninho, Morango, Maracujá, Paçoca ou Oreo, e copos trufados de 440 ml. Energia e disposição para qualquer hora do dia, em Porto Velho. Peça pelo site!</p>',s)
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
s=prefixo(textos(s));s=s.replace('acv-v28','acv-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2048/1152!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2048/1152!important}}</style>',1)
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
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('acv-v29','acv-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-acv-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Açaí do Carvalho: cardápio inicial (garrafinhas 300/400 ml e copo trufado 440 ml). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.acv_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'acaidocarvalho','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
