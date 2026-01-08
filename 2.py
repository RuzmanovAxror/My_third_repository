import os
os.system("cls")

login = {
    "jeymsbond" : "agent007",
    "tony_stark" : "ironman101",
    "piterparker": "spider12.12",
    "sherlok": "sher.104"
}

username = input("Username kiriting:")
password = input("Parol kiriting:")

if username in login:
    if login[username] == password:
        print("Hisobga kirdingiz")
    else:
        print("Parol notugri!")
else:
    print ("Bunday foydalanuvchi yuq!!!!!")