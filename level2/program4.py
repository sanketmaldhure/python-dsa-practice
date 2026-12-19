# check given  no is multiple of  each other 
def check(a,b):
    if b==0:
      return True
    return a%b==0


print(check(8,4))