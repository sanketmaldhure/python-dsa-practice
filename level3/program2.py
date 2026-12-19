# take the  3 digit number and find out the middle  number  is  largerst smallest or niether 
def check(num):
    first = num %10
    middle = num //10 %10 
    third  = num //100 

    if middle > first and middle > third:
        return "largest"
    elif middle < first and middle < third:
        return "smallest"
    else:
        return "neither"

print(check(123))