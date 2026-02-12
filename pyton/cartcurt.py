
"""
list=[]
for i in range(0,10):
    number=int(input("Enter a number :"))
    list.append(number)
sum=0


for number in list:
    sum+=number
print(sum)

carpım=1
for number in list:
    carpım*=number
print(carpım)
    

average=sum/len(list)
print(average)

print(f"{max(list)} and {min(list)}")


"""
"""#ebob

list1=[]

def ebob(x,y):
    if x<y:
        for i in range(1,x+1):
            if x%i==0 and y%i==0:
                list1.append(i)
                max_value=max(list1)
        return  max_value

    else:
        for i in range(1,y+1):
            if x%i==0 and y%i==0:
                list1.append(i)
                max_value=max(list1)
        return  max_value
            
print(ebob(75,18))
"""


""" #ekok
def ekok_bulma(sayı1,sayı2):
    
    i = 2
    ekok = 1
    while True:
        if (sayı1 % i == 0 and sayı2 % i == 0):
            ekok *= i

            sayı1 //= i
            sayı2 //= i


        elif (sayı1 % i ==  0 and sayı2 % i != 0):
            ekok *= i

            sayı1 //= i


        elif (sayı1 % i != 0 and sayı2 % i == 0):
            ekok *= i

            sayı2 //= i
        else:
            i += 1
        if (sayı1 == 1 and sayı2 == 1):
            break
    return ekok

sayı1 = int(input("Sayı-1:"))
sayı2 = int(input("Sayı-2:"))

print("Ekok:",ekok_bulma(sayı1,sayı2))
"""
"""

  #Kullanıcın girdiği 5 basamaklı bir sayının, basamaklarının toplamını ekrana yazdıran python kodlarını yazınız?
def basamak_topla(number):
    sum=number%10
    
    for i in range(5):
        
        number//=10
        sum+=number%10
    return sum


print(basamak_topla(11111)) 
"""

""" #basamak sayısı belli değilse 

def basamak_topla(number):
    sum=0
    while number>0:
        sum+=number%10
        number//=10  
    return sum
print(basamak_topla(8966596750))
     
"""
""""
   #tckimlik doğrulama 
def tc_kimlik(number):
    sum=0
    a=number%10
    while number>0:
        a=number%10
        number//=10
        b=number%10
        sum+=b
        if a==sum :
            print("Your id is true")
            break
        else:
            print("Your id is false")
            break
                       
    return sum       
        
print(tc_kimlik(18526286198))
"""

"""    #fonksiyonla faktoriyel hesapla
def factorial(number):
    factorial1=1
    if number==0 or number==1 :
        return factorial1
    else:
        for i in range(2,number+1):
            factorial1*=i
        
    return factorial1
print(factorial(12))
"""
"""   #fibonacci

def  fib(n):
    a=0
    b=1

    for i in range(2,n):
        c=a+b
        a=b
        b=c
    return c

print(fib(8))
    

"""
"""   #prime number 
def prime(num):

    for i in range(2,num):
        if num%i==0:
            print("Not Prime")
            break
    else :
       return print("It is Prime")
    
prime(13)
"""
"""
adet=0
for i in range(1,40):
    if i%3==0:
       adet+=1
print(adet)
"""
"""   #kaç gün sonra hangi gün olur.
def day_find(number):
    days=["Monday","Thuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
    today=input("Which day is it today ? ")
    a=days.index(today)
    
    target_index=(a+number)%7
    return days[target_index]
print(day_find(9))

"""
"""
def sumlist(number):
    
    evenlist=[]
    oddlist=[]
    oran=None
    sumeven=1
    sumodd=0
    for i in range(1,number+1):
       
        if i%2==0:
            evenlist.append(i)
            sumeven+=i
    for j in range(1,number+1):
        if j%2!=0:
            oddlist.append(i)
            sumodd+=j
            
    if oran!=0:
        oran=sumeven/sumodd
    else:
        print("Sadece pozitif değerler giriniz.")

    print(f"Oran={oran}")
    print(f"Evenlist={evenlist}")
    print(f"Oddlist={oddlist}")
    print(f"Odd numbers total={sumodd}")
    print(f"Even numbers total={sumeven}")

sumlist(40)

"""

"""   #kullancının yaşını bul.

def find_year(birth_year,now):
    normal=now-birth_year
    return normal
print(find_year(2004,2024))

"""
"""    #Kullanıcının girdiği üç kenar bilgisine göre üçgen oluşturulup oluşturulmadığını bildiren kodu yazınız. ( mutlak değer içinde iki kenarın farkı alınır eğer fark diğer kenardan büyükse girilen değerler üçgen oluşturmaz. Bu işlem tüm kenarlar için yapılır.


def isTriangle(x,y,z):
    if abs(x-y)<z and abs(x-z)<y and abs(z-y)<x :
        print("It is triangle !")
    else :
        print("It is not triangle")
    
isTriangle(1,2,3)

"""
"""

def ters_cevir(number):
   for i in range(10,10000):
        number=str(number)
        ters_number=number[::-1]
        if ters_number==number:
            print("This is palidrom number")
            print(f"Your number is {number}")
            break
        else:
            print("This is not palidrom number")
            break

ters_cevir(1981)

"""
"""
matris1=[[1,2,3],[4,5,6],[7,8,9]]
matris2=[[19,4,5],[1,8,34],[3,6,1]]
matris3=[]


def matris_sum(x,y):
    
    for i in range(len(x)):
         satır=[]
         for j in range(len(x[i])):
            sutun=x[i][j] +y[i][j]
            satır.append(sutun)
           
            matris3.append(satır)

    return matris3


print(matris_sum(matris1,matris2))
"""

grades={"Tuba":{
    "Quiz1":75,
    "Quiz2":80,
    "Assignment":100},
    "İrem":{
        "Quiz1":90,
        "Quiz2":85,
        "Assignment":95},
    "Şeyma":{
        "Quiz1":86,
        "Quiz2":98,
        "Assignment":96}
}

for k1,v1 in grades.items():
    average=0
    for k2,v2 in v1.items():
        if k2=="Quiz1" or k2=="Quiz2":
            average+=v2*0.3
        elif k2=="Assignment":
            average+=v2*0.4
    v1.update({"Average":average})

with open("grades.txt","w") as file:
    for i,j in grades.items():
       file.write(f"{i}\t{j}\n")

