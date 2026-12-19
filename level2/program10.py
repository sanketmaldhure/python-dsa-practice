# print  days  of each month
def month_days(month):
    if month == 2:
        return 28
    elif month in (4, 6, 9, 11):
        return 30
    elif month in (1, 3, 5, 7, 8, 10, 12):
        return 31
    else:
        return "Invalid month number"

num = int(input("Enter month number (1-12): "))
print(month_days(num))