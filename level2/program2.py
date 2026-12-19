# determine  weather the  triangle is  equilater tringle and isosclenes tringle and sceles triangle 
def check(a,b,c):
    if a+b>c and b+c>a and a+c>b:
         if a==b and b==c and c==a:
              return "equilater"
         elif a==b or b==c or a==c:
              return  "isosclene triangle "
         else :
              return "scelene triangle"
    else:
         return "not form valid triangle"


print(check(3,4,5))