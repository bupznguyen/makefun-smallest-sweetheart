import json,os,re
f=sorted(x for x in os.listdir('/input')if x.endswith('.in'))[0]
d=json.load(open('/input/'+f))
n=d['name'];m=d['mood'];h=d['history'];s=d['message']
w=lambda t:re.findall(r'[^\W_]+',t)
N=lambda t:[x for x in w(t)if x[0].isupper()and x!='I']
M={x.lower() for x in w(s)if len(x)>2}
R=[]
for l in h:
 if l[:6]=='user: ':
  t=l[6:]
  if any(x.lower() in M for x in w(t)if len(x)>2):
   for x in N(t):
    if x not in R:R.append(x)
G={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}
r=n+', '+G[m]+'!'
if R:r+=' I remember '+' and '.join(R)+'.'
C=[l[11:]for l in h if l[:11]=='companion: ']
if C and[x.lower()for x in w(r)]==[x.lower()for x in w(C[-1])]:r+=' again'
e=[]
for x in N(s):
 if x not in e:e.append('mentioned '+x)
open('/output/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':r,'remember':e},ensure_ascii=False)+'\n')
