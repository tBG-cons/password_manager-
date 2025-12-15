# import random, string

# def generate_password(length=13):  # กำหนด default ความยาวของรหัสผ่าน
#     chars = string.ascii_letters + string.digits + string.punctuation
#     password = ''.join(random.choice(chars) for _ in range(length))
#     return password

# print("Generated Password:", generate_password())




import random , string 

def mypassword_setting(length = 15):
    chars = string.ascii_letters + string.digits + string.punctuation 
    password = '|'.join(random.choice(chars) for _ in range(length))
    return password 


print(mypassword_setting())
