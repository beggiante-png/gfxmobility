# Gera o pacote do site Company Transformation · Finanças. Rodar: python3 gerar.py
import os,re,json,shutil,hashlib
from PIL import Image,ImageDraw,ImageFont
H=os.path.dirname(os.path.abspath(__file__));R=os.path.abspath(H+'/../..')+'/'
OUT=R+'companyfinancas/alterados/'
if os.path.exists(OUT):shutil.rmtree(OUT)
os.makedirs(OUT+'img/l')
PORT=R+'companytransformation/alterados/img/'
# (pasta, nome exibido, logo opcional alternativa)
EXC={'painelrecanto','companytransformation','phducorte','companyfinancas'}
NOMES={'phducortebarber':'PH Du Corte Barber','phsucessadabarber':'PH Sucesso da Barber','cardapiorecantodolanche':'Recanto Do Lanche','acaidoetonnovo':'Açaí do Eton'}
ALT={'adonisbarbearia':'l_adonis.png','acai-da-jeanne':'l_jeanne.png','boecherdesbloqueios':'l_boecher.png','cardapiorecantodolanche':'l_recanto.png','madrepizzaria':'l_madre.png'}
sites=[]
def achar(d):
    a=R+d+'/alterados'
    for rel in ['.vercel/output/static/fotos/logo.png','img/logo.png','img/logo.jpg','.vercel/output/static/img/logo.jpg','.vercel/output/static/icone-192.png','img/icon-192.png','img/icon-512.png','img/apple-touch-icon.png']:
        if os.path.exists(a+'/'+rel):return a+'/'+rel
    return None
def titulo(d):
    a=R+d+'/alterados';c=[]
    for r,_,fs in os.walk(a):
        if 'index.html' in fs:c.append(os.path.join(r,'index.html'))
    if not c:return ''
    c.sort(key=len);s=open(c[0],encoding='utf8',errors='ignore').read(8000);m=re.search(r'<title>([^<]*)',s);t=(m.group(1).strip() if m else '')
    return re.split(r'\s[|·]\s',t)[0].strip()
for d in sorted(os.listdir(R)):
    if d in EXC or not os.path.isdir(R+d+'/alterados') or not os.path.exists(R+d+'/manifest.json'):continue
    n=NOMES.get(d) or titulo(d) or d
    p=(PORT+ALT[d]) if d in ALT and os.path.exists(PORT+ALT[d]) else achar(d)
    l=''
    if p:
        im=Image.open(p).convert('RGBA');bg=Image.new('RGBA',im.size,(255,255,255,255));bg.alpha_composite(im);im=bg.convert('RGB')
        w,h=im.size;s=min(w,h);im=im.crop(((w-s)//2,(h-s)//2,(w-s)//2+s,(h-s)//2+s)).resize((112,112),Image.LANCZOS)
        im.save(OUT+'img/l/%s.jpg'%d,quality=84,optimize=True);l='img/l/%s.jpg'%d
    sites.append({'k':d,'n':n,'l':l})
sites.sort(key=lambda x:x['n'].lower())
t=open(H+'/template.html',encoding='utf8').read()
t=t.replace('/*SITES*/[]/*FIM*/',json.dumps(sites,ensure_ascii=False))
open(OUT+'index.html','w',encoding='utf8').write(t)
# SQL dos contatos (Administration)
CONH={'sheikdapraia':('47 99741-8463','sheik.dapraia'),'demanda':('75 99230-0098','de.manda26'),'acaidotubarao':('69 99390-6216','acaidotubarao01'),'dualdrone':('','dualdrones')}
def q(x):return "'"+str(x).replace("'","''")+"'"
# WhatsApp e Instagram de cada site, lidos do próprio site (painel.html e index.html), para os que não estão em CONH
def _contato(d):
    w=i=''
    a=R+d+'/alterados/.vercel/output/static/'
    try:
        t=open(a+'painel.html',encoding='utf8',errors='ignore').read();m=re.search(r'id="mvp-store">\{.*?"wa": ?"(\d{12,13})"',t,re.S)
        if m:
            n=m.group(1);n=n[2:] if n.startswith('55') else n;w=(n[:2]+' '+n[2:7]+'-'+n[7:]) if len(n)==11 else (n[:2]+' '+n[2:6]+'-'+n[6:])
    except Exception:pass
    try:
        t=open(a+'index.html',encoding='utf8',errors='ignore').read(200000);m=re.search(r'instagram\.com/([A-Za-z0-9_.]+)',t)
        if m and m.group(1).lower() not in ('p','explore','accounts'):i=m.group(1)
    except Exception:pass
    return w,i
rows=[]
for s in sites:
    w,i=CONH.get(s['k']) or _contato(s['k']);rows.append("(%s,%s,%s,%s)"%(q(s['k']),q(s['n']),q(w) if w else 'null',q(i) if i else 'null'))
open(R+'companyfinancas/banco_contatos.sql','w',encoding='utf8').write('''-- Company Transformation · Finanças: aba Administration (contatos dos clientes). Só o dono acessa.
create table if not exists public.ctf_contatos (
  id bigserial primary key,
  site text unique,
  nome text not null,
  wa text, ig text, cd text, pn text,
  status text not null default 'pendente' check (status in ('pendente','contatado','aguardando','fechado')),
  obs text,
  upd timestamptz not null default now()
);
alter table public.ctf_contatos enable row level security;
drop policy if exists ctf_all on public.ctf_contatos;
create policy ctf_all on public.ctf_contatos for all to authenticated using (public.ctf_is_admin()) with check (public.ctf_is_admin());
revoke all on public.ctf_contatos from anon;
insert into public.ctf_contatos (site,nome,wa,ig) values
'''+',\n'.join(rows)+'''
on conflict (site) do update set wa=coalesce(public.ctf_contatos.wa,excluded.wa), ig=coalesce(public.ctf_contatos.ig,excluded.ig);
''')
# ícone
def icon(s):
    im=Image.new('RGB',(s,s),(10,11,15));d=ImageDraw.Draw(im);d.rounded_rectangle((s*.08,s*.08,s*.92,s*.92),s*.2,outline=(217,189,133),width=max(3,s//40))
    f=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Black.otf',int(s*.34));d.text((s/2,s*.46),'CT',font=f,fill=(217,189,133),anchor='mm')
    f2=ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-Bold.otf',int(s*.12));d.text((s/2,s*.72),'FINANÇAS',font=f2,fill=(243,241,234),anchor='mm');return im
icon(192).save(OUT+'img/icon-192.png');icon(512).save(OUT+'img/icon-512.png')
json.dump({'name':'Company Transformation · Finanças','short_name':'Finanças','start_url':'./','display':'standalone','background_color':'#0a0b0f','theme_color':'#0a0b0f','icons':[{'src':'img/icon-192.png','sizes':'192x192','type':'image/png'},{'src':'img/icon-512.png','sizes':'512x512','type':'image/png','purpose':'any maskable'}]},open(OUT+'manifest.webmanifest','w'),ensure_ascii=False)
fl=[]
for r,_,fs in os.walk(OUT):
    for f in fs:
        fp=os.path.join(r,f);b=open(fp,'rb').read();fl.append({'file':os.path.relpath(fp,OUT),'sha':hashlib.sha1(b).hexdigest(),'size':len(b)})
json.dump({'name':'companyfinancas','project':None,'files':sorted(fl,key=lambda x:x['file'])},open(R+'companyfinancas/manifest.json','w'),indent=1)
print(len(sites),'sites;',sum(1 for s in sites if not s['l']),'sem logo;',len(fl),'arquivos')
