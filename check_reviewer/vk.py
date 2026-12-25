# k(v) = squarefree core of C*(d-v)*(d+v), 0<=v<d ; output "k v" lines
import sys
d=int(sys.argv[1]); C=int(sys.argv[2]); N=2*d+1
spf=list(range(N+1))
for p in range(2,int(N**.5)+1):
    if spf[p]==p:
        for q in range(p*p,N+1,p):
            if spf[q]==q: spf[q]=p
def fac(n,e):
    while n>1:
        p=spf[n] if n<=N else None
        if p is None:
            p=2
            while n%p: p+=1
        n//=p; e[p]=e.get(p,0)^1
for v in range(d):
    e={}; fac(C,e); fac(d-v,e); fac(d+v,e)
    k=1
    for p,o in e.items():
        if o: k*=p
    print(k,v)
