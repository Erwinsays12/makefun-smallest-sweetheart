import json,re,glob
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'safe','angry':'vent','excited':'hype','lonely':'visit','bored':'game'}
W=re.compile(r'[^\W_]+').findall
f=glob.glob('/input/*.in')[0]
n,m,h,g=json.loads(open(f,'rb').read()).values()
s={w.lower()for w in W(g)if len(w)>2}
N=[w for w in W(g)if w[0].isupper()]
R=[]
for t in h:
 if t[0]=='u':
  l=W(t[6:])
  if {w.lower()for w in l if len(w)>2}&s:R+=[w for w in l if w[0].isupper()and w not in R]
r=n+', '+M[m]+' '+' '.join(R)+', dear!'
e=[' '.join(N)]*bool(N)
open('/output/'+f[7:-3]+'.out','w').write(json.dumps({'reply':r,'remember':e})+'\n')
