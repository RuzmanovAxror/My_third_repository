import os
os.system ("cls")

list = {'Math':[88,89,90],'Physics':[92,94,89],'Chemistry':[93,90,96]}


for k,v in  list.items():
    for i in range (len(list)):
      v[i]=v[i]+3

print (list)
