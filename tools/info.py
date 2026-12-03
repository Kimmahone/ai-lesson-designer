import re,collections
nums=[*range(5,15),*range(16,23)]
def rows(n):
 for l in open(str(n)+'.hwp.txt'):
  a,b,t=l.rstrip().split('\t',2);yield int(a),int(b),t
def code(t):return re.match(r'^\[((?:9|1[012])[^\]]+)\]\s*(.*)',t)
if __name__=='__main__':
 for i in nums:
  print(i,collections.Counter((a,b) for a,b,t in rows(i) if code(t)))
def key(c):return re.sub(r'-?\d\d-\d\d$','',c)
def std(i):
 for a,b,t in rows(i):
  m=code(t)
  if b==3 and m:yield m.groups()
