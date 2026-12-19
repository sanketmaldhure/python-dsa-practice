def check(year):
    if year %4==0:
        return "Leap Year"
    elif year %400 ==0:
            return "leap year"
    elif year%100==0:
        return "not leap year"
   
    else :
        return "not leap year"


print(check(2002))