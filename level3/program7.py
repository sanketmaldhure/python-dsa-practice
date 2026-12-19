def check(amount):
    if amount % 2000 == 0:
        return True
    elif amount % 500 == 0:
        return True
    elif amount % 100 == 0:
        return True
    else:
        return False


print(check(4000)) 
print(check(2500)) 
print(check(750))  
print(check(125))   