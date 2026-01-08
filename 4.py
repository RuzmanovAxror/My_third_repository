import os 
os.system("cls")


list = [('yellow',1),('blue',2),('yellow',3),('blue',4),('rede',1)]

natija= {}

for i in list:
    if i[0] not in natija:
        natija[i[0]]=[i[1]]
    else:
        natija[i[0]].append(i[1])

print(natija)