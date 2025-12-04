import random
import string
length=int(input("enter the length of the desired password:"))
lower=string.ascii_lowercase
upper=string.ascii_uppercase
num=string.digits
symbols=string.punctuation
all=lower+upper+num+symbols
x=random.sample(all,length)
password="".join(x)
print(password)