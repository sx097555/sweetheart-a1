import sys,json,re,glob
W=re.findall
w=lambda s:W(r'[^\W_]+',s)
n=lambda s:[x for x in w(s)if x[0].isupper()and x!='I']
a=sys.argv[1:]
p=a[0]if a else glob.glob('/input/*.in')[0]
o=a[1]if len(a)>1 else '/output/'+p[7:-3]+'.out'
d=json.load(open(p))
m=d['message'];M=d['mood'];N=d['name']
u=[x[6:]for x in d['history']if x[:6]=='user: ']
c=[x[11:]for x in d['history']if x[:11]=='companion: ']
g={x.lower()for x in w(m)if len(x)>2}
b=[x for x in u if any(len(y)>2 and y.lower()in g for y in w(x))]
r=[]
for x in b:
 for y in n(x):
  if y not in r:r.append(y)
s=', '.join(r)or 'this'
v={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}[M]
A=f'{N}, {v}! I remember {s}.'
B=f'I remember {s}, {N}, {v}!'
L=' '.join(y.lower()for y in w(c[-1]))if c else''
q=A if ' '.join(y.lower()for y in w(A))!=L else B
e=[]
for y in n(m):
 if y not in e:e.append(y)
open(o,'w',encoding='utf-8').write(json.dumps({'reply':q,'remember':['met '+y for y in e]},ensure_ascii=False)+'\n')
