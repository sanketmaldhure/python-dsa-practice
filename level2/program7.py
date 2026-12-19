# take two number and check weather  both or even odd or even odd
def check(a,b):
    if a%2== 0 and b%2==0:
        return "even"
    elif  a%2!= 0 and b%2!=0:
        return "odd"
    else :
        return "one odd and another even "



print(check(2,3))