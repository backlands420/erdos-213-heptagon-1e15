# pell.py h : for squarefree k (from k-map) with a small Nagell bound, find ALL u<=2M with u^2-k s^2=d^2 via
# class representatives (Nagell bound) and the fundamental unit of x^2-ky^2=1; compare resulting pairs with the list.
import sys
from math import isqrt
h=sys.argv[1]; d=int(h); M=10**15; U=2*M; BMAX=int(sys.argv[2]) if len(sys.argv)>2 else 3*10**6
K={}
for l in open('k%s.txt'%h):
    k,v=map(int,l.split()); K.setdefault(k,[]).append(v)
kv={v:k for k,vs in K.items() for v in vs}
L=[tuple(map(int,l.split())) for l in open('/tmp/rev213/new%s.all'%h)]
byk={}
for a,b in L: byk.setdefault(kv[abs(a-b)],set()).add((a,b))
def unit(k,ycap):  # fundamental solution of x^2-ky^2=1 by continued fraction (None if y1>ycap)
    a0=isqrt(k); m,dd,a=0,1,a0; p0,p1=1,a0; q0,q1=0,1
    while p1*p1-k*q1*q1!=1:
        if q1>ycap: return None
        m=dd*a-m; dd=(k-m*m)//dd; a=(a0+m)//dd
        p0,p1=p1,a*p1+p0; q0,q1=q1,a*q1+q0
    return p1,q1
tested=0; totpairs=0; bad=0; big=0
for k in sorted(K):
    if k==1: continue
    r=unit(k,4*isqrt(k)*(BMAX*BMAX//(d*d)+1)+10)
    if r is None: continue
    x1,y1=r
    B=isqrt(y1*y1*d*d//(2*(x1+1)))+1
    if B>BMAX: continue
    sols=set()
    for y in range(0,B+1):
        t=d*d+k*y*y; x=isqrt(t)
        if x*x!=t: continue
        for (X,Y) in ((x,y),(x,-y),(-x,y),(-x,-y)):
            for _ in range(200):
                if abs(X)>U and abs(X)>4*U*x1: break
                if abs(X)<=U and abs(X)>d: sols.add(abs(X))
                X,Y=X*x1+k*Y*y1, X*y1+Y*x1
    # verify each and build pairs
    P=set()
    for u in sols:
        assert (u*u-d*d)%k==0 and isqrt((u*u-d*d)//k)**2==(u*u-d*d)//k
        for v in K[k]:
            if (u+v)&1: continue
            a,b=(u+v)//2,(u-v)//2
            if b<1 or a>M: continue
            P.add((a,b)); P.add((b,a))
    tested+=1; totpairs+=len(P); big+=sum(1 for a,b in P if a+b>2*10**11)
    if P!=byk.get(k,set()):
        bad+=1; print('MISMATCH k',k,sorted(P^byk.get(k,set()))[:10])
    if tested%200==0: print('..',tested,k,flush=True)
print(h,'k tested',tested,'pairs',totpairs,'pairs with u>2e11',big,'mismatches',bad)
