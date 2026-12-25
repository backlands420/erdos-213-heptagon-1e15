# drive.py h listfile windowsfile : run brute on each window, compare with list restricted to the window
import sys,subprocess,random
h=sys.argv[1]; M=10**15
pairs=[tuple(map(int,l.split())) for l in open(sys.argv[2])]
for line in open(sys.argv[3]):
    lo,hi,tag=line.split(); lo=int(lo); hi=int(hi)
    exp=sorted(p for p in pairs if lo<=p[0]+p[1]<=hi)
    r=subprocess.run(['./brute','k%s.txt'%h,h,str(M),str(lo),str(hi)],capture_output=True,text=True)
    got=sorted(tuple(map(int,l.split())) for l in r.stdout.split('\n') if l)
    print(h,tag,lo,hi,'list',len(exp),'brute',len(got),'MATCH' if exp==got else 'MISMATCH',r.stderr.strip(),flush=True)
    if exp!=got: print('  diff',sorted(set(exp)^set(got))[:20],flush=True)
