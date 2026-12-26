# Gera o pacote do site "Açaí na Garrafa" (Feira Grande-AL) a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo vmb_), função de push (vmb-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'vmbrownies/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='VM Açaí + Brownies';WA='5524998324675';IG='acaidegarrafa.delivery';PFX='vmb'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'vmbrownies-'+k))
# ---------- limpa e copia a base (sem o gerador e sem SQL específico do outro site)
if os.path.exists(DST+'alterados'):shutil.rmtree(DST+'alterados')
shutil.copytree(SRC+'alterados',DST+'alterados')
if os.path.exists(DST+'push'):shutil.rmtree(DST+'push')
os.makedirs(DST+'push')
for f in os.listdir(OUT+'fotos'):os.remove(OUT+'fotos/'+f)
BG=(24,14,9)
def save(n,im,q=88):im.convert('RGB').save(OUT+'fotos/'+n,quality=q,optimize=True)
# ---------- logo (foto de perfil redonda) e ícones
L0=Image.open(H+'/fontes/logo.jpg').convert('RGB')
lg=L0.convert('RGBA');m=Image.new('L',lg.size,0);ImageDraw.Draw(m).ellipse((0,0,lg.width-1,lg.height-1),fill=255);lg.putalpha(m)
lg.resize((512,512),Image.LANCZOS).save(OUT+'fotos/logo.png')
def icon(s,pad):
    c=Image.new('RGB',(s,s),(40,24,14));t=s-2*pad;x=lg.resize((t,t),Image.LANCZOS);c.paste(x,(pad,pad),x);return c
icon(192,8).save(OUT+'icone-192.png');icon(512,20).save(OUT+'icone-512.png');icon(512,80).save(OUT+'icone-maskable-512.png')
_l=Image.new('RGB',(700,700),BG);_x=lg.resize((620,620),Image.LANCZOS);_l.paste(_x,(40,40),_x)
_h=Image.new('RGB',(1000,1000),BG);_y=lg.resize((900,900),Image.LANCZOS);_h.paste(_y,(50,50),_y);save('hero.jpg',_h,86);save('sobre.jpg',_l.resize((1000,1000)),84);save('p_logo.jpg',_l,86)
# banner do topo (degradê roxo com o logo)
B=Image.new('RGB',(1600,900));d=ImageDraw.Draw(B)
for y in range(900):k=y/900;d.line((0,y,1600,y),fill=(int(78-46*k),int(46-28*k),int(26-16*k)))
ov=Image.new('RGBA',(1600,900),(0,0,0,0));o=ImageDraw.Draw(ov)
for i in range(-3,9):o.polygon([(i*260,0),(i*260+90,0),(i*260+990,900),(i*260+900,900)],fill=(255,255,255,12))
B=Image.alpha_composite(B.convert('RGBA'),ov);big=lg.resize((780,780),Image.LANCZOS);sh=Image.new('RGBA',(900,900),(0,0,0,0));ImageDraw.Draw(sh).ellipse((60,90,840,870),fill=(0,0,0,120));B.alpha_composite(sh.filter(ImageFilter.GaussianBlur(24)),(350,0));B.alpha_composite(big,(410,60));B.convert('RGB').save(OUT+'fotos/banner.jpg',quality=86,optimize=True)
Image.open(H+'/fontes/topo.jpg').convert('RGB').resize((1800,1013),Image.LANCZOS).save(OUT+'fotos/topo.jpg',quality=86,optimize=True)
# ---------- cardápio
# cardápio: por enquanto paçoca e mousse de morango com Nutella (R$ 15,00 cada); os outros sabores entram quando o dono mandar
CB='Brownies';CC='Copos e potes de brownie'
SABC=['Ovomaltine','Ninho com Nutella','Doce de leite']
def g_sabor():return [{'id':'sb','name':'Escolha o sabor','min':1,'max':1,'choices':[{'id':'sb%d'%i,'name':n_,'price':0} for i,n_ in enumerate(SABC)]}]
CA='Açaí de garrafa 300 ml'
ACAI=[('natural','Açaí Natural','Açaí batido com leite integral, leite condensado e leite em pó.'),('zero-lactose','Açaí Zero Lactose','Açaí batido com guaraná.'),
 ('pacoca','Açaí de Paçoca','Açaí batido com leite integral, leite condensado, leite em pó e paçoca cremosa.'),('nutella','Açaí de Nutella','Açaí batido com leite integral, Nutella e leite em pó.'),
 ('ovomaltine','Açaí Ovomaltine','Açaí batido com leite integral e leite em pó, com delicioso Ovomaltine.')]
PROD=[dict(k='acai-'+k,n=n+' · 300 ml',p=18.0,c=CA,d='Açaí de garrafa de 300 ml, gelado, cremoso e cheio de sabor. '+d,o=[],av=True) for k,n,d in ACAI]+[dict(k='brownie-tradicional',n='Brownie Tradicional',p=3.0,c=CB,d='O clássico que todo mundo ama! Crocante por fora, macio e úmido por dentro.',o=[],av=True),
 dict(k='brownie-doce',n='Brownie de Doce de Leite',p=12.0,c=CB,d='Massa de brownie de chocolate com recheio cremoso de doce de leite.',o=[],av=True),
 dict(k='brownie-nutella',n='Brownie de Nutella',p=12.0,c=CB,d='Massa de brownie de chocolate com recheio de Nutella e cobertura cremosa.',o=[],av=True),
 dict(k='copo-380',n='Copo da Felicidade · 380 ml',p=20.0,c=CC,d='Copo de 380 ml com camadas generosas de brownie e cremes irresistíveis. Escolha o sabor.',o=g_sabor(),av=True),
 dict(k='pote-300',n='Pote de bolo de brownie · 300 ml',p=15.0,c=CC,d='Pote de 300 ml com camadas generosas de brownie e cremes irresistíveis. Escolha o sabor.',o=g_sabor(),av=True),
 dict(k='pote-250',n='Pote de bolo de brownie · 250 ml',p=12.0,c=CC,d='Pote de 250 ml com camadas generosas de brownie e cremes irresistíveis. Escolha o sabor.',o=g_sabor(),av=True)]
# fotos do dono: recorte quadrado com o produto inteiro (arquivo, caixa de recorte)
FT={'brownie-tradicional':('brownie_tradicional',None),'brownie-doce':('brownie_doce',None),'brownie-nutella':('brownie_nutella',None),
 'copo-380':('copo_380',(0,150,1070,1220)),'pote-300':('copo_300',(0,230,1196,1426)),'pote-250':('pote_250',(0,160,814,974))}
def foto(chave,f):
    if chave=='acai-natural':   # foto do açaí natural enviada pelo dono (4:5): quadrado com a garrafa inteira
        im=Image.open(H+'/fontes/acai_natural.jpg').convert('RGB');W_,H_=im.size
        n_='p_acai-natural-2.jpg';save(n_,im.crop((0,H_-W_-60,W_,H_-60)).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    if chave in ('acai-zero-lactose','acai-pacoca','acai-nutella','acai-ovomaltine'):   # fotos do dono (4:5): quadrado com a garrafa inteira
        arq,y0={'acai-zero-lactose':('acai_zero',250),'acai-pacoca':('acai_pacoca',246),'acai-nutella':('acai_nutella',208),'acai-ovomaltine':('acai_ovomaltine',203)}[chave];im=Image.open(H+'/fontes/%s.jpg'%arq).convert('RGB');W_=im.width
        n_='p_%s-2.jpg'%chave;save(n_,im.crop((0,y0,W_,y0+W_)).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    if chave.startswith('acai-'):   # garrafa do cartaz do açaí, no quadrado com o fundo roxo do próprio cartaz
        g=Image.open(H+'/fontes/garrafa_acai.jpg').convert('RGB');S=max(g.size);bgc=g.getpixel((4,g.height-4))
        can=Image.new('RGB',(S,S),bgc);can.paste(g,((S-g.width)//2,(S-g.height)//2))
        n_='p_%s.jpg'%chave;save(n_,can.resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    arq,box=FT[chave];im=Image.open(H+'/fontes/%s.jpg'%arq).convert('RGB');W_,H_=im.size
    cr=im.crop(box) if box else im.crop((0,H_-W_,W_,H_))
    n_='p_%s.jpg'%chave;save(n_,cr.resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
# ---------- cardápio oficial enviado pelo dono (substitui o anterior)
CF='Brownie tamanho família · 2 L';CP2='Brownie gourmet no pote · 200 ml';CA2='Açaí gourmet na garrafa · 300 ml'
SF=['Ninho com Nutella','Doce de Leite','Chocolate ao Leite','Bombom Serenata','Bombom Sonho de Valsa']
PROD=[dict(k='familia-2l',n='Brownie Gourmet Tamanho Família · 2 L',p=150.0,c=CF,d='Agora a felicidade vem em tamanho família! 2 litros de brownie, camadas generosas de recheio cremoso e cobertura deliciosa. Ideal para aniversários, festas, confraternizações e reuniões em família. Produto disponível mediante encomenda.',
  o=[{'id':'sf','name':'Escolha o sabor','min':1,'max':1,'choices':[{'id':'sf%d'%i,'name':n_,'price':0} for i,n_ in enumerate(SF)]}],av=True)]
for k,n,d in (('pote-sonho','Brownie de Sonho de Valsa com Nutella','Brownie de chocolate, recheio cremoso, Nutella e o sabor irresistível do bombom Sonho de Valsa. Perfeito para os apaixonados por chocolate.'),
 ('pote-ouro','Brownie de Ouro Branco com Nutella','Camadas de brownie de chocolate, recheio cremoso, Nutella e todo o sabor do bombom Ouro Branco. Equilibrado e irresistível.'),
 ('pote-leite','Brownie de Chocolate ao Leite','Brownie de chocolate com um delicioso recheio cremoso de chocolate ao leite. Uma sobremesa clássica, intensa e perfeita para adoçar o seu dia.'),
 ('pote-doce','Brownie de Doce de Leite','Camadas de brownie de chocolate intercaladas com recheio cremoso de doce de leite: sabores marcantes e textura irresistível.'),
 ('pote-ninho','Brownie de Ninho com Nutella','Brownie de chocolate, creme de Leite Ninho e a irresistível Nutella. Cremoso e saboroso a cada colherada.'),
 ('pote-serenata','Brownie de Bombom Serenata com Nutella','Camadas de brownie de chocolate com recheio cremoso, Nutella e o sabor do bombom Serenata de Amor.')):
    PROD.append(dict(k=k,n=n+' · 200 ml',p=10.0,c=CP2,d=d,o=[],av=True))
for k,n,d in (('acai-ninho-nutella','Açaí de Ninho com Nutella','Açaí cremoso batido com leite integral e leite em pó, com Leite Ninho e Nutella. Refrescante, cremoso e irresistível.'),
 ('acai-ovomaltine','Açaí de Ovomaltine','Açaí batido com leite integral, leite em pó e Ovomaltine: cremosidade e sabor maltado com chocolate.'),
 ('acai-pacoca','Açaí de Paçoca','Açaí cremoso batido com leite integral, leite condensado, leite em pó e paçoca cremosa.'),
 ('acai-natural','Açaí Natural Tradicional','Açaí batido com leite integral, leite condensado e leite em pó. Clássico, refrescante e cremoso.'),
 ('acai-zero-lactose','Açaí Zero Lactose','Açaí batido com guaraná, sem adição de leite ou derivados lácteos no preparo.')):
    PROD.append(dict(k=k,n=n+' · 300 ml',p=12.0,c=CA2,d=d,o=[],av=True))
_foto_antiga=foto
_ALIAS={'pote-doce':'pote-250','pote-sonho':'pote-300','pote-ouro':'pote-300','pote-leite':'pote-300','pote-ninho':'pote-300','pote-serenata':'pote-300'}
def foto(chave,f):
    if chave=='familia-2l':   # foto do pote de 2 L enviada pelo dono (4:5): quadrado com o pote inteiro
        im=Image.open(H+'/fontes/familia_2l.jpg').convert('RGB');W_,H_=im.size
        n_='p_familia-2l.jpg';save(n_,im.crop((0,160,W_,160+W_)).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    if chave=='acai-ninho-nutella':   # foto do açaí de Ninho com Nutella enviada pelo dono (4:5): quadrado com a garrafa inteira
        im=Image.open(H+'/fontes/acai_ninho.jpg').convert('RGB');W_=im.width
        n_='p_acai-ninho-nutella-2.jpg';save(n_,im.crop((0,206,W_,206+W_)).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n_
    return _foto_antiga(_ALIAS.get(chave,chave),f)
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=x['av']))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='brownie gourmet no pote, brownie tamanho família e açaí gourmet na garrafa, feitos com amor em cada pedaço. Angra dos Reis - RJ. Produtos sob encomenda. Peça pelo site.'
HORA='Sob encomenda'
def tema(s):
    for a,b_ in [('Bateu vontade de um açaí?','Bateu vontade de um doce?'),('#4a0d63 0,#22073a 55%,#18032a 100%) fixed,#22073a','#3a2214 0,#1a0f0a 55%,#120a06 100%) fixed,#1a0f0a'),('--primary:#5b1a9c;--secondary:#f5b800;--bg:#22073a;--text:#f4ecfb;--surface:#35104f;','--primary:#7a4a1e;--secondary:#d4a85a;--bg:#1a0f0a;--text:#f7ece0;--surface:#2b1912;'),(':root{--primary:#5b1a9c;--secondary:#f5b800;--bg:#22073a;--text:#f4ecfb;--surface:#35104f;',':root{--primary:#7a4a1e;--secondary:#d4a85a;--bg:#1a0f0a;--text:#f7ece0;--surface:#2b1912;'),('#4b1583,#1d0836','#8a5524,#3a1f0d'),('theme-color" content="#f6effd"','theme-color" content="#1a0f0a"'),
      # painel: tema claro (marrom e dourado sobre creme), como nos outros painéis
      (':root{--primary:#3b0f6b;--secondary:#f5b800;--bg:#f6effd;--text:#1f0d38;--surface:#ffffff;',':root{--primary:#6b3f1d;--secondary:#d4a85a;--bg:#f7efe6;--text:#2a1710;--surface:#ffffff;'),
      ('theme-color" content="#2e0e5c"','theme-color" content="#4a2a14"')]:s=s.replace(a,b_)
    return s
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Entregas · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Feito com amor em cada pedaço'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Brownies gourmet no pote, brownie tamanho família e açaí gourmet na garrafa. Consulte a disponibilidade e os prazos e faça a sua encomenda pelo site.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Feito com amor em cada pedaço</h2>'),
      ('<span>Loja delivery</span>','<span>Angra dos Reis - RJ · Sob encomenda</span>'),('Loja delivery','Angra dos Reis - RJ · Sob encomenda'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo.jpg'),
      ('1 garrafa de 500 ml grátis','1 brownie grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>A VM Açaí + Brownies faz brownies gourmet no pote de 200 ml, em seis sabores, o brownie tamanho família de 2 litros e o açaí gourmet na garrafa de 300 ml, em cinco sabores. Ideal para aniversários, festas, confraternizações e momentos especiais. Produtos feitos sob encomenda, em Angra dos Reis, no Rio de Janeiro. Consulte a disponibilidade e os prazos e peça pelo site. Feito com amor em cada pedaço!</p>',s)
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
s=prefixo(textos(s));s=s.replace('vmb-v28','vmb-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2048/1152!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2048/1152!important}}</style>',1)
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
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('vmb-v29','vmb-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-vmb-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Açaí na Garrafinha (Feira Grande-AL): cardápio inicial (creme de paçoca e mousse de morango com Nutella). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.vmb_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'vmbrownies','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
