# check the given no is divisible by 3 and 5 both or not
def check_divisible(num):
    if num%3==0 and num%5==0:
        return "Divisible by both 3 and 5"
    else:
        return "Not Divisible by both 3 and 5"