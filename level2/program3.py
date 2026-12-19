# take 0 to 100 marks and assing grade according to it 

def grade(n):
    if n>=90 and n<=100:
        return 'A'
    elif n>=80 and n<=89:
        return 'B'

    elif n>=70 and n<=79:
        return 'C'

    elif n>=60 and n<=69:
        return 'D'
    else:
        return 'E'

print(grade(45))