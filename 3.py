import os
os.system("cls")

keys = ['s001','s002','s003','s004']
names = ['adina park','leyton marsh','duncan boyle','saim richards']
ages = [85,98,89,92]

dictioanry=[]

for i in range (len(keys)):
    dictioanry.append({keys[i]:{names[i]:ages[i]}})
print (dictioanry)



