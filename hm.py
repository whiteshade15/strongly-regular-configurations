# Tests whether M = kI + A is rationally congruent to the identity form (Hasse-Minkowski), exact arithmetic.
# Used by paley.py.
from fractions import Fraction as Fr
from itertools import combinations, product
import sys
def vp(n,p):
    n=abs(n); c=0
    while n%p==0: n//=p; c+=1
    return c,n
def hilbert(a,b,p):
    # a,b nonzero Fractions; p prime or -1 for infinity
    if p==-1: return -1 if (a<0 and b<0) else 1
    def dec(x):
        e1,u1=vp(x.numerator,p); e2,u2=vp(x.denominator,p)
        return e1-e2, (u1*pow(u2,-1,p**3 if p==2 else p))% (8 if p==2 else p) if True else None, (1 if x>0 else -1)
    def unit(x):
        e1,u1=vp(x.numerator,p); e2,u2=vp(x.denominator,p)
        m=8 if p==2 else p
        s=1 if x>0 else -1
        return e1-e2, (s*u1*pow(u2,-1,m))%m
    al,u=unit(a); be,w=unit(b)
    if p==2:
        e=lambda x:((x-1)//2)%2
        o=lambda x:((x*x-1)//8)%2
        t=(e(u)*e(w)+al*o(w)+be*o(u))%2
        return -1 if t else 1
    leg=lambda x: 1 if pow(x,(p-1)//2,p)==1 else -1
    r=1
    if (al%2) and (be%2) and ((p-1)//2)%2: r=-r
    if be%2: r*=leg(u)
    if al%2: r*=leg(w)
    return r
def diagonalize(M):
    n=len(M); M=[[Fr(x) for x in r] for r in M]; d=[]
    for i in range(n):
        # find pivot
        if M[i][i]==0:
            ok=False
            for j in range(i+1,n):
                if M[j][j]!=0:
                    M[i],M[j]=M[j],M[i]
                    for r in M: r[i],r[j]=r[j],r[i]
                    ok=True;break
            if not ok:
                for j in range(i+1,n):
                    if M[i][j]!=0:
                        for c in range(n): M[i][c]+=M[j][c]
                        for r in range(n): M[r][i]+=M[r][j]
                        ok=True;break
            if not ok: raise Exception('degenerate')
        piv=M[i][i]; d.append(piv)
        for j in range(i+1,n):
            if M[j][i]!=0:
                f=M[j][i]/piv
                for c in range(i,n): M[j][c]-=f*M[i][c]
        for j in range(i+1,n):
            for c in range(i+1,j): M[c][j]=M[j][c]  # keep symmetric lazily
            M[i][j]=Fr(0)
        # symmetrize lower from computed rows
        for j in range(i+1,n):
            for c in range(i+1,n):
                if c<j: M[c][j]=M[j][c]
    return d
def hasse(d,p):
    # eps = prod_{i<j} (d_i,d_j)_p  computed via partial products
    e=1; P=Fr(1)
    for x in d:
        e*=hilbert(P,x,p) if P!=1 or True else 1
        P*=x
    # prod_{i<j}(d_i,d_j) = prod_j (prod_{i<j} d_i , d_j)
    return e
def is_square(q):
    import math
    if q<=0: return False
    a=math.isqrt(q.numerator); b=math.isqrt(q.denominator)
    return a*a==q.numerator and b*b==q.denominator
def primes_of(n):
    n=abs(n); ps=set(); p=2
    while p*p<=n:
        while n%p==0: ps.add(p); n//=p
        p+=1
    if n>1: ps.add(n)
    return ps
def test(A,k,name,primes):
    n=len(A)
    M=[[ (k if i==j else 0)+A[i][j] for j in range(n)] for i in range(n)]
    d=diagonalize(M)
    disc=Fr(1)
    for x in d: disc*=x
    res={p:hasse(d,p) for p in sorted(primes|{2})}
    ok = is_square(disc) and all(v==1 for v in res.values())
    print(name,'k=',k,'disc square:',is_square(disc),'Hasse:',res,'=> congruent to I:',ok); sys.stdout.flush()
    return ok
def srgparams(A):
    n=len(A); d=sum(A[0]); lam=set(); mu=set()
    for i in range(n):
        if sum(A[i])!=d: return None
        for j in range(i+1,n):
            c=sum(1 for t in range(n) if A[i][t] and A[j][t])
            (lam if A[i][j] else mu).add(c)
    return n,d,lam,mu
def paley(q):
    sq={(x*x)%q for x in range(1,q)}
    return [[1 if (i-j)%q in sq else 0 for j in range(q)] for i in range(q)]
def rook(n):
    V=list(product(range(n),repeat=2))
    return [[1 if a!=b and (a[0]==b[0] or a[1]==b[1]) else 0 for b in V] for a in V]
def shrikhande():
    V=list(product(range(4),repeat=2)); S={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
    return [[1 if ((a[0]-b[0])%4,(a[1]-b[1])%4) in S else 0 for b in V] for a in V]
def tri(n):
    V=list(combinations(range(n),2))
    return [[1 if a!=b and set(a)&set(b) else 0 for b in V] for a in V]
def comp(A):
    n=len(A); return [[0 if i==j else 1-A[i][j] for j in range(n)] for i in range(n)]
def latin(L):
    n=len(L); V=list(product(range(n),repeat=2))
    return [[1 if a!=b and (a[0]==b[0] or a[1]==b[1] or L[a[0]][a[1]]==L[b[0]][b[1]]) else 0 for b in V] for a in V]
if __name__=='__main__':
    T=[('Paley13',paley(13),3),('Shrikhande',shrikhande(),3),('Rook4',rook(4),3),('T5',tri(5),3),
       ('Rook7 (49_4)',rook(7),4),('T8 (28_4)',tri(8),4),
       ('coL3(6) cyclic (36_5)',comp(latin([[(i+j)%6 for j in range(6)] for i in range(6)])),5),
       ('L3(5) cyclic=(25_4)',latin([[(i+j)%5 for j in range(5)] for i in range(5)]),4),
       ('Paley41',paley(41),5),('Paley61',paley(61),6),('T17 (136_6)',tri(17),6),('Rook11 (121_5)',rook(11),5),
       ('L3(11) cyclic (121_6)',latin([[(i+j)%11 for j in range(11)] for i in range(11)]),6)]
    for name,A,k in T:
        n,d,l,m=srgparams(A)
        assert d==k*(k-1),(name,d)
        # eigenvalues
        import math
        lam=min(l); mu=min(m); D=(lam-mu)**2+4*(d-mu); 
        pr=primes_of(k)|primes_of((k*k+ (lam-mu)*k + mu - d))  # (k+r)(k+s)= k^2+(lam-mu)k -(d-mu)... sign check below
        pr|=primes_of(k*k+(lam-mu)*k-(d-mu))
        print((n,d,l,m),end=' ')
        test(A,k,name,pr)
