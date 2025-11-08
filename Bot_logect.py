import random
import  requests
def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>123456789"
    password = ""
    for i in range(pass_length):
        password += random.choice(elements)
    return password
def money():
    num = random.randint(1, 2)
    result = '' 
    if num == 1:
        result = "Орёл"
    elif num == 2:
        result = "Решка"
    return result
def get_duck_image_url():    
        url = 'https://random-d.uk/api/random'
        res = requests.get(url)
        data = res.json()
        return data['url']