# check the given interger is single digit , double  or multi digit 

def check(num):
    if num >=0 and num<=9 :
        return "single digit"
    elif num>=10 and num<=99:
        return "double digit"
    else:
        return "multi digit" 


print(check(999))