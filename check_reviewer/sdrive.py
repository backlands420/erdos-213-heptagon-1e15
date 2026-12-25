import sys,subprocess,random
h=sys.argv[1]; d=int(h); M=10**15; kmin=int(float(sys.argv[2])); npos=int(sys.argv[3]); nrnd=int(sys.argv[4])
random.seed(7)
K={}
for l in open('k%s.txt'%h):
    k,v=map(int,l.split()); K.setdefault(k,[]).append(v)
kv={v:k for k,vs in K.items() for v in vs}
byk={}
for l in open('/tmp/rev213/new%s.all'%h):
    a,b=map(int,l.split()); byk.setdefault(kv[abs(a-b)],set()).add((a,b))
pos=sorted({k for k,P in byk.items() if k>=kmin and any(a+b>2e11 for a,b in P)})
pos=random.sample(pos,min(npos,len(pos)))
rnd=random.sample([k for k in K if k>=kmin and k not in pos],nrnd)
for k in pos+rnd:
    r=subprocess.run(['./senum',h,str(M),str(k)],capture_output=True,text=True)
    P=set()
    for u in map(int,r.stdout.split()):
        for v in K[k]:
            if (u+v)&1: continue
            a,b=(u+v)//2,(u-v)//2
            if b<1 or a>M: continue
            P.add((a,b)); P.add((b,a))
    E=byk.get(k,set())
    print(h,'pos' if k in pos else 'rnd',k,'u-found',len(r.stdout.split()),'pairs',len(P),'list',len(E),'big',sum(a+b>2e11 for a,b in P),'MATCH' if P==E else 'MISMATCH',flush=True)
