from PIL import Image
U='/root/.claude/uploads/5af9b44e-af43-5b9c-9b27-00bd09e815f9/'
def op(n):return Image.open(U+n).convert('RGB')
def sq(im,cx,cy,r,name,size=700):
    c=im.crop((cx-r,cy-r,cx+r,cy+r)).resize((size,size),Image.LANCZOS);c.save('f/'+name+'.jpg',quality=88)
def box(im,b,name,w=900):
    c=im.crop(b);h=int(c.height*w/c.width);c.resize((w,h),Image.LANCZOS).save('f/'+name+'.jpg',quality=88)
lg=Image.open(U+'ac9aafeb-image.png').convert('RGB');sq(lg,642,1252,418,'logo',512)
ac=op('b56e95f0-image.jpg');box(ac,(970,100,1284,590),'acai_confete',700);box(ac,(0,215,310,590),'acai_banana',700);box(ac,(850,1215,1270,1450),'acai_garrafa',900)
cp=op('eaa621ba-image.jpg')
for i,(cx,cy) in enumerate([(180,695),(185,1038),(190,1388)]):sq(cp,cx,cy,150,f'copo{i+1}')
br=op('426ea5a8-image.jpg');sq(br,300,515,112,'brow0')
for i,(cx,cy,r) in enumerate([(270,745,88),(260,925,84),(265,1070,84),(260,1215,84),(260,1365,84),(255,1515,84),(255,1710,84)]):sq(br,cx,cy,r,f'brow{i+1}')
cn=op('c806a9bb-image.jpg')
for i,cy in enumerate([660,1030,1385,1690]):sq(cn,160,cy,155,f'cone{i+1}')
cs=op('5d3b247b-image.jpg')
for i,(cx,cy) in enumerate([(160,555),(160,910),(175,1255),(175,1655)]):sq(cs,cx,cy,155,f'casc{i+1}')
pm=op('38d9e104-image.jpg');box(pm,(0,450,770,1250),'pao_pacote',900);box(pm,(180,1060,920,1650),'pao_fatia',900)
