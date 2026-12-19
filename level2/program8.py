# take the alphabet character and check if they lies between  the  a to m and n to z 
def check(a):
    if a>='n'  and a<='z':
        return "lies between n to z"
    return "lies between a to m "


print(check('f'))