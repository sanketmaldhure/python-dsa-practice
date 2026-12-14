# take three no and print largest one of them 
def check(a,b,c):
    if a>b and a>c:
        return a
    elif b>c and b>a:
        return b
    else:
        return c


print(check(10,20,30)   )