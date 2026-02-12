
"""
#encapsulation
def outer(num1):
    print("outer")
    def inner_incremenent(num2):
        print("inner")
        return num1+1
    num2=inner_incremenent(num1)
    print(num1,num2)

outer(10)
"""
"""
def factoriial(number):
    
    def inner_factor(number):
        if number<=1:
            return 1
        return number*inner_factor(number-1)
    return inner_factor(number)

print(factoriial(5))
"""
"""
def usalma(number):
    
    def inner(power):
        return number**power
    return inner

two=usalma(2)
three=usalma(3)
print(two(3))
print(three(4))
"""
"""
def yetki_sorgula(page):
    def inner(role):
        if role=="Admin":
            return "{0} rolünün {1} sayfasına ulaşabilir".format
        else:
            return "{0} rolü {1} sayfasına ulaşamaz".format
    return inner 

user1=yetki_sorgula("Product Edit")
print(user1("Admin"))
print(user1("User"))

"""
"""
with open("deneme.txt","r+") as fileObject:
    for line in fileObject:
        fileObject.write(line)
    
    fileObject.write("\ndeneme")

"""

  
average_age = 19.5 # float
print(average_age, type(average_age))

total_of_two_bool = True + True
print(total_of_two_bool)
print(type(total_of_two_bool))
a = 10
b = 3
print("Addition:", a + b) # +
print("Subtraction:", a - b) # -
print("Multiplication:", a * b) # *
print("Float Division:", a / b) # /
print("Integer Division:", a // b) # //
print("Modulus:", a % b) # %