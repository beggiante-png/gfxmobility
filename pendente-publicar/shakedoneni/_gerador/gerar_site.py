# Gera o pacote do site "Shake do Neni" (Terra de Areia-RS) a partir do pacote do Açaí na Garrafa (acaigarrafa). Rodar: python3 gerar_site.py
# Gera: site (alterados/), SQL do banco (prefixo sdn_), função de push (sdn-push) e manifest.json. Não publica nada.
import re,json,os,shutil,uuid,hashlib
from PIL import Image,ImageDraw,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
SRC=R+'acaigarrafa/';DST=R+'shakedoneni/';SS=SRC+'alterados/.vercel/output/static/';OUT=DST+'alterados/.vercel/output/static/'
NOME='Shake do Neni';WA='5551981685840';IG='shake_do_neni';PFX='sdn'
NS=uuid.UUID('6f1c1e0e-5b0a-4c1e-9a55-1a2b3c4d5e6f');uid=lambda k:str(uuid.uuid5(NS,'shakedoneni-'+k))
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
CT='Açaí tradicional'
ACOMP=['Morango','Banana','Uva','Kiwi','Stikadinho','Nutella','Creme de ninho','Creme de ovomaltine','Ovomaltine','Leite ninho','Leite condensado','Creme de Oreo',
 'Creme de bombom','Amendoim','Abacaxi','Granola','Bombom ouro branco','Creme de maracujá','Creme de morango','Creme de avelã','Paçoquinha','Bombom Sonho de Valsa','Chocoball','Calda de morango','Disquete']
def grupos():
    return [{'id':'ac','name':'Acompanhamentos (escolha 3, já incluídos)','min':3,'max':3,'choices':[{'id':'ac%d'%i,'name':n_,'price':0} for i,n_ in enumerate(ACOMP)]},
            {'id':'ex','name':'Acompanhamento a mais (+ R$ 3,00 cada)','min':0,'max':4,'choices':[{'id':'ex%d'%i,'name':n_,'price':3} for i,n_ in enumerate(ACOMP)]}]
PROD=[dict(k='tradicional-300',n='Açaí tradicional · 300 ml',p=18.0,c=CT,d='Açaí tradicional de 300 ml com 3 acompanhamentos à sua escolha. Acompanhamento a mais: R$ 3,00.',o=grupos(),av=True),
      dict(k='tradicional-500',n='Açaí tradicional · 500 ml',p=25.0,c=CT,d='Açaí tradicional de 500 ml com 3 acompanhamentos à sua escolha. Acompanhamento a mais: R$ 3,00.',o=grupos(),av=True)]
CG='Garrafinhas 310 ml';CA='Com Absolut (venda só para maiores de 18 anos)'
GF=[('nutella', 'Açaí com Nutella', 'com Nutella', (185, 1655, 445, 960)), ('ninho', 'Açaí com leite Ninho', 'com leite Ninho', (180, 1640, 480, 985)), ('ninho-ovomaltine', 'Açaí com leite Ninho e Ovomaltine', 'com leite Ninho e Ovomaltine', (250, 1605, 465, 945)), ('ovomaltine', 'Açaí com Ovomaltine', 'com Ovomaltine', (255, 1560, 495, 960)), ('morango', 'Açaí com morango', 'com morango', (220, 1610, 470, 945)), ('maracuja', 'Açaí com maracujá', 'com maracujá', (190, 1590, 545, 1035)), ('morango-absolut', 'Morango com Absolut', 'de morango com Absolut', (85, 1490, 470, 975)), ('acai-absolut', 'Açaí com Absolut', 'com Absolut', (205, 1640, 465, 945)), ('maracuja-absolut', 'Maracujá com Absolut', 'de maracujá com Absolut', (170, 1640, 465, 945))]
for k,n,d,_ in GF:
    alc='Absolut' in n
    PROD.append(dict(k='gf-'+k,n=n+' · 310 ml',p=17.0,c=CA if alc else CG,d=('Bebida alcoólica, venda proibida para menores de 18 anos. ' if alc else '')+'Garrafinha de 310 ml %s.'%d,o=[],av=True))
BOXGF={k:b for k,_,_,b in GF}
# fotos dos copos (300 ml menor, 500 ml maior): (arquivo, topo, base, esquerda, direita do copo, fração da altura do quadrado)
CUPS={'tradicional-300':('copo300',385,1540,345,1065,0.80),'tradicional-500':('copo500',170,1670,290,1140,0.96)}
def foto(chave,f):
    if chave in CUPS:
        import numpy as np
        arq,t,bt,l,r,fill=CUPS[chave];im=Image.open(H+'/fontes/%s.jpg'%arq).convert('RGB');W_,H_=im.size
        S=int((bt-t)/fill);cy=(t+bt)//2;top=cy-S//2;a=np.array(im)
        if top<0 or top+S>H_:
            pt=max(0,-top);pb=max(0,top+S-H_);a=np.pad(a,((pt,pb),(0,0),(0,0)),mode='reflect');top+=pt
        a=a[top:top+S]
        if S>W_:
            pad=(S-W_)//2;pr=S-W_-pad
            def pp(q,n):
                i=q%(2*n);return i if i<n else 2*n-1-i
            l-=25;r+=25
            Lp=np.stack([a[:,pp(q,l)] for q in range(pad,0,-1)],1);Rp=np.stack([a[:,W_-1-pp(q,W_-r)] for q in range(pr)],1);a=np.concatenate([Lp,a,Rp],1)
        else:
            x0=(l+r)//2-S//2;x0=max(0,min(W_-S,x0));a=a[:,x0:x0+S]
        n='p_%s.jpg'%chave;save(n,Image.fromarray(a).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n
    if chave.startswith('gf-'):
        import numpy as np
        k=chave[3:];t,bt,l,r=BOXGF[k];im=Image.open(H+'/fontes/gf_%s.jpg'%k).convert('RGB');W_,H_=im.size
        S=min(int((bt-t)/0.93),H_);cy=(t+bt)//2;y0=max(0,min(H_-S,cy-S//2));a=np.array(im.crop((0,y0,W_,y0+S)));pad=max(0,(S-W_)//2);pr=max(0,S-W_-pad)
        def pp(q,n):
            i=q%(2*n);return i if i<n else 2*n-1-i
        l-=25;r+=25
        if pad>0 or pr>0:
            Lp=np.stack([a[:,pp(q,l)] for q in range(pad,0,-1)],1);Rp=np.stack([a[:,W_-1-pp(q,W_-r)] for q in range(pr)],1);a=np.concatenate([Lp,a,Rp],1)
        n='p_%s.jpg'%chave;save(n,Image.fromarray(a).resize((900,900),Image.LANCZOS),90);return 'fotos/'+n
    # foto dos copos do cardápio, num quadrado com o fundo escuro do próprio cardápio nas sobras (sem desfoque)
    im=Image.open(H+'/fontes/copos.jpg').convert('RGB');S=max(im.size);bg=Image.new('RGB',(S,S),(14,8,10));bg.paste(im,((S-im.width)//2,(S-im.height)//2))
    n='p_copos.jpg';save(n,bg.resize((900,900),Image.LANCZOS),90);return 'fotos/'+n
P=[]
for x in PROD:
    P.append(dict(id=uid(x['k']),n=x['n'],p=float(x['p']),c=x['c'],img=foto(x['k'],None),d=x['d'],o=x['o'],av=True))
def slug(c):return 'cat-'+re.sub(r'[^a-z0-9]+','-',c.lower().replace('ç','c').replace('í','i').replace('é','e').replace('ã','a')).strip('-')
brl=lambda v:'R$ '+f'{v:.2f}'.replace('.',',')
cats=[];[cats.append(p['c']) for p in P if p['c'] not in cats]
# ---------- textos (valem para site, painel, manifests)
DESC='açaí tradicional de 300 ml e 500 ml com 3 acompanhamentos à sua escolha. Somente delivery em Terra de Areia - RS. Peça pelo site.'
HORA='Ter fechado · Seg e qua a sex 19h–22h30 · Sáb e dom 14h–22h30'
def textos(s):
    for a,b_ in [('Açaí na Garrafa: Açaí na Garrafa: ','Açaí na Garrafa: '),
      ('nosso sabor adoçando sua vida. Açaí gourmet na garrafa de 500 ml, gelado e cremoso. Peça pelo site, com delivery.',DESC),
      ('Delivery · Seg a sex 13h–23h, sáb e dom 13h–22h','Delivery · '+HORA),
      ('Seg a sex 13h–23h · Sáb e dom 13h–22h',HORA),
      ('Nosso sabor adoçando sua vida.','Referência em qualidade. Quem provou, aprovou!'),
      ('Açaí gourmet na garrafa de 500 ml, gelado e cremoso, com 7 sabores. Peça pelo site e receba rápido.','Açaí tradicional de 300 ml ou 500 ml, com 3 acompanhamentos à sua escolha. Monte o seu, peça pelo site e receba em casa em Terra de Areia.'),
      ('<h2>Açaí gourmet na garrafa</h2>','<h2>Monte o seu açaí do seu jeito</h2>'),
      ('<span>Loja delivery</span>','<span>Terra de Areia - RS · Somente delivery</span>'),('Loja delivery','Terra de Areia - RS · Somente delivery'),
      ('acai_na_garrafa088',IG),('5522992918827',WA),('fotos/t_natal2.jpg','fotos/topo.jpg'),
      ('1 garrafa de 500 ml grátis','1 açaí de 300 ml grátis')]:s=s.replace(a,b_)
    s=re.sub(r'<p>O Açaí na Garrafa é gourmet[^<]*</p>','<p>O Shake do Neni é referência em qualidade: açaí tradicional de 300 ml ou 500 ml, com 3 acompanhamentos à sua escolha e muitas opções para montar o seu. Somente delivery em Terra de Areia. Peça pelo site e receba em casa!</p>',s)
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
s=prefixo(textos(s));s=s.replace('sdn-v28','sdn-v1');s=s.replace('</style>','/*nome-longo*/.bt-brand span{white-space:normal!important;line-height:1.1;font-size:15px!important}/*topo-largo*/.bt-hero.solo .bt-bigpic{aspect-ratio:2288/1088!important}@media(min-width:761px){.bt-hero.solo .bt-bigpic{width:min(100%,1100px)!important;aspect-ratio:2288/1088!important}}</style>',1)

# ---------- confirmação de maioridade (18 anos) para os itens com Absolut
GATE_JS="""<style>.age-ov{position:fixed;inset:0;z-index:99999;background:#000000b8;display:flex;align-items:center;justify-content:center;padding:20px}.age-box{background:#1d0836;color:#f4ecfb;border:1px solid #ffffff2e;border-radius:22px;max-width:380px;width:100%;padding:28px 24px;text-align:center;box-shadow:0 30px 80px #000a;font-family:Inter,system-ui,-apple-system,Segoe UI,Roboto,sans-serif}.age-box h3{font-size:22px;margin:0 0 8px}.age-box p{opacity:.85;margin:0 0 22px;font-size:15px;line-height:1.4}.age-box .age-btns{display:flex;gap:10px}.age-box button{font-family:inherit;flex:1;padding:14px 10px;border-radius:99px;border:0;font-weight:800;font-size:16px;cursor:pointer}.age-box .age-yes{background:#f5b800;color:#2a0b49}.age-box .age-no{background:#ffffff1f;color:#f4ecfb}.age-box .age-msg{margin-top:14px;font-size:14px;color:#ffb4b4}</style>
<script>(function(){
var KEY='sdn-18';function ok(){try{return sessionStorage.getItem(KEY)==='1'}catch(e){return window.__sdn18===1}}
function setok(){try{sessionStorage.setItem(KEY,'1')}catch(e){window.__sdn18=1}}
function alc(el){var t=(el.getAttribute('data-name')||el.getAttribute('data-text')||'');if(!t){var c=el.closest('article[data-item]');t=c?(c.getAttribute('data-text')||''):''}return /absolut/i.test(t)}
var pend=null;
function ask(el){
 var ov=document.createElement('div');ov.className='age-ov';ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');
 ov.innerHTML='<div class="age-box"><h3>Bebida alcoólica</h3><p>Este item contém bebida alcoólica (Absolut). Você confirma ter 18 anos ou mais?</p><div class="age-btns"><button type="button" class="age-no">Não</button><button type="button" class="age-yes">Sim</button></div><div class="age-msg" hidden>A venda de bebida alcoólica é proibida para menores de 18 anos.</div></div>';
 document.body.appendChild(ov);
 ov.querySelector('.age-yes').onclick=function(){setok();ov.remove();pend=el;el.click();pend=null};
 ov.querySelector('.age-no').onclick=function(){ov.querySelector('.age-msg').hidden=false;setTimeout(function(){ov.remove()},1800)};
}
document.addEventListener('click',function(e){
 if(pend||ok())return;
 var el=e.target.closest&&e.target.closest('[data-add],article[data-item]');
 if(!el||!alc(el))return;
 if(e.target.closest('.age-ov'))return;
 e.preventDefault();e.stopPropagation();e.stopImmediatePropagation();ask(el);
},true);
})();</script>"""
k=s.rfind('</body>');s=s[:k]+GATE_JS+s[k:]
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
    x=open(OUT+f,encoding='utf8').read();x=prefixo(textos(x)).replace('sdn-v29','sdn-v1');open(OUT+f,'w',encoding='utf8').write(x)
# ---------- SQL e função de push (prefixo bgl)
def sql(src,dst):
    x=open(SRC+src,encoding='utf8').read();x=prefixo(x);x=x.replace('Açaí na Garrafa',NOME);os.makedirs(os.path.dirname(DST+dst),exist_ok=True);open(DST+dst,'w',encoding='utf8').write(x)
sql('banco_aplicado.sql','banco.sql');sql('banco_acesso_aplicado.sql','banco_acesso.sql');sql('banco_automacao.sql','banco_automacao.sql');sql('banco_automacao2.sql','banco_automacao2.sql')
sql('push/01-tabela-e-funcoes.sql','push/01-tabela-e-funcoes.sql');sql('push/02-gatilho.sql','push/02-gatilho.sql');sql('push/funcao-gar-push.ts','push/funcao-sdn-push.ts')
prods=[{"id":x['id'],"name":x['n'],"description":x['d'],"price":x['p'],"category":x['c'],"image":x['img'],"available":x['av']} for x in P]
open(DST+'banco_cardapio.sql','w',encoding='utf8').write("-- Shake do Neni (Terra de Areia-RS): cardápio inicial (açaí tradicional 300 ml e 500 ml com acompanhamentos). Pode rodar mais de uma vez (só preenche se ainda estiver vazio).\nupdate public.sdn_store set products = $j$%s$j$::jsonb, updated_at = now() where id and (products is null or jsonb_array_length(products) = 0);\n"%json.dumps(prods,ensure_ascii=False))
# ---------- manifest
base=DST+'alterados/';fl=[]
for root,_,fs in os.walk(base):
    for f in fs:
        fp=os.path.join(root,f);b_=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,base),'sha':hashlib.sha1(b_).hexdigest(),'size':len(b_)})
json.dump({'name':'shakedoneni','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(DST+'manifest.json','w'),indent=1)
print('ok',len(fl),'arquivos |',len(P),'produtos | categorias:',cats)
