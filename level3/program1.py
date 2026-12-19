# find out the given three digit are different are not
def check(num ):
    a = num%10
    b = num//10 %10
    c = num//100
    if a!= b!= c:
       return "dicstict number"
    return "not"

print(check(123))

