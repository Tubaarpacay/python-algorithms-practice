""" faktoriyel hesaplama
number=int(input("please enter a number :"))
print(number)


factoriel=1
for i in range(1,number + 1) :
    factoriel *=i
    
i=2
while i <=number :
    factoriel *=i
    i+=1


print(f"{number}! = {factoriel}")    

"""

"""asal sayı bulma

number=int(input("Please enter a number :"))
prime = True

for i in range(2,number ):
    if number%i==0 :
     prime=False
     break
if prime==True :
    print(f"{number} sayısı asaldır.")
    
else:
    print(f"{number} sayısı asal değildir .")
    
"""

""" pozitif tam böleni bulma
sayı=int(input("Please enter a number :"))           

s=0
for i in range (1,sayı + 1):
    if sayı %i ==0 :
        s +=1
        
print(f"{sayı}; {s} tane bölene sahiptir")
    
"""

    
"""  sayının rakamları toplamını hesapla
sayı=int(input("sayı gir :"))

str_sayı=str(sayı)
toplam=0


for  rakam in str_sayı:
    toplam+=int(rakam)
    
print(toplam)    

"""
""" sayının rakamları toplamını hesapla
sayı=int(input("sayı gir :"))

toplam=0
gecici_sayı=sayı

while gecici_sayı!=0 :
    basamak =gecici_sayı %10
    toplam+=basamak
    gecici_sayı //=10
print(toplam)   

""" 
"""
# 5 tane yazılan sayıdan max ve min bulma 

liste=[]
for i in range(5):
    sayı=int(input("Please enter number :"))
    liste.append(sayı)
    
print(f"en büyük sayı : {max(liste)}")    
print(f"en küçük sayı : {min(liste)}")

"""
""" tam kare olup olmadığını kontrol etme
sayı=int(input("sayı gir :"))
karekok=sayı**0.5

if karekok==int(karekok):
    print("tamkare")
else :
    print("tam kare değil")
       
"""    
"""
#3 adet sayı alıp en büyüğünü bulma 
list=[]
for i in range(3):
    sayı=int(input("please enter a number :"))
    list.append(sayı)
print(f"en büyük sayı {max(list)}")

print(f"en küçük sayı {min(list)}")

"""
""" # programming geçme notunu hesapladım.
midterm1=int(input("enter your midterm1 score :"))
midterm2=int(input("enter your midterm2 score :"))
lab=int(input("enter your lab numbers :"))
s=0
for i in range(0,lab ):
    lab_score=int(input("enter your lab score : "))
    s+=lab_score
last_lab=int(input("please enter your lastlab :"))
lab_average=s/2 + last_lab/2
    
final=int(input("enter your final score :"))
avarege_value=midterm1*0.15 + midterm2*0.15 + lab_average*0.20 + final*0.50
if avarege_value >=50 :
    print("you passed ! congrats")
    print(f"your score is : {avarege_value} ")
else:
    print("you failed !")

"""
""" 1'den 100'e kadar olan  sayıların toplamı .
s=0
for i in range (0,101):
    s+=i
print(s)
"""
""" #tek sayıların toplamını bulma. 
n=int(input("please enter a number :"))
s=0
for i in range (1,n +1):
    if i%2!=0:
        s+=i
        
print(s)
"""
""" #7ye tam bölünen sayıları bulma .
while True :
   n=int(input("please enter a number :"))
   m=int(input("please enter a number : "))
   if n>=m :
    print("başlangıç daha küçük olmalı")
   else:
       break
for i in range(n,m+1):
      if i%7==0:
        print(i)
"""
"""
#ismi tersten yazdırma 

#1.yol
isim=str(input("enter your name :"))
 #print(isim[:: -1])

#2.yol

uzunluk=len(isim)
print(uzunluk)
ters=""
for i in range(uzunluk -1 ,-1,-1):
    ters+=isim[i]
    
print(ters)
"""
""" # sesli sessiz harf bulma
yazı=input("bir metin giriniz :")
sesli="aeıioöuü"
sesli_sayac=0
for harf in yazı :
    if harf in sesli :
        sesli_sayac+=1
        
print("sesli harf sayısı =" , sesli_sayac)
print("sessiz harf sayısı=",len(yazı)-sesli_sayac)
    
"""
"""     #fibonacci 
a=1
b=1
c=0

while c<1000:
    print(b)
    c=a+b
    a=b
    b=c
    
"""
"""    #asal sayılar 
bolen=0

for j in range(3,1000):
    bolen=0
    for i in range(2,j):
        if j%i==0:
            bolen+=1
            
    if bolen ==0:
        print(j)

"""
"""
   #functions
   
def toplama(x,y):
    sonuc=x+y
    return sonuc
a=toplama(toplama(5,6),2)
print(a)
"""
"""
 #faktoriyel alan fonksiyon 
 
def  factoriel(x):
    factoriel1=1
    for i in range(1,x+1):
        factoriel1*=i
    return factoriel1
a=factoriel(5)
print(a)
     
"""   
"""   #üs alma
def usalma(x,y) :
    sonuc=x**y
    return sonuc
a=usalma(2,10)
print(a)

"""
""" #recursive fonksiyon
def    yineleme(i):
    if i>0:
     print(i,"merhaba python")
     yineleme(i-1)
yineleme(10) 
"""  
def factorial_sum_recursive(input_list):
    if len(input_list) == 0:
        return 0
    else:
        current_number = input_list[0]
        rest_of_list = input_list[1:]

        # Faktöriyel hesaplama
        fact = 1
        for i in range(1, current_number + 1):
            fact *= i

        return fact + factorial_sum_recursive(rest_of_list)
print(factorial_sum_recursive([1,2,3]))