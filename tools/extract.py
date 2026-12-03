import olefile,zlib,struct,re,glob
def txt(buf):
 i=0;out=[]
 while i<len(buf):
  c=int.from_bytes(buf[i:i+2],'little')
  if c in [1,2,3,4,5,6,7,8,9,11,12,14,15,16,17,18,19,20,21,22,23]:
   if c==9:out.append(' ')
   if c==11 and buf[i+2:i+6]==b'deqe':out.append('§')
   i+=16;continue
  if c>=32:out.append(chr(c))
  elif c in [10,30,31]:out.append(' ')
  i+=2
 return ''.join(out).strip()
for file in glob.glob('*.hwp'):
 f=olefile.OleFileIO(file);rows=[]
 for section in sorted([p for p in f.listdir() if p[0]=='BodyText'],key=lambda p:int(p[1][7:])):
  b=zlib.decompress(f.openstream(section).read(),-15);i=0
  while i<len(b):
   v=int.from_bytes(b[i:i+4],'little');i+=4;n=v>>20
   if n==4095:n=int.from_bytes(b[i:i+4],'little');i+=4
   data=b[i:i+n];i+=n
   if v%1024==66:style=data[10]
   if v%1024==67:
    t=txt(data)
    if t:rows.append(f'{style}\t{(v>>10)&1023}\t'+t)
   if v%1024==88:
    le=int.from_bytes(data[4:6],'little');s=data[6:6+2*le].decode('utf-16le',errors='replace')
    if rows and '§' in rows[-1]:rows[-1]=rows[-1].replace('§','{EQ:'+' '.join(s.split())+'}',1)
 open(file+'.txt','w',errors='replace').write('\n'.join(rows))
