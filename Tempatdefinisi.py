#Definisi

import random
def gen_pass(pass_length):
    password_dict = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

    password1 = ""
    for i in range(pass_length):
        password1 += random.choice(password_dict)
        
    return password1


def gen_emodji():
    emodji = ["\U0001f600", "\U0001f642", "\U0001F606", "\U0001F923"]
    return random.choice(emodji)


def flip_coin():
    flip = random.randint(0, 2)
    if flip == 0:
        return "You landed **HEADS**"
    else:
        return "You landed **TAILS**"
