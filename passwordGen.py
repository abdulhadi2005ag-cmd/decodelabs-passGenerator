import string 
import secrets

print("Password Generator:")
while True:
    length=input("enter length of password:")
    if length.isdigit() and int(length)>0:
        length=int(length)
        break
    else:
        print("enter a postive integer")

characters=string.ascii_letters+string.digits+string.punctuation
password_ch=[]
for i in range(length):
    password_ch.append(secrets.choice(characters))

password=''.join(password_ch)

print("your password is:",password)


