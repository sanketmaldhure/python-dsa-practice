# Take the hour of the day (0–23) and print “Good Morning”, “Good Afternoon”, “Good
# Evening”, or “Good Night”.

def check(t):
    if t>=0 and t<=6:
        return "Good Morning"
    elif t>6 and t<=12:
        return "Good Afternoon"
    elif t>12 and t<=18:
        return "Good Evening"
    elif t>18 and t<=23:
        return "Good Night"


print(check(9))
