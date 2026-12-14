# take a character and check if it is  uppercases lowecase digit or special character  
uppercase = (
    'A', 'B', 'C', 'D', 'E', 'F', 'G',
    'H', 'I', 'J', 'K', 'L', 'M', 'N',
    'O', 'P', 'Q', 'R', 'S', 'T', 'U',
    'V', 'W', 'X', 'Y', 'Z'
)
lowercase = (
    'a', 'b', 'c', 'd', 'e', 'f', 'g',
    'h', 'i', 'j', 'k', 'l', 'm', 'n',
    'o', 'p', 'q', 'r', 's', 't', 'u',
    'v', 'w', 'x', 'y', 'z'
)
digits = ('0', '1', '2', '3', '4', '5', '6', '7', '8', '9')
def check(a):
    if a in uppercase:
        return "uppercase"
    elif a in lowercase:
        return "lowercase"
    elif a in digits :
        return "digit"
    else:
        return "special character"


print(check('&'))