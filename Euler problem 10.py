list_prime = []
def isprime(x):
    if x < 2:
        return False
    for i in range(2,x):
        if (x%i == 0):
            return False
    return True
    
i = 2
numb = 200000
while i < numb:
    if isprime(i):
        list_prime.append(i)
    i += 1
print(list_prime)
print(sum(list_prime))