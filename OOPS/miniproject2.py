import random
import string

pass_len = 12
charvalue = string.ascii_letters + string.digits + string.punctuation

password = ""
for i in range(pass_len):
     password += random.choice(charvalue)

print("your password is", password)


# print(string.ascii_letters)
# print(string.ascii_lowercase)
# print(string.ascii_uppercase)
# print(string.digits)
# print(string.punctuation)





# val=random.choice(["a","b","h","k"])
# print(val)