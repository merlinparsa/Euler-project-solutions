prime = [2]
def primegenerator():  
  i = 3  
  while len(prime) <= 10:
      if i % 2 != 0:
        prime.append(i)
      i +=1    
    


primegenerator()
print(prime[-1])

