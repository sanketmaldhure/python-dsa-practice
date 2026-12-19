# take the 4 digit no check  weather the  first and last digit are equal 
def check(num):
    first = num %10 
    second = num//10 %10 
    third  = num //100%10 
    fourth = num //1000

    if first == fourth:
        return "true "
    return "false"

print(check (1234))