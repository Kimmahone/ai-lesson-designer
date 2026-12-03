from info import *
import json
data=[]
for i in nums:
 arr=list(rows(i));toc=[re.sub(r'\s+\d+$','',t).removeprefix('- ').replace('⋅','·') for a,b,t in arr[:100] if re.search(r' \d+$',t) and len(t)<45]
 if i==7:toc[:1]=['사회(지리)','사회(일반사회)']
 if i==10:toc[0]='기술·가정'
 if i==16:toc=toc[2:]
 toc=[p.replace('영어 Ⅱ','영어Ⅱ') for t in toc for p in t.split(', ')]
 keys=list(dict.fromkeys(key(c) for c,t in std(i)))
 assert len(keys)==len(toc),(i,len(keys),toc)
 mp=dict(zip(keys,toc))
 for a,b,t in arr:
  if t.startswith('12연몸02-04]'):t='['+t
  if b!=3 or not code(t):continue
  c,t=code(t).groups()
  eq={'n`':'n','n':'n','x':'x','y':'y','y=x':'y=x','times':'×','div':'÷','2 TIMES 2':'2×2','SMALLSUM':'∑','y= {ax+b} over {cx+d}':'y=(ax+b)/(cx+d)','y= sqrt {ax+b} +c':'y=√(ax+b)+c','y=` {k} over {x}':'y=k/x','y= sqrt {kx}':'y=√(kx)','y=x ^{n} `':'y=xⁿ','y=x^n':'y=xⁿ'}
  for old,new in eq.items():t=t.replace('{EQ:'+old+'}',new)
  assert '{EQ:' not in t and '§' not in t and t and '�' not in t
  s=mp[key(c)]
  data.append([i,s,c,re.sub(r'\s+',' ',t)])
 if i in (16,22):print(list(mp.items())[-10:])
print(collections.Counter(d[2].startswith('9') for d in data))
print('dup',[(c,n) for c,n in collections.Counter(d[2] for d in data).items() if n>1][:25])
open('secondary-2022.js','w').write('window.SECONDARY_2022=[\n'+',\n'.join(json.dumps(d,ensure_ascii=False,separators=(',',':')) for d in data)+'\n];\n')
