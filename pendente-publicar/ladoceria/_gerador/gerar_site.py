# Gera o pacote do site La Doceria a partir do pacote do Açaí do Tubarão (modelo) + cardápio novo.
import re,json,os,shutil,uuid,sys
from PIL import Image,ImageDraw
R='/home/user/gfxmobility/pendente-publicar/'
SRC=R+'acaidotubarao/alterados/.vercel/output/static/'
OUT=R+'ladoceria/alterados/.vercel/output/static/'
FIN=sys.argv[1] if len(sys.argv)>1 else '/tmp/claude-0/s/655338921603/scratchpad/ldc/f/'
if os.path.exists(R+'ladoceria/alterados'):shutil.rmtree(R+'ladoceria/alterados')
os.makedirs(OUT+'fotos');os.makedirs(OUT+'adm');os.makedirs(OUT+'admin')
shutil.copy(SRC+'../config.json',OUT+'../config.json')
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f')
def uid(k):return str(uuid.uuid5(NS,k))
BR='#4a2a1c';PINK='#c97b84'
# ---------- fotos ----------
def save(name,im,q=86):im.convert('RGB').save(OUT+'fotos/'+name,quality=q,optimize=True)
def pr(n,w=900):
    im=Image.open(FIN+n+'.jpg').convert('RGB')
    if im.width>w:im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    return im
def sqz(im,s=800):
    w,h=im.size;m=min(w,h);im=im.crop(((w-m)//2,(h-m)//2,(w-m)//2+m,(h-m)//2+m));return im.resize((s,s),Image.LANCZOS)
fotos={}
def prod_img(key,src):
    save(key+'.jpg',sqz(pr(src)),84);fotos[key]='fotos/'+key+'.jpg'
for k,s in [('acai1','acai_confete'),('acai2','acai_banana'),('garrafa','acai_garrafa'),('copo1','copo1'),('copo2','copo2'),('copo3','copo3'),('cone','cone2'),('cascone','casc2'),('pao','pao_pacote')]:prod_img(k,s)
for i in range(1,8):prod_img(f'brow{i}',f'brow{i}')
# logo/ícones
lg=Image.open(FIN+'logo.jpg').convert('RGB');lg.resize((512,512),Image.LANCZOS).save(OUT+'fotos/logo.png')
lg.resize((192,192),Image.LANCZOS).save(OUT+'icone-192.png');lg.resize((512,512),Image.LANCZOS).save(OUT+'icone-512.png')
mk=Image.new('RGB',(512,512),(74,42,28));l2=lg.resize((380,380),Image.LANCZOS);mk.paste(l2,(66,66));mk.save(OUT+'icone-maskable-512.png')
# hero (colagem) e sobre
def collage():
    W,H=1200,900;c=Image.new('RGB',(W,H),(251,243,238));g=14
    A=Image.open(FIN+'pao_fatia.jpg').convert('RGB');A=A.resize((int(A.width*H/A.height),H)) if A.width/A.height<(W*0.55)/H else A
    def cov(im,w,h):
        r=max(w/im.width,h/im.height);im=im.resize((int(im.width*r)+1,int(im.height*r)+1),Image.LANCZOS);x=(im.width-w)//2;y=(im.height-h)//2;return im.crop((x,y,x+w,y+h))
    lw=int(W*0.56);c.paste(cov(Image.open(FIN+'pao_fatia.jpg').convert('RGB'),lw-g//2,H),(0,0))
    rw=W-lw-g//2;rh=(H-2*g)//3
    for i,n in enumerate(['copo2','casc2','brow5']):c.paste(cov(Image.open(FIN+n+'.jpg').convert('RGB'),rw,rh),(lw+g//2+g//2,i*(rh+g)))
    return c
_h=Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'hero_origem.jpg')).convert('RGB');save('hero.jpg',_h.resize((1400,int(_h.height*1400/_h.width)),Image.LANCZOS),84)
save('sobre.jpg',cov if False else Image.open(FIN+'pao_pacote.jpg').convert('RGB').resize((1000,int(Image.open(FIN+'pao_pacote.jpg').height*1000/Image.open(FIN+'pao_pacote.jpg').width))),84)
# ---------- cardápio ----------
ACOMP=['Paçoca','Leite condensado','Sucrilhos','Confete','Leite em pó','Banana','Amendoim']
ADIC=[('Mousse de Maracujá',3),('Creme de Ninho',4),('Creme de Avelã',4),('Brigadeiro',4)]
FRUT=[('Morango',3),('Uva',3),('Manga',3)]
def grp(gid,name,mn,mx,ch):return {'id':gid,'name':name,'min':mn,'max':mx,'choices':[{'id':f'{gid}{i}','name':n,'price':p} for i,(n,p) in enumerate(ch)]}
def acai(tam,preco,n,img):
    return dict(key='acai'+tam,n=f'Açaí {tam} ml',p=preco,c='Açaí',img=fotos[img],d=f'Açaí cremoso de {tam} ml com {n} acompanhamentos à sua escolha. Adicionais e frutas por conta.',
      o=[grp('a',f'Escolha {n} acompanhamentos (grátis)',0,n,[(x,0) for x in ACOMP]),grp('b','Adicionais (opcional)',0,4,ADIC),grp('c','Frutas (opcional)',0,3,FRUT)])
P=[acai('300',15,3,'acai1'),acai('400',17,4,'acai2'),acai('500',20,5,'acai1')]
GS=['Maracujá','Leite em pó','Granola','Amendoim','Paçoca','Creme de Avelã']
for tam,pr_ in [('300',15),('500',20)]:
    P.append(dict(key='garrafa'+tam,n=f'Açaí na garrafa {tam} ml',p=pr_,c='Açaí na garrafa',img=fotos['garrafa'],d=f'Açaí na garrafa de {tam} ml, gelado e cremoso. Escolha o sabor.',o=[grp('s','Escolha o sabor',1,1,[(x,0) for x in GS])]))
CP=['Ninho, brigadeiro e brownie','Ninho, morango e brownie','Ninho, brigadeiro, morango e brownie','Brigadeiro, morango e brownie','Ferrero Rocher','Brigadeiro de morango, brigadeiro e brownie','Ninho com Nutella e brownie','Maracujá com brigadeiro e brownie','Surpresa de uva','Surpresa de morango']
for tam,pr_,im in [('200',15,'copo1'),('300',20,'copo2')]:
    P.append(dict(key='copo'+tam,n=f'Copo da Felicidade {tam} ml',p=pr_,c='Copo da Felicidade',img=fotos[im],d=f'Camadas cremosas no copo de {tam} ml. Escolha o sabor.',o=[grp('s','Escolha o sabor',1,1,[(x,0) for x in CP])]))
BW=['Brownie Ninho com Morango','Brownie Ninho','Brownie Ninho com Brigadeiro','Brownie Brigadeiro com Morango','Brownie Brigadeiro','Brownie Ninho com Nutella','Brownie Brigadeiro e Confete']
for i,n in enumerate(BW):
    P.append(dict(key=f'brow{i+1}',n=f'Fatia pizza · {n}',p=15,c='Fatia pizza de brownie',img=fotos[f'brow{i+1}'],d='Fatia de brownie com cobertura cremosa.',o=[]))
P.append(dict(key='cone',n='Cone trufado',p=10,c='Cones trufados',img=fotos['cone'],d='Cone recheado e coberto de chocolate. Escolha o sabor.',o=[grp('s','Escolha o sabor',1,1,[(x,0) for x in ['Brigadeiro','Oreo','Brigadeiro com Ninho','Ferrero Rocher','Ninho','Ninho com Nutella']])]))
P.append(dict(key='cascone',n='Cascone gourmet',p=15,c='Cascone gourmet',img=fotos['cascone'],d='Casquinha de chocolate com recheio cremoso. Escolha o sabor.',o=[grp('s','Escolha o sabor',1,1,[(x,0) for x in ['Brigadeiro, morango e ninho','Ninho com morango','Ninho com brigadeiro','Brigadeiro com morango','Ferrero Rocher','Kinder Bueno','Surpresa de uva','Maracujá com brigadeiro','Brigadeiro de morango com morango']])]))
P.append(dict(key='pao',n='Pão de mel',p=10,c='Pão de mel',img=fotos['pao'],d='Doce, macio e irresistível! R$ 10,00 cada. Escolha o sabor.',o=[grp('s','Escolha o sabor',1,1,[(x,0) for x in ['Doce de leite','Prestígio','Brigadeiro','Maracujá']])]))
for p in P:p['id']=uid(p['key'])
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('á','a').replace('é','e').replace('í','i').replace('ã','a').replace('ú','u')).strip('-')
def brl(v):return 'R$ '+f'{v:.2f}'.replace('.',',')
# ---------- index.html ----------
s=open(SRC+'index.html',encoding='utf8').read()
def cut(a,b_marker,after=True):
    global s
    i=s.index(a);j=s.index(b_marker,i)+(len(b_marker) if after else 0);s=s[:i]+s[j:]

a=s.index('<style>.lfa-pov');e2=s.index('</script>',s.index('/*tub-km*/'))+9;s=s[:a]+s[e2:]
# chips + cards + menu json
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
# textos
R_=[('o açaí mais viciante de Porto Velho! Garrafas de 300 ml em 7 sabores e combo 2 açaí com taxa grátis até 5 km. Entrega rápida, aberto das 13h30 às 20h30.','confeitaria em Rio Claro: açaí, copo da felicidade, brownie, cones trufados e pão de mel. Entregamos em Rio Claro.'),('Porto Velho · Aberto das 13h30 às 20h30','Rio Claro · Doces feitos com carinho'),
('O açaí mais viciante de Porto Velho.','Doces que dão água na boca em Rio Claro.'),
('Garrafas de 300 ml em 7 sabores cremosos e o combo 2 açaí com taxa grátis até 5 km. Peça pelo site e receba rápido.','Açaí, copo da felicidade, fatia pizza de brownie, cones trufados, cascone gourmet e pão de mel. Peça pelo site e receba em casa.'),
('<small>Horário</small><strong>Aberto todos os dias · 13h30 às 20h30</strong>','<small>Encomendas</small><strong>Aceitamos encomendas · chame no WhatsApp</strong>'),('Aberto todos os dias · 13h30 às 20h30','Entregamos em toda Rio Claro · Encomendas'),
('<strong>Entrega e Retirada</strong>','<strong>Entregamos em toda Rio Claro</strong>'),
('Mordida de tubarão em cada gole','Feito com carinho, do jeitinho que você gosta'),
('O Açaí do Tubarão é o açaí mais viciante de Porto Velho. São garrafas de 300 ml em 7 sabores irresistíveis, como Nutella com Ninho, Ninho com morango e açaí com mousse de maracujá ou cupuaçu, sempre geladas e cremosas. Entrega rápida, aberto das 13h30 às 20h30, e taxa grátis em pedidos de 2 açaí até 5 km. Peça já o seu!','A La Doceria é uma confeitaria de Rio Claro com açaí cremoso, copo da felicidade, fatia pizza de brownie, cones trufados, cascone gourmet e pão de mel. Entregamos em toda a cidade. Aceitamos encomendas: chame no WhatsApp!'),
('Av. Mamoré, 5220 · Esperança da Comunidade, Porto Velho - RO','Av. 1 SCT, 326 · São Caetano 2, Rio Claro - SP'),
('Av.+Mamor%C3%A9+5220+Porto+Velho+RO','Av+1+SCT+326+S%C3%A3o+Caetano+2+Rio+Claro+SP'),
('https://www.instagram.com/acaidotubarao01/','https://www.instagram.com/la_doceriarc/'),
('5569993906216','5519971004205'),
('Ex.: troco para R$ 50, ponto de referência','Ex.: dia e horário desejado, ponto de referência'),
('Açaí do Tubarão','La Doceria'),('t_logo.jpg','hero.jpg'),('t_tigela.jpg','sobre.jpg'),
('<label><input type="radio" name="cart-pay" value="Dinheiro"/>Dinheiro</label>','<label><input type="radio" name="cart-pay" value="Dinheiro"/>Dinheiro</label><label><input type="radio" name="cart-pay" value="Cartão"/>Cartão na entrega</label>'),
('--primary:#3b0f6b','--primary:'+BR),('--secondary:#f5b800','--secondary:'+PINK),('--bg:#f6effd','--bg:#fbf3ee'),('--text:#1f0d38','--text:#2e1a12'),
('#5a189a','#6b3a28'),('#4a1a7a','#5a3322'),('#f4eefb','#f9efe8'),('#f6f0fb','#f9efe8'),('#3b0f6b',BR)]
for a_,b_ in R_:
    if a_ not in s:print('FALTOU',a_[:50])
    s=s.replace(a_,b_)
s=s.replace('Tubarão','La Doceria').replace('tubarão','La Doceria').replace('tub','ldc')
left=[m.group(0) for m in re.finditer(r'.{30}(?i:tub|porto velho|mamor|13h30).{30}',s)];print('restos index:',left[:8])
open(OUT+'index.html','w',encoding='utf8').write(s)
print('index ok',len(s))

# ---------- painel ----------
def jrep(p,marker,newobj,off=0):
    j=p.index(marker)+(len(marker) if marker.endswith('>') else len(marker)-1);o,e=json.JSONDecoder().raw_decode(p[j:]);return p[:j]+json.dumps(newobj,ensure_ascii=False)+p[j+e:]
p=open(SRC+'painel.html',encoding='utf8').read()
store={"name":"La Doceria","logo":"fotos/logo.png","wa":"5519971004205","niche":"","demo":False,"cfg":{"open":True,"fee":0,"min":0,"eta":"30-45 min"},"coupons":[],"inbox":[],"orders":[],"panel":{"hide":[],"labels":{},"links":[],"style":"","cls":"pnl","button":True},"products":[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":True} for x in P]}
p=jrep(p,'id="mvp-store">',store)
p=jrep(p,'DEF={',{x['id']:x['o'] for x in P})
p=jrep(p,'NAMES={',{x['id']:x['n'] for x in P})
p=jrep(p,'OPT={',{x['id']:{"n":"","o":[]} for x in P})
p=p.replace('CID="Porto Velho - RO"','CID="Rio Claro - SP"').replace('PREMIO0="1 copo de açaí de 300 ml grátis"','PREMIO0="1 brinde da casa"')
for a_,b_ in [('#2e0e5c','#3a2014'),('#3b0f6b',BR),('#f6effd','#fbf3ee'),('#1f0d38','#2e1a12'),('#5c1ea0','#6b3a28'),('#5b21b6','#6b3a28'),('#6a2c9c','#6b3a28'),('#8b5cf6',PINK),('#f5b800',PINK),('#f5b400',PINK)]:p=p.replace(a_,b_)
p=p.replace('Açaí do Tubarão','La Doceria').replace('Painel Tubarão','Painel La Doceria').replace('Tubarão','La Doceria').replace('5569993906216','5519971004205').replace('tub','ldc')
import re as _re
print('restos painel:',[m.group(0) for m in _re.finditer(r'.{25}(?i:tub|porto velho|mamor).{25}',p)][:6])
open(OUT+'painel.html','w',encoding='utf8').write(p)
# redirects, sw, manifests
for d in ('adm','admin'):shutil.copy(SRC+d+'/index.html',OUT+d+'/index.html');
for d in ('adm','admin'):
    f=OUT+d+'/index.html';x=open(f,encoding='utf8').read().replace('Açaí do Tubarão','La Doceria');open(f,'w',encoding='utf8').write(x)
for f in ('sw.js','painel-sw.js','manifest.webmanifest','painel.webmanifest'):
    x=open(SRC+f,encoding='utf8').read()
    x=x.replace('tub-v17','ldc-v1').replace('o açaí mais viciante de Porto Velho! Garrafas de 300 ml em 7 sabores e combo 2 açaí com taxa grátis até 5 km. Entrega rápida, aberto das 13h30 às 20h30.','Confeitaria em Rio Claro: açaí, copo da felicidade, brownie, cones trufados e pão de mel. Entregamos em Rio Claro.')
    x=x.replace('Açaí do Tubarão','La Doceria').replace('Painel Tubarão','Painel La Doceria').replace('Tubarão','La Doceria').replace('#f6effd','#fbf3ee').replace('#3b0f6b',BR).replace('#2e0e5c','#3a2014').replace('tub','ldc')
    open(OUT+f,'w',encoding='utf8').write(x)
# push + banco
os.makedirs(R+'ladoceria/push',exist_ok=True)
for f in os.listdir(R+'acaidotubarao/push'):
    x=open(R+'acaidotubarao/push/'+f,encoding='utf8').read().replace('Açaí do Tubarão','La Doceria').replace('Tubarão','La Doceria').replace('tub','ldc')
    open(R+'ladoceria/push/'+f.replace('tub','ldc'),'w',encoding='utf8').write(x)
# manifest.json
import hashlib
fl=[]
base=R+'ladoceria/alterados/'
for root,_,fs in os.walk(base):
    for f in sorted(fs):
        fp=os.path.join(root,f);b=open(fp,'rb').read();sha=hashlib.sha1(b).hexdigest()
        fl.append({'file':os.path.relpath(fp,base),'sha':sha,'size':len(b)})
fl.sort(key=lambda x:x['file'])
json.dump({'name':'ladoceria','project':None,'files':fl},open(R+'ladoceria/manifest.json','w'),indent=1)
print('pacote ok',len(fl),'arquivos')
