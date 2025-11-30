import numpy as np
import sympy
from itertools import permutations

def is_prime(n):
    if sympy.isprime(n):
        return True
    return False

def is_prime_permutation(n):
    s = str(n)
    for p in set(permutations(s)):
        if p[0] == "0":
            continue
        new_num = int("".join(p))
        if not is_prime(new_num):
            return False
    return True
  
primes = []      
for i in range(0,1000001):
    if is_prime(i) and is_prime_permutation(i):
        primes.append(i)
        
print(primes)