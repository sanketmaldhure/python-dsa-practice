# check the co ordinates which (x,y) lies between which cordinates 
def check( x,y):
    if x>0 and y>0:
        return "first"
    elif   x>0 and y<0:
        return "second"
    elif  x<0 and y<0:
        return "third"
    else :
        return "fourth"

print(check(-3,-2))