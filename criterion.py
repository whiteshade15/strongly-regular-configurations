# Closed criterion (PROOF.md, Theorem 2) for conference-type parameters
#   v = 2k(k-1)+1 prime, t = k(k-1)/2, point graph = a conference graph on v vertices.
# For every odd prime p with v_p(t) odd:
#   p | k   : need  Legendre(u(-1) / p) = Legendre(-1/p)^(t+1)
#   p | k-1 : need  Legendre(u(+1) / p) = Legendre(-1/p)^t
# where u = (a + b*sqrt(v))/2 is a unit of norm -1 with a,b > 0 and u(s) = (a + b*s)/2 mod p.
# Output: for each k, EXCLUDED (with the failing primes) or "passes".
# Usage: python3 criterion.py 23     (expected output: expected-criterion.txt)
import sys
from math import isqrt
def isprime(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
def unit(v):
    b=1
    while True:
        a2=v*b*b-4; a=isqrt(a2)
        if a*a==a2: return a,b
        b+=1
def leg(x,p):
    x%=p
    assert x!=0
    return 1 if pow(x,(p-1)//2,p)==1 else -1
def vp(n,p):
    c=0
    while n%p==0: n//=p; c+=1
    return c
def verdict(k):
    v=2*k*(k-1)+1; t=k*(k-1)//2
    a,b=unit(v); assert a*a-v*b*b==-4
    bad=[]
    p=3; n=t
    ps=[q for q in range(3,t+1,2) if t%q==0 and isprime(q)]
    for p in ps:
        if vp(t,p)%2==0: continue
        inv2=pow(2,-1,p)
        if k%p==0:
            lhs=leg((a-b)*inv2,p); rhs=leg(-1,p)**(t+1)
        else:
            assert (k-1)%p==0
            lhs=leg((a+b)*inv2,p); rhs=leg(-1,p)**t
        if lhs!=rhs: bad.append(p)
    return v,t,(a,b),bad
if __name__=='__main__':
    K=int(sys.argv[1]) if len(sys.argv)>1 else 60
    for k in range(2,K+1):
        v=2*k*(k-1)+1
        if not isprime(v): continue
        v,t,u,bad=verdict(k)
        print('k=%d v=%d t=%d : %s'%(k,v,t,('EXCLUDED (p = %s)'%','.join(map(str,bad))) if bad else 'passes'))
