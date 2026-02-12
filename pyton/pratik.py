"""
sayı=int(input("enter a number :"))
faktoriyel=1
for i in range(1,sayı + 1):
    faktoriyel *=i
    
print(f"{sayı}!={faktoriyel}")   
"""


"""   #0dan 1000e kadar olan sayılardan 3 veya 5e bölünenleri topla
s=0
for i in range(0,1000):
    if i%3==0 or i%5==0:
        s+=i
print(s)
        


def check(x):
    if x%3==0 or x%5==0:
        return True
    else:
        return False
sum=0
for i in range(1,1000):
    if check(i)==True:
        sum+=i
print(sum)
"""

"""   #4000000'ya kadar olan fibonacci sayılarından çift olanlarını topla.
fibonacci=list()
fibonacci.append(1)
fibonacci.append(2)

i=2

while  True:
    if fibonacci[i-1]+fibonacci[i-2]<4000000:
        fibonacci.append(fibonacci[i-1]+fibonacci[i-2])
        i+=1
    else:
        break
sum=0
for i in fibonacci:
    if i%2==0:
        sum+=i
print(sum)
print(len(fibonacci))

for i in fibonacci:
    print(i)
    

a=1
b=2
sum=2
while True:
    c=a+b
    
    a=b
    
    b=c
    if c%2==0:
        sum+=c
    if c>4000000 :
        break
print(sum)

"""
"""

m1=[[1,2,3],[4,5,6],[7,8,9]]
m2=[[1,2,3],[4,5,6],[7,8,9]]
k=list()
m1_satır=len(m1)
m1_sutun=len(m1[0])
for i in range(m1_satır):
    k_satır=list()
    for j in range(m1_sutun):
        m1_sayi=m1[i][j]
        m2_sayi=m2[i][j]
        toplam=m1_sayi + m2_sayi
        k_satır.append(toplam)
    k.append(k_satır)
print(k)

"""
"""
matris1=[[1,2,3],[4,5,6],[7,8,9]]
matris2=[[19,4,5],[1,8,34],[3,6,1]]
matris3=[]
sutun=len(matris1[0])

def matris_sum(x,y):
    
    for i in range(len(x)):
        
        for j in range(len(y)):
            sutun=x[i][j] + y[i][j]
            matris3.append(sutun)

    return matris3


print(matris_sum(matris1,matris2))
"""

""" # 3 tane sayı girildi ortanca ile aralarındaki farkı bul.
number1=int(input("Please enter a number :"))
number2=int(input("Please enter a number :"))
number3=int(input("Please enter a number :"))

myList=[number1,number2,number3]
myList.sort()
print(f"En büyükle arasındaki fark :" ,max(myList) - myList[1])
print(f"En küçükle arasındaki fark : ",myList[1] - min(myList))
"""
"""

while True:
    number1=input("Please enter a number :")
    number2=input("Enter a number :")
    if number1==number2 :
        print("5")
        break
    else :
            print("They are not equal \n" *25)
          
    break 
"""
"""
number1=int(input("Enter a number :"))
number2=int(input("Enter a number :"))
if number1==number2 :
    print(number1%4)
"""
"""
number1=int(input("Enter a number :"))
number2=int(input("Enter a number :"))
sum=number1+ number2
if sum>=40 and sum<=50 :
    print("Young software engineer")
"""

"""   #oyuncu kaydetme

print("Oyuncu kaydetme ")
name=input("Your name :")
surname=input("Your surname :")
team=input("Your team :")
list=[name,surname,team]
print("Bilgiler kaydediliyor ... ")
print(f"Oyuncu adı :{list[0]}\nOyuncu soyadı :{list[1]} \nOyuncu takımı :{list[2]}")
"""
"""  #şekil yaptım :)
for i in range(21):
    print("*"*i)
""" 

""" #sayı tahmin oyunu 

import random

def userName():
    name=input("Enter your name :")
    return name
def game():
    number=random.randint(0,1000)
    guesses=[]
    
  
    guess_right=10
    while True :
        guess=int(input("Make a guess :"))
        guesses.append(guess)
        if number < guess :
            print("Lower")
            print("You guess :", guesses)
            guess_right-=1
        elif number > guess :
            print("Higher")
            print("Your  guess :",guesses)
            guess_right-=1
        else :
            print("Congrats you win!")
            print("Your number :",number)
            print("Your right score is :",guess_right)
            
            break
        if guess_right==0:
            print("You lost idiot :(")
            print("Number :",number)
            break
        

name=userName()

number=game()

"""
"""
a=1
b=1
fibonacci=[a,b]
for i in range(20):
   a,b=b,a+b
   fibonacci.append(b) 
print(fibonacci)
"""
"""  #perfet number 
number=int(input("Enter a number :"))
s=0
for i in range(1,number):
    if number%i==0:
        s+=i
if s==number:
    print("This is perfect number!")
            
else:
     print("This is not perfect number !")

"""
"""     #armstrong number
number=input("Enter a number :")
digit_number=len(number)
number=int(number)
digit=0
sum=0
temp_number=number
while temp_number>0:
    digit=temp_number%10
    sum+=digit**digit_number
    temp_number//=10

if sum==number:
    print("This is armstrong number")
else :
    print("This is not armstorng number")
     
"""
"""   #1'den 10'kadar olan sayılarla ekrana çarpım tablosu bastırmaya çalışın.

for i in range(1,11):
    for j in range(1,11):
        
     print(f"{i}x{j}={i*j}")
"""
"""   #sadece 3e bölünen sayıları yazdır.
for i in range(1,101):
    if i%3!=0:
        continue
    else:
        print(i)
"""
"""
number=int(input("Enter a number :"))
for i in range(number+1):
    print("*"*i)
"""
"""
def multiply(a, b):
    def inner_multiply(x, y):
        return x * y
    return inner_multiply(a, b)

print(multiply(2, 3))
"""
"""
def outer(x):
    def inner(y):
        return x + y
    return inner(5)

result = outer(10)
print(result)
"""
""" #faktoriyel hesaplama

def factoriel(x):
   
    def fact():
        carpım=1
        if x<=1:
            return 1
        for i in range(1,x+1):
            carpım*=i
        return carpım
    result=fact()
    return result

print(factoriel(6))
    
"""

"""

def fibonacci(n):
    if n == 0:  # Temel durum
        return 0
    elif n == 1:
        return 1
    return fibonacci(n - 1) + fibonacci(n - 2)  # Kendini çağırma

print(fibonacci(6))  # Çıktı: 8


def liste_toplam(liste):
    if not liste:  # Temel durum: Liste boşsa
        return 0
    return liste[0] + liste_toplam(liste[1:])  # İlk eleman + geri kalan liste

print(liste_toplam([1, 2, 3, 4, 5]))  # Çıktı: 15


def dizi_tersi(dizi):
    if len(dizi) == 0:  # Temel durum
        return ""
    return dizi[-1] + dizi_tersi(dizi[:-1])  # Son harfi ekle + geri kalanı çağır

print(dizi_tersi("hello"))  # Çıktı: "olleh"


def binary_to_decimal(binary, n):
    if n == 0:  # Temel durum
        return int(binary[0])  # İlk basamağı döndür
    return int(binary[-1]) * (2 ** (len(binary) - n - 1)) + binary_to_decimal(binary[:-1], n - 1)

binary = "1011"
print(binary_to_decimal(binary, len(binary) - 1))  # Çıktı: 11


def palindrom_kontrol(s):
    if len(s) <= 1:  # Temel durum: Tek harfli ya da boş string
        return True
    if s[0] != s[-1]:  # İlk ve son harf farklıysa palindrom değildir
        return False
    return palindrom_kontrol(s[1:-1])  # Ortadaki kısmı kontrol et

print(palindrom_kontrol("radar"))  # Çıktı: True
print(palindrom_kontrol("hello"))  # Çıktı: False
"""
"""
class BankaHesabi:
    def __init__(self, isim, bakiye):
        self.isim = isim  # Hesap sahibinin ismi
        self.bakiye = bakiye  # Başlangıç bakiyesi

    def para_yatir(self, miktar):
        if miktar > 0:
            self.bakiye += miktar
            print(f"{self.isim} hesabına {miktar} TL yatırıldı.")
        else:
            print("Yatırılacak miktar sıfırdan büyük olmalı.")

    def para_cek(self, miktar):
        if miktar <= self.bakiye:
            self.bakiye -= miktar
            print(f"{self.isim} hesabından {miktar} TL çekildi.")
        else:
            print("Yetersiz bakiye!")

    def bakiye_sorgula(self):
        print(f"{self.isim} hesabındaki bakiye: {self.bakiye} TL")

# Nesne oluşturma
hesap1 = BankaHesabi("Ahmet", 1000)
hesap2 = BankaHesabi("Mehmet", 500)

# Metodları çağırma
hesap1.para_yatir(200)
hesap2.para_cek(100)
hesap1.bakiye_sorgula()
hesap2.bakiye_sorgula()
"""
"""
class Ogrenci:
    def __init__(self, ad, yas):
        self.ad = ad  # Öğrencinin adı
        self.yas = yas  # Öğrencinin yaşı
        self.notlar = []  # Öğrencinin notları (başlangıçta boş)

    def not_ekle(self, not_degeri):
        self.notlar.append(not_degeri)
        print(f"{self.ad} öğrenciye {not_degeri} notu eklendi.")

    def ortalama_hesapla(self):
        if len(self.notlar) > 0:
            ortalama = sum(self.notlar) / len(self.notlar)
            print(f"{self.ad} öğrencisinin not ortalaması: {ortalama:.2f}")
        else:
            print(f"{self.ad} öğrenci için herhangi bir not yok.")

# Nesne oluşturma
ogrenci1 = Ogrenci("Ali", 20)
ogrenci2 = Ogrenci("Zeynep", 22)

# Metodları çağırma
ogrenci1.not_ekle(85)
ogrenci1.not_ekle(90)
ogrenci2.not_ekle(78)
ogrenci2.not_ekle(88)
ogrenci1.ortalama_hesapla()
ogrenci2.ortalama_hesapla()
"""
"""
class Kitap:
    def __init__(self, isim, yazar, fiyat):
        self.isim = isim  # Kitabın ismi
        self.yazar = yazar  # Kitabın yazarı
        self.fiyat = fiyat  # Kitabın fiyatı

    def indirim_yap(self, yuzde):
        if 0 < yuzde <= 100:
            indirimli_fiyat = self.fiyat - (self.fiyat * yuzde / 100)
            print(f"{self.isim} kitabına %{yuzde} indirim uygulandı. Yeni fiyat: {indirimli_fiyat:.2f} TL")
        else:
            print("Geçersiz indirim yüzdesi!")

# Nesne oluşturma
kitap1 = Kitap("Python 101", "Ali Yılmaz", 50)
kitap2 = Kitap("Veri Bilimi", "Mehmet Kara", 75)

# Metodları çağırma
kitap1.indirim_yap(10)
kitap2.indirim_yap(20)
"""
"""
class Employee:
    raise_amount=1.04
    num_of_emps=0

    def __init__(self,name,surname,email,pay):
        self.name=name
        self.surname=surname
        self.email=email
        self.pay=pay

        Employee.num_of_emps +=1
    def fullname(self):
        return "{} {}".format(self.name,self.surname)
    
    def  apply_raise(self):
        #self.pay=int(self.pay* Employee.raise_amount )
        self.pay=int(self.pay* self.raise_amount ) #ikiside kullanılabilir.


employee1=Employee("Tuba","Arpaçay","tuba.com",5000)
employee2=Employee("İrem","çakmak","irem.com",6000)

print(employee1.pay)
employee1.apply_raise()
print(employee1.pay)

#Employee.raise_amount=1.05 #bu şekilde zam oranını değiştirebiliriz.
#employee1.raise_amount=1.07 #bu şekilde sadece 1.nin zamını değiştirebiliriz.
print(employee1.raise_amount)
print(employee2.raise_amount)
print(Employee.raise_amount)
print(Employee.num_of_emps)


#print(employee1.__dict__)
#print(employee2.__dict__)

#print(employee1.surname)
#print(employee2.name)
#print(employee1.fullname())
#print(employee2.fullname())
#print(Employee.fullname(employee1))
#print(Employee.fullname(employee2))
        
 
"""
"""
def count_down(n):
     n sayısından 1'e kadar geri sayma 
    if n == 0:
        return
    else:
        print(n)
        count_down(n - 1)

count_down(5)
"""


