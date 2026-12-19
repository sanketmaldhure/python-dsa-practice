# take three side and  find out they form a valid triangle or not 
def check(a,b,c):
    if a+b >c and b+c>a and a+c> b:
        return "valid triangle"
    else:
        return "not valid triangle"


print(check(3,4,5))