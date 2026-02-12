"""
class  BankAccount:
    def __init__(self,account_holder):
        self.balance=0
        self.holder=account_holder
    
    def deposit(self,amount):
        self.balance=self.balance + amount


        return self.balance 
    
    def withdraw(self,amount):
        if self.balance >= 0  and self.balance > amount:
            self.balance=self.balance - amount 
        
        return self.balance

p1=BankAccount("Tuba")
print(p1.holder)
print(p1.balance)
print(p1.deposit(200))
print(p1.withdraw(75))

class Rectangle:
    def __init__(self,width,height):
        self.k1=width
        self.k2=height

    def area(self):
        return self.k1 * self.k2
    def perimeter(self):
        return (self.k2*2) + (self.k1*2)
    
r=Rectangle(10,20)
print(r.perimeter())
print(r.area())


class Student:
    def __init__(self,name,score):
        self.student_name=name 
        self.exam_score=score
    def passed(self):
        if self.exam_score >= 50:
            return True
        else:
            return False 
 
student=Student("Şeyma",86)

print(student.student_name)
print(student.exam_score)
print(student.passed())

class Course:
    def __init__(self, name):
        self.name = name
        self.student_score = []

    def add_score(self, score):
        self.student_score.append(score)

    def average(self):
        if len(self.student_score) == 0:
            return 0
        total = 0
        for s in self.student_score:
            total += s
        return total / len(self.student_score)

    def passed(self):
        return self.average() >= 50


class Team:
    def __init__(self, name):
        self.name = name
        self.ages = []

    def add_age(self, age):
        self.ages.append(age)

    def average_age(self):
        if len(self.ages) == 0:
            return 0
        total = 0
        for a in self.ages:
            total += a
        return total / len(self.ages)

    def is_adult_team(self):
        return self.average_age() >= 18


        

class Box:
    def __init__(self, items):
        self.items = items

    def add(self, x):
        self.items.append(x)

    def replace(self, new_items):
        self.items = new_items


a = [1, 2]
b = a
c = a + [3]

box1 = Box(a)
box2 = Box(c)

print(a, b, c)

box1.add(5)
print(a, b, c)

box2.add(7)
print(a, b, c)

box1.replace([9])
b.append(0)
print(a, b, c)

box1.add(4)
box2.replace(b)
box2.add(8)
print(a, b, c)



def mystery(n):
    if n <= 1:
        return n
    elif n % 2 == 0:
        return mystery(n // 2) + mystery(n // 2 - 1)
    else:
        return mystery(n - 1) - mystery(n - 2)

print(mystery(5))

def g(n):
    if n <= 1:
        return n
    if n % 3 == 0:
        return g(n - 1) + g(n - 2)
    else:
        return g(n // 2) + 1

print(g(7))

def h(n):
    if n <= 0:
        return 0
    elif n == 1:
        return 1
    elif n % 2 == 0:
        return h(n - 1) + h(n // 2)
    else:
        return h(n - 2) - h(n // 2)

print(h(8))

def p(n):
    if n < 0:
        return -1
    if n == 0:
        return 0
    if n == 1:
        return 1
    if n % 2 == 0:
        return p(n - 1) + p(n // 2)
    else:
        return p(n - 1) - p(n // 3)

print(p(10))


def crazy(n):
    if n < 0:
        return -2
    if n == 0:
        return 0
    if n == 1:
        return 1

    if n % 2 == 0:
        return crazy(n - 1) + crazy(n // 2)
    elif n % 3 == 0:
        return crazy(n - 2) - crazy(n // 3)
    else:
        return crazy(n - 1) + crazy(n - 3)

print(crazy(9))

def trace(n):
    print("enter", n)
    if n <= 0:
        print("base", n)
        return 0
    if n % 2 == 0:
        x = trace(n - 1)
        print("mid", n, x)
        y = trace(n // 2)
        print("exit", n, x + y)
        return x + y
    else:
        x = trace(n - 2)
        print("mid", n, x)
        print("exit", n, x + 1)
        return x + 1

print("result", trace(4))

def t(n):
    print(">", n)
    if n <= 1:
        print("<", n)
        return n
    x = t(n - 2)
    print("x", n, x)
    y = t(n - 1)
    print("y", n, y)
    print("<", n)
    return x + y

print("ans", t(3))

def q(n):
    if n <= 0:
        print("B", n)
        return 0

    if n == 1:
        print("C", n)
        return 1

    if n % 2 == 0:
        x = q(n - 1)
        print("X", n, x)
        return x + 1
    else:
        y = q(n - 2)
        print("Y", n, y)
        return y + 2

print("R", q(3))

def r(n):
    if n < 0:
        print("A", n)
        return 0

    if n == 0:
        print("B", n)
        return 1

    if n % 2 == 0:
        x = r(n - 1)
        print("X", n, x)
        return x + n
    else:
        y = r(n - 2)
        print("Y", n, y)
        return y + n

print("END", r(4))

def s(n):
    if n <= 0:
        print("A", n)
        return 1

    if n == 1:
        print("B", n)
        return 2

    if n % 2 == 0:
        x = s(n - 1)
        print("X", n, x)
        return x * 2
    else:
        y = s(n - 2)
        print("Y", n, y)
        return y + 3

print("END", s(4))


students = {
    "S01": {
        "name": "Alice",
        "Math": 80
    },
    "S02": {
        "name": "Bob",
        "Math": 70
    }
}
 
for value in students.values():
    name=value["name"]
    grade=value["Math"]
    new_grade=grade + 5 
    print(name,"Math:",new_grade)


students = {
    "S01": {
        "name": "Alice",
        "Math": 80,
        "Physics": 70
    },
    "S02": {
        "name": "Bob",
        "Math": 60,
        "Physics": 90
    }
}

for values in students.values():
    name=values["name"]
    math=values["Math"]
    pyhiscs=values["Physics"]
    average=(math+pyhiscs)/2
    print(name,"Average:" , average)



students = {
    "S01": {
        "name": "Alice",
        "courses": {
            "Math": 80,
            "Physics": 70,
            "CS": 90
        }
    },
    "S02": {
        "name": "Bob",
        "courses": {
            "Math": 60,
            "Physics": 90,
            "CS": 50
        }
    }
}

for value in students.values():
    name = value["name"]
    courses = value["courses"]

    total_grade = 0
    total = 0

    for grade in courses.values():
        total_grade += grade
        total += 1

    average = total_grade / total

    if average >= 60:
        print(name, "Passed")
    else:
        print(name, "Failed")
"""

"""

class Rectangle:
    def __init__(self,width,heigh):
       self.width=width
       self.heigh=heigh
    def area(self):
        return self.heigh * self.width
    def perimeter(self):
        return self.width*2 + self.heigh*2
    def is_square(self):
        if self.heigh==self.width:
            return True
        else:
            return False
rectangle=Rectangle(9,7)
rectangle1=Rectangle(8,8)



"""
