# check no is  divisble by seven or end by seven 

def check(num):
    if num%7 == 0 or  num%10 == 7 :
        return "yes"
    return "no"

print(check(71))