import glob, re
f=glob.glob('/input/*')[0]
for g in re.split(r'[\d ]+\n',open(f).read())[2:]:
    c=g.find('\n')+1
    g+='#'*c
    s=v={g.find('S')}
    e=g.find('E')
    d=0
    while s and e not in s:
        d+=1
        v,s=s,{p+q for p in s for q in (-1, 1, -c, c) if g[p+q]>'#'}-v
    print(d if s else -1, file=open('/output' + f[6:-2] + 'out', 'a'))