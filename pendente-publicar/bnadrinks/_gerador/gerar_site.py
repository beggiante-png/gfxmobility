# Gera o pacote do site "Açaí na Garrafa" (Feira Grande-AL) a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo bna_), função de push (bna-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'bnadrinks/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='BNA Drinks';WA='5545998036152';IG='bna_driinks';PFX='bna'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'bnadrinks-'+k))
# ---------- limpa e copia a base (sem o gerador e sem SQL específico do outro site)
if os.path.exists(DST+'alterados'):shutil.rmtree(DST+'alterados')
shutil.copytree(SRC+'alterados',DST+'alterados')
if os.path.exists(DST+'push'):shutil.rmtree(DST+'push')
os.makedirs(DST+'push')
for f in os.listdir(OUT+'fotos'):os.remove(OUT+'fotos/'+f)
BG=(10,8,6)
def save(n,im,q=88):im.convert('RGB').save(OUT+'fotos/'+n,quality=q,optimize=True)
# ---------- logo (foto de perfil redonda) e ícones
L0=Image.open(H+'/fontes/logo.jpg').convert('RGB')
lg=L0.convert('RGBA');m=Image.new('L',lg.size,0);ImageDraw.Draw(m).ellipse((0,0,lg.width-1,lg.height-1),fill=255);lg.putalpha(m)
lg.resize((512,512),Image.LANCZOS).save(OUT+'fotos/logo.png')
def icon(s,pad):
    c=Image.new('RGB',(s,s),(12,10,8));t=s-2*pad;x=lg.resize((t,t),Image.LANCZOS);c.paste(x,(pad,pad),x);return c
icon(192,8).save(OUT+'icone-192.png');icon(512,20).save(OUT+'icone-512.png');icon(512,80).save(OUT+'icone-maskable-512.png')
_l=Image.new('RGB',(700,700),BG);_x=lg.resize((620,620),Image.LANCZOS);_l.paste(_x,(40,40),_x)
_h=Image.new('RGB',(1000,1000),BG);_y=lg.resize((900,900),Image.LANCZOS);_h.paste(_y,(50,50),_y);save('hero.jpg',_h,86);save('sobre.jpg',_l.resize((1000,1000)),84);save('p_logo.jpg',_l,86)
# banner do topo: preto e dourado, com o logo, a garrafa da arte do dono e o texto
def _topo():
    import numpy as np
    from PIL import ImageFont,ImageFilter as _IF
    Wb,Hb=1800,1013;GOLD=(238,196,76);CRE=(246,236,210)
    B=Image.new('RGB',(Wb,Hb),(10,8,6));g=np.array(B).astype(float)
    yy,xx=np.mgrid[0:Hb,0:Wb];g+=(np.exp(-(((xx-1330)/520.)**2+((yy-520)/520.)**2))[...,None]*np.array([70,38,10]))+(np.exp(-(((xx-420)/460.)**2+((yy-500)/420.)**2))[...,None]*np.array([46,30,8]))
    B=Image.fromarray(np.clip(g,0,255).astype(np.uint8)).convert('RGBA')
    bt=Image.open(H+'/fontes/cardapio.jpg').convert('RGB').crop((770,360,1284,1500))    # garrafa grande da arte
    bt=bt.resize((int(bt.width*1000/bt.height),1000),Image.LANCZOS)
    m=Image.new('L',bt.size,255);md=ImageDraw.Draw(m)
    f=np.ones(bt.size[::-1]);F=90
    for i in range(F):
        k=i/F;f[:,i]*=k;f[:,-1-i]*=k;f[i,:]*=k;f[-1-i,:]*=k
    bt.putalpha(Image.fromarray((f*255).astype(np.uint8)));B.alpha_composite(bt,(Wb-bt.width-40,Hb-bt.height-6))
    lg2=lg.resize((430,430),Image.LANCZOS);sh=Image.new('RGBA',(520,520),(0,0,0,0));ImageDraw.Draw(sh).ellipse((40,60,480,500),fill=(0,0,0,150));B.alpha_composite(sh.filter(_IF.GaussianBlur(26)),(70,110));B.alpha_composite(lg2,(110,110))
    d=ImageDraw.Draw(B);I='/usr/share/fonts/opentype/inter/'
    def fn(n,sz):return ImageFont.truetype(I+n,sz)
    d.text((110,590),'AÇAÍ NA GARRAFA',font=fn('InterDisplay-Black.otf',88),fill=GOLD)
    d.text((112,696),'500 ml · R$ 25,00',font=fn('Inter-ExtraBold.otf',54),fill=CRE)
    d.rounded_rectangle((112,800,602,884),42,fill=GOLD);d.text((357,842),'ENTREGA GRÁTIS',font=fn('InterDisplay-Black.otf',40),fill=(14,10,6),anchor='mm')
    B.convert('RGB').save(OUT+'fotos/topo-v1.jpg',quality=88,optimize=True)
_topo()
# ---------- cardápio
# cardápio: por enquanto paçoca e mousse de morango com Nutella (R$ 15,00 cada); os outros sabores entram quando o dono mandar
# ---------- cardápio da BNA Drinks (arte do dono): garrafa de 500 ml, R$ 25,00 cada
CG='Açaí na garrafa · 500 ml'
SAB=[('ninho-nutella','Ninho com Nutella','Açaí na garrafa de 500 ml com creme de Ninho e Nutella.'),('morango-nutella','Morango com Nutella','Açaí na garrafa de 500 ml com creme de morango e Nutella.'),('maracuja-nutella','Maracujá com Nutella','Açaí na garrafa de 500 ml com creme de maracujá e Nutella.'),('napolitano','Napolitano','Açaí na garrafa de 500 ml com maracujá, morango e Nutella.'),('ninho-morango','Ninho com Morango','Açaí na garrafa de 500 ml com creme de Ninho e morango.')]
PROD=[dict(k=k,n=n+' · 500 ml',p=25.0,c=CG,d=d,o=[],av=True) for k,n,d in SAB]
def foto(chave,f):
    # fotos aprovadas pelo dono (folha de 500 ml): quadro vertical completado nas laterais com o próprio fundo, para o card quadrado
    import numpy as np
    from PIL import ImageFilter as _IF
    c=Image.open(H+'/fontes/gb_%d.png'%['ninho-nutella','morango-nutella','maracuja-nutella','napolitano','ninho-morango'].index(chave)).convert('RGB')
    w,h=c.size;T=h;arr=np.array(c);px=(T-w)//2
    pad=np.pad(arr,((0,0),(px,T-w-px),(0,0)),mode='edge');bl=np.array(Image.fromarray(pad).filter(_IF.GaussianBlur(30))).astype(float)
    wt=np.zeros(T);wt[:px]=1;wt[px+w:]=1
    for i in range(50):wt[px+i]=max(wt[px+i],1-i/50);wt[px+w-1-i]=max(wt[px+w-1-i],1-i/50)
    out=Image.fromarray((pad*(1-wt[None,:,None])+bl*wt[None,:,None]).astype(np.uint8)).resize((900,900),Image.LANCZOS).filter(_IF.UnsharpMask(radius=2,percent=50,threshold=2))
    n_='p_%s-v2.jpg'%chave;save(n_,out,92);return 'fotos/'+n_
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=x['av']))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='açaí na garrafa de 500 ml em 5 sabores, por R$ 25,00. Entrega grátis em Medianeira - PR. Peça pelo site.'
HORA='Consulte pelo WhatsApp'
def tema(s):
    for a,b_ in [('--primary:#5b1a9c;--secondary:#f5b800;--bg:#22073a;--text:#f4ecfb;--surface:#35104f;','--primary:#a67c12;--secondary:#f2c94c;--bg:#0c0a08;--text:#f6ecd2;--surface:#181410;'),('--on-secondary:#ffffff','--on-secondary:#1a1206'),
      ('#4a0d63 0,#22073a 55%,#18032a 100%) fixed,#22073a','#2a1d08 0,#0c0a08 55%,#070504 100%) fixed,#0c0a08'),
      (':root{--primary:#5b1a9c;--secondary:#f5b800;--bg:#22073a;--text:#f4ecfb;--surface:#35104f;',':root{--primary:#a67c12;--secondary:#f2c94c;--bg:#0c0a08;--text:#f6ecd2;--surface:#181410;'),
      ('#4b1583,#1d0836','#6b4a0c,#1a1206'),('theme-color" content="#f6effd"','theme-color" content="#0c0a08"'),
      (':root{--primary:#3b0f6b;--secondary:#f5b800;--bg:#f6effd;--text:#1f0d38;--surface:#ffffff;',':root{--primary:#8a6410;--secondary:#e0b441;--bg:#f7f1e3;--text:#241b08;--surface:#ffffff;'),
      ('theme-color" content="#2e0e5c"','theme-color" content="#5a4108"'),('#2a0b49','#1c1608'),('#4b1583','#5a4208'),('#0a0512','#070504'),('#f4ecfb','#f6ecd2'),('#3b0f6b','#0c0a08'),('#2e0e5c','#5a4108'),('#f4eefb','#f7f1e3')]:s=s.replace(a,b_)
    return s
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Entrega grátis · Medianeira - PR'),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Açaí na garrafa com sabor de verdade'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Açaí na garrafa de 500 ml em 5 sabores. Entrega grátis. Peça pelo site.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Açaí na garrafa com sabor de verdade</h2>'),
      ('<span>Loja delivery</span>','<span>Medianeira - PR · Entrega grátis</span>'),('Loja delivery','Medianeira - PR · Entrega grátis'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo-v1.jpg'),
      ('1 garrafa de 500 ml grátis','1 garrafa grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>A BNA Drinks serve açaí na garrafa de 500 ml, em cinco sabores: Ninho com Nutella, Morango com Nutella, Maracujá com Nutella, Napolitano (maracujá, morango e Nutella) e Ninho com Morango. Cada garrafa custa R$ 25,00 e a entrega é grátis em Medianeira - PR. Peça a sua!</p>',s)
    s=s.replace('Açaí na Garrafa',NOME)
    return tema(s)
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
s=prefixo(textos(s));s=s.replace('bna-v1','bna-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2048/1152!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2048/1152!important}}</style>',1)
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
p=prefixo(textos(p))
open(OUT+'painel.html','w',encoding='utf8').write(p)
for f in ('adm/index.html','admin/index.html','sw.js','painel-sw.js','manifest.webmanifest','painel.webmanifest'):
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('bna-v29','bna-v30').replace('bna-v29','bna-v32').replace('bna-v1','bna-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-bna-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Açaí na Garrafa .RJ: cardápio inicial (3 sabores de 300 ml, preço provisório). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.bna_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'bnadrinks','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
