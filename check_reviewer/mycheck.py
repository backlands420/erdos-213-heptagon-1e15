# mycheck.py hepta.json pairs.txt M : pure-integer test via 4d^2|PQ|^2 = (E_P-E_Q)^2 + T_P + T_Q - 2 s sqrt(T_P T_Q),
# E = |PA|^2-|PB|^2, T = 16 area(PAB)^2 = (u^2-d^2)(d^2-v^2). Both sides of AB for P. No rationals, no check.py code.
import sys,json
from math import isqrt
from collections import Counter
D=json.load(open(sys.argv[1]))['distance_matrix']; M=int(sys.argv[3]); n=len(D); d=D[0][1]; dd4=4*d*d
def ET(a,b):
    u,v=a+b,abs(a-b); return a*a-b*b,(u*u-d*d)*(d*d-v*v)
def sq(x):
    if x<0: return None
    r=isqrt(x); return r if r*r==x else None
V=[ET(D[0][j],D[1][j]) for j in range(n)]
sg={2:1}
for j in range(3,n):
    R=sq(V[2][1]*V[j][1]); assert R is not None
    ok=[s for s in (1,-1) if (V[2][0]-V[j][0])**2+V[2][1]+V[j][1]-2*s*R==dd4*D[2][j]**2]; assert len(ok)==1; sg[j]=ok[0]
for i in range(2,n):
    for j in range(2,n):
        if i!=j: R=sq(V[i][1]*V[j][1]); assert (V[i][0]-V[j][0])**2+V[i][1]+V[j][1]-2*sg[i]*sg[j]*R==dd4*D[i][j]**2
Hall=Counter(); Hbig=Counter(); HM=Counter(); full=0; best=[]; nb=0
L=int(sys.argv[4]) if len(sys.argv)>4 else 10**11
for line in open(sys.argv[2]):
    a,b=map(int,line.split()); E,T=ET(a,b); assert T>0 and 1<=a<=M and 1<=b<=M
    for s in (1,-1):
        c=2; cM=2
        for j in range(2,n):
            R=sq(T*V[j][1])
            if R is None: continue
            num=(E-V[j][0])**2+T+V[j][1]-2*s*sg[j]*R
            if num%dd4: continue
            r=sq(num//dd4)
            if r is None or r<1: continue
            c+=1; cM+= (r<=M)
        Hall[c]+=1; HM[cM]+=1
        if max(a,b)>L: Hbig[c]+=1
        if c==n: full+=1; print('FULL',a,b,s)
        if c>=6: best.append((a,b,s))
print('points',sum(Hall.values()),'hist(no bound)',sorted(Hall.items()),'hist(r<=M)',sorted(HM.items()),'max(a,b)>%d'%L,sorted(Hbig.items()),'full',full)
print('>=6:',best)
