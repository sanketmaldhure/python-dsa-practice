# check voting  eligible is not 
def check(age):
    if age>=18:
        return "eligible"
    return "not eligible"

print(check(17))