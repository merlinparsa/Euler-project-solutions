#final = []
#while len(final) < 1000000:
    #for i in range
n = 0
numb_dic = {}
p = 0
value = ""
def rules():
    for n in range(13,1000000):
        p = n
        numb_list = []
        while n != 1:
            if n%2 == 0:
                #print("even")
                numb_list.append(n)
                n = n/2
                #print(f'this is even --->> {n}')
            else:
                #print("odd")
                numb_list.append(n)
                n = 3*n + 1    
                #print(f'this is odd --->> {n}')
        numb_list.append(n)
        value = str(numb_list)
        #print(value)
        numb_dic[p] = value

        
#print(rules(n)) 
rules() 
#print(numb_list)
#print(numb_dic)
#print(numb_dic)
length = ""
for value in numb_dic.values():
    #print(f'___>>> value = {len(value)}')
    if len(value) > len(length):
        length = value
        #print(f'--------->>length = {len(length)}')
#print()   
print(length.split(",")[0])