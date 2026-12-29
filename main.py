import os,sys
s=open('input.txt').read() if os.path.exists('input.txt') else sys.stdin.read()
def ok(l):
 st=[];m={')':'(',']':'[','}':'{'}
 for c in l:
  if c in '([{':st.append(c)
  elif c in m and (not st or st.pop()!=m[c]):return 'false'
 return 'true' if not st else 'false'
o='\n'.join(map(ok,s.splitlines()))
if os.path.exists('input.txt'):open('output.txt','w').write(o+'\n' if o else '')
print(o)
