# Direct check: Hasse invariants of kI + A for the Paley graph on v vertices (v prime), exact arithmetic.
# Must give the same verdict as criterion.py.  Usage: python3 paley.py  (about 2 minutes; expected-paley.txt)
from hm import *
for q,k in [(5,2),(13,3),(41,5),(61,6),(113,8),(181,10),(313,13)]:
    t=(q-1)//4; assert 2*t==k*(k-1)
    test(paley(q),k,'Paley%d'%q,primes_of(k)|primes_of(t))
