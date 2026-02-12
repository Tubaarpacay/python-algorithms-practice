"""

def bilgi_ver():
    print("işlem başarılı")
    print("bloğun içerisi")
bilgi_ver()



def selamla(isim):
    print("merhaba " + isim)
    
selamla("tuba")    

def topla(x,y):
    print(f" x + y = {x+y}")

topla(3,6)    

"""
"""
def ortalama_hesapla(liste):
    toplam=sum(liste)
    adet=len(liste)
    ortalama=toplam/adet
    print(f"girilen sayıların ortalaması : {ortalama}")
   
ortalama_hesapla([1,2,3,4,5,6,7])    

"""  
"""
def capitalize(metin):
    metin=metin.upper()
    print(metin)
    
capitalize("anlamazdın anlamazdın kadere de inanmazdın ")    
"""
"""
def selamla(mesaj,isim):
    print(f"{mesaj} , {isim}")
    
selamla ("selam","kürdo")   
"""

"""
def indirim_yap(fiyat,yuzde=20):
    indirim_miktarı=fiyat*(yuzde/100)
    indirimli_fiyat=fiyat-indirim_miktarı

    print(f"indirimli tutar : {indirimli_fiyat}")
 
indirim_yap(61000) 

"""
"""
def topla(x,y):
    print(x+y)
    return x + y 
sonuc=topla(3,8)
print(sonuc)

"""
"""
def ortalama_hesapla(x,y):
    return (x + y)/2
#print(ortalama_hesapla(3,7))
#print(type(ortalama_hesapla)) function'dır.
#print(type(ortalama_hesapla(2,6))) float'tır.

a=ortalama_hesapla(2,6)
b=ortalama_hesapla(6,10)
print(a + b) 

"""
"""
list=[1,2,3,4,5,6]

for rakam in list :
    print(rakam)
      
"""
"""
sonuc=1
for i in range(0,10):
    sonuc*=2
    
print(sonuc)    

"""
"""
list1=["a","b","c"]
list2=[1,2,3]

for harf in list1:
    for rakam in list2 :
        print(harf,rakam)
        
"""

"""
list=[1,2,3,4,5,6,7,8,9]

for i in list:
    if i ==3 :
      continue
    print(i)
"""
"""
list=[1,2,3,4,5,6,7,8,9]

for i in list:
    if i ==3 :
      break
    print(i)      
"""
"""
list=range(100)
for i in list :
    if i%3 != 0:
        continue
    if i==81:
        break
    print(i)
    
"""
"""
x=2
while x<10 :
    print(x)
    x+=1
print("x=",x)    

"""
"""
i=1
while True :
    print(i)
    i+=1
    if i==1000:
        break
     
"""        
"""
if True:
    print("koşul doğru")
    print("hala if bloğunun içindeyiz")
    
"""
"""
a=5
b=7
if a==b :
    print("a=b")
    
else :
    print("a!=b")    
    
"""    
"""
renk="siyah"
if renk=="beyaz":
    print("beyaz")
elif renk=="sarı":
    print("sarı")
elif renk=="mavi":
    print("mavi") 
else:
    print("siyah")           
"""
"""
a=5
b=8
c=10
if a<b and c<a :
    print("koşul doğru")
elif a<b and c>a :
    print("blabla")
else:
    print("koşul yanlış")   
    
"""
"""
list=[1,2,3,4,5,6,7,8,9]

a=13
if a in list : #in var mı yok mu ona bakıyor.
    print("listede var")
else:
    print("listede yok")         
"""   
"""
isim="Python"
a="P"
if not a in isim:
    print("listede var")
else:
    print("listede yok") 
"""
"""
a="python"
b="pytho"
b +="n"
print(a)
print(b)

if a is b :
    print("a==b") #idleri aynı değil is 'in doğru çıkması için tamamen aynı olması lazım.
#if a==b :
    #print("a=b")
    
else:
    print("a!=b")
    print(id(a))
    print(id(b))
"""   

"""
#dictionnaries
kisi={"isim" :"ali","yas" :20,"cinsiyet" :"man","hobiler" :["sinema","konser","yazılım"]}
print(kisi.get("id","bulunamadı")) # kullanmış mıyız var mı yok mu ona bakıyor .2.yazdığımız bulamazsa vericeği mesajdır.
print(kisi.keys()) #sadece keyleri yazdırdı.
print(kisi.values()) #sadece valueleri yazdırdı.
print(kisi.items()) #hem value hem de keyleri yazdırmak için kullanırız.
for k , v in kisi.items():
    print(k , v)
print(kisi)
print(kisi["isim"])
kisi["isim"]="ahmet" #ekledik
print(kisi)
kisi.update({"isim":"mehmet","yas": 30}) #çoklu ekledik
print(kisi)
kisi["id"]=12345
print(kisi)
del kisi["id"] #idyi sildik
print(kisi)

for x in kisi :
    print(x)
    print(kisi[x]) #değerleri yazdırmak için .
    
"""
""" #ilk 10.000 asal sayının kaç tanesi 3 ile başlar ve 7 ile biter  ?
   
prime_list=list()
prime_list.append(2)
sayı=3

while True :
    prime=True
    for i in range(2,sayı):
        if sayı%i==0:
            prime=False
            break
        
    if prime:
        prime_list.append(sayı)
        if len(prime_list)==10000:
            break
        sayı+=1
liste2=[]
for prime in prime_list:
    strprime=str(prime)
    if strprime.startswith("3") and strprime.endswith("7"):
        liste2.append(prime)
    
print(liste2)
print(len(liste2))
"""
 
"""     #modüller
    
import math
sonuc=math.factorial(6)
sonuc2=math.sqrt(777)
sonuc3=math.fabs(65) #float olarak verir sonucu.
print(sonuc)
print(sonuc2)
print(int(sonuc3))
"""

"""    #modüller
    
from math import factorial,sqrt  #bütün modülü değil sadece istedğimiz işlemi çağırıyoruz.
sonuc=factorial(7)
sonuc2=sqrt(5)
print(sonuc)
print(sonuc2)

from math import* #yazmadan hepsini kullanabiliriz.
sonuc3=sqrt(25) #herşeyi yazabiliriz.
print(int(sonuc3))
"""

"""
import modulum #modulum.py'da  modül oluşturdum burda da onu çağırdım.Artık çevre hesaplayabiliyorum.

sonuc=modulum.cember_cevresi(3)
print(sonuc)

sonuc2=modulum.cember_alanı(4)
print(sonuc2)

from modulum import cember_cevresi

sonuc3=cember_cevresi(4)
print(sonuc3)

"""
"""
import random 
for i in range(10):
    #print(random.random()) #rastgele float değerleri verir.
    #print(random.uniform(10,30)) #float verir.
    #print(random.randint(1,5)) #her iki sınırda dahil ve int verir.
    print(random.randrange(1,10,2)) #1den 10a kadar 2şer artan değerleri rastgele verir.İkinci sınır dahil değil.
 
"""
"""
import random 
liste=["siyah","beyaz","mavi","yeşil","gri","turuncu"]
print(random.sample(liste,3)) #listeden 3 tane örnek ver .


#random.shuffle(liste)#yerlerini değiştirir
#print(random.choice(liste)) #verdiğimiz listeden rastgele 1 eleman seçer ve çıktı verir.
#print(random.shuffle(liste))#none çıkar sonucu
#print(liste)#değiştirilmiş listeyi çağırırız.
"""
"""
import random
zarlar={1:0,2:0,3:0,4:0,5:0,6:0}

for i in range(10000000):
    zar=random.randint(1,6)#key
    zarlar[zar]+=1 #zarlar sözlüğündeki zar değişkenini 1 artır.
    
for zar in zarlar:
    print(f"{zar} gelme olasılığı : {zarlar[zar]/10000000}")
    
"""  
"""
import os

print(os.getcwd()) #herhangi bi parametre almıyor.

"""
"""
class NestedListProcessor:
    def __init__(self, nested_list):
        self.nested_list = nested_list

    def sum_nested_list(self):
        if len(self.nested_list) == 0:  # Base case
            return 0
        else:
            head = self.nested_list[0]
            rest_of_list = self.nested_list[1:]

            # Elemanın bir liste olup olmadığını kontrol etme
            if self.is_list(head):
                return NestedListProcessor(head).sum_nested_list() + NestedListProcessor(rest_of_list).sum_nested_list()
            else:
                return head + NestedListProcessor(rest_of_list).sum_nested_list()

    def is_list(self, element):
        
        Elemanın liste olup olmadığını kontrol eder.
        Burada doğrudan type kontrolü kullanıyoruz.
        
        return type(element) == list  # Liste olup olmadığını kontrol etmek için doğrudan type kontrolü

nested_list = [1, [2, 3], 4, [5, [6, 7]]]
processor = NestedListProcessor(nested_list)
result = processor.sum_nested_list()
print(result)  # Çıktı: 28 (1 + (2+3) + 4 + (5 + (6+7)))
"""
"""
def sum_values_in_dict(input_dict):
    if len(input_dict) == 0:
        return 0
    else:
        # İlk anahtarı ve değerini al
        key = list(input_dict.keys())[0]
        current_value = input_dict[key]

        # Geriye kalan dictionary'yi al
        rest_of_dict = {}
        for k, v in input_dict.items():
            if k != key:
                rest_of_dict[k] = v

        # Eğer current_value bir liste ise, içinde recursive işlemi uygula
        if type(current_value) == dict:
            return sum_values_in_dict(current_value) + sum_values_in_dict(rest_of_dict)
        # Eğer sayıysa (int ya da float) toplama işlemi yap
        elif type(current_value) == int or type(current_value) == float:
            return current_value + sum_values_in_dict(rest_of_dict)
        # Diğer türler (string, vs.) göz ardı edilir
        else:
            return sum_values_in_dict(rest_of_dict)

# Örnek kullanım
nested_dict = {
    'a': 5,
    'b': {'c': 3, 'd': 'hello'},
    'e': 4
}

result = sum_values_in_dict(nested_dict)
print(result)  # Çıktı 14 olacak (harfli değerler göz ardı edilir)

"""
"""
def sumdict(list_dict):
    # Base case: Eğer dictionary boşsa, toplam 0 olmalı
    if len(list_dict) == 0:
        return 0
    else:
        # İlk anahtarı al
        first_key = list(list_dict.keys())[0]
        values = list_dict[first_key]

        # İlk anahtarın değerlerinin toplamını hesapla
        total = 0
        for value in values:
            # Eğer value bir dict ise, recursion ile değerleri topla
            if type(value) == dict:
                total += sumdict(value)
            elif type(value) == int or type(value) == float:
                total += value

        # Geriye kalan dictionary'yi al (ilk anahtarı çıkar)
        rest_of_dict = {}
        for key, val in list_dict.items():
            if key != first_key:
                rest_of_dict[key] = val

        # Rekürsif olarak geri kalan dictionary'nin toplamını ekle
        return total + sumdict(rest_of_dict)


# Test
list_dict = {"a": {"b": [1, 2], "c": [1, 2]}, "d": "hello", "e": 1, "f": 1}
print(sumdict(list_dict))  # Çıktı: 10

"""
"""
def sum_nested_dict(input_dict):
    if len(input_dict) == 0:
        return []
    
    # İlk anahtar ve değerleri al
    keys = list(input_dict.keys())
    first_key = keys[0]
    rest_of_dict = {}
    for key in keys[1:]:
        rest_of_dict[key] = input_dict[key]
    
    first_value = input_dict[first_key]
    total = 0
    
    # Eğer değer bir dictionary ise
    if type(first_value) == dict:
        result = sum_nested_dict(first_value)
        for r in result:
            total += r  # Alt seviyeleri tek tek topla
    elif type(first_value) == list:
        for item in first_value:
            if type(item) == int or type(item) == float:
                total += item
    elif type(first_value) == int or type(first_value) == float:
        total = first_value
    
    return [total] + sum_nested_dict(rest_of_dict)

# Örnek kullanım
nested_dict = {
    "a": {"x": [1, 2, 3], "y": [4]},
    "b": [5, 6],
    "c": 18
}

print(sum_nested_dict(nested_dict))  # Çıktı: [10, 11, 18]
"""
"""
def reverse_dict(input_dict):
    if len(input_dict) == 0:
        return {}
    else:
        first_key = list(input_dict.keys())[0]
        first_value = input_dict[first_key]
        rest_of_dict = {}
        for k, v in input_dict.items():
            if k != first_key:
                rest_of_dict[k] = v
        reversed_rest = reverse_dict(rest_of_dict)
        reversed_rest[first_key] = first_value
        return reversed_rest

input_dict = {
    "a": 1,
    "b": 2,
    "c": 3,
    "d": 4
}

result = reverse_dict(input_dict)
print(result)
"""
"""
import random 
random.seed(0)

def averagesdicts(fuel_usages):
    if len(fuel_usages)==0:
        return 0 , 0 
    else:
        first_key=list(fuel_usages.keys())[0]
        value=fuel_usages[first_key]
        rest_of_dict={}
        
        for key,val in fuel_usages.items():
            if key!=first_key :
                rest_of_dict[key]=val

        total=0
        count=0
        for v in value:
            total+=v
            count+=1
        sub_total,sub_count=averagesdicts(rest_of_dict)

        total+=sub_total
        count+=sub_count
        return total,count

fuel_usages = {
    "Toyota": [random.uniform(5.0, 7.0) for i in range(31)],
    "Ford": [random.uniform(6.0, 8.0) for i in range(31)],
    "Honda": [random.uniform(4.5, 6.5) for i in range(31)],
    "Chevrolet": [random.uniform(10.0, 12.0) for i in range(31)],
    "Volvo": [random.uniform(9.0, 11.0) for i in range(31)],
    "BMW": [random.uniform(11.0, 13.0) for i in range(31)],
    "Bentley": [random.uniform(15.0, 18.0) for i in range(31)],
    "Mercedes-Benz": [random.uniform(14.0, 16.0) for i in range(31)],
    "Audi": [random.uniform(13.0, 15.0) for i in range(31)],
    "Porche": [random.uniform(8.0, 10.0) for i in range(31)],
    "Volkswagen": [random.uniform(7.5, 9.5) for i in range(31)],
    "Nissan": [random.uniform(8.5, 10.5) for i in range(31)],
}

total,count=averagesdicts(fuel_usages)

if count>0:
    averages=total/count
else:
    average=0


print(averages)
"""

"""
import random
random.seed(0)

def averagesdicts(fuel_usages):
    # Base case: Eğer dictionary boşsa, boş bir dictionary döndür
    if len(fuel_usages) == 0:
        return {}

    # İlk aracı ve değerlerini al
    first_key = list(fuel_usages.keys())[-1]
    usages = fuel_usages[first_key]
    
    # İlk aracın ortalamasını hesapla
    total = 0
    count = 0
    for usage in usages:
        total += usage
        count += 1
    if count > 0:
        average = total / count
    else:
        average = 0

    # Geriye kalan dictionary'yi al (list comprehension yerine for kullanıldı)
    rest_of_dict = {}
    for k, v in fuel_usages.items():
        if k != first_key:
            rest_of_dict[k] = v

    # Recursive çağrı yap, geri dönen sonuçları al
    averages_of_rest = averagesdicts(rest_of_dict)

    # İlk aracın ortalamasını ekle ve sonucu döndür
    averages_of_rest[first_key] = average
    return averages_of_rest

fuel_usages = {
    "Toyota": [random.uniform(5.0, 7.0) for i in range(31)],
    "Ford": [random.uniform(6.0, 8.0) for i in range(31)],
    "Honda": [random.uniform(4.5, 6.5) for i in range(31)],
    "Chevrolet": [random.uniform(10.0, 12.0) for i in range(31)],
    "Volvo": [random.uniform(9.0, 11.0) for i in range(31)],
    "BMW": [random.uniform(11.0, 13.0) for i in range(31)],
    "Bentley": [random.uniform(15.0, 18.0) for i in range(31)],
    "Mercedes-Benz": [random.uniform(14.0, 16.0) for i in range(31)],
    "Audi": [random.uniform(13.0, 15.0) for i in range(31)],
    "Porche": [random.uniform(8.0, 10.0) for i in range(31)],
    "Volkswagen": [random.uniform(7.5, 9.5) for i in range(31)],
    "Nissan": [random.uniform(8.5, 10.5) for i in range(31)],
}

# Ortalamaları hesapla
average_fuel_usages = averagesdicts(fuel_usages)

# Ortalamaları yazdır
print(average_fuel_usages)
"""

"""

def average_nested_dict(nested_dict):
    # Eğer sözlük boşsa, toplam ve eleman sayısını sıfır döndür
    if len(nested_dict) == 0:
        return 0, 0

    total = 0
    count = 0

    for key, value in nested_dict.items():
        # Eğer değer bir listeyse, o listenin ortalamasını hesapla
        if type(value) == list:  # Listeyse
            list_total = 0
            list_count = 0

            # Listedeki her eleman için toplam ve sayıyı al
            for v in value:
                if type(v) == int or type(v) == float:  # Eğer eleman sayı ise
                    list_total += v
                    list_count += 1

            total += list_total  # Liste toplamını genel toplamına ekle
            count += list_count  # Liste eleman sayısını genel sayıya ekle
        # Eğer değer bir başka sözlükse, recursive çağrı yap
        elif type(value) == dict:
            sub_total, sub_count = average_nested_dict(value)  # Recursive olarak alt sözlüğün ortalamasını al
            total += sub_total  # Alt toplamı ekle
            count += sub_count  # Alt eleman sayısını ekle

    return total, count  # Toplam değeri ve eleman sayısını döndür


# Test edilecek örnek nested dictionary
nested_dict = {
    "a": [2, 4, 6],        # Ortalama: (2+4+6)/3 = 4.0
    "b": [1, 3, 5],        # Ortalama: (1+3+5)/3 = 3.0
    "c": {
        "d": [10, 20],     # Ortalama: (10+20)/2 = 15.0
        "e": [15, 25]      # Ortalama: (15+25)/2 = 20.0
    },
    "f": [7, 8, 9]         # Ortalama: (7+8+9)/3 = 8.0
}

# Toplam ve eleman sayısını al
total, count = average_nested_dict(nested_dict)

# Ortalamayı hesapla
if count > 0:
    average = total / count
else:
    average = 0

print(average)  # Çıktı: 8.8
"""
"""
def average_nested_dict(nested_dict):
    # Eğer sözlük boşsa, toplam ve eleman sayısını sıfır döndür
    if len(nested_dict) == 0:
        return 0, 0, {}  # Ek olarak boş dictionary döndüreceğiz

    total = 0
    count = 0
    averages = {}  # Keylere karşılık gelen ortalamaları tutacak dictionary

    for key, value in nested_dict.items():
        # Eğer değer bir listeyse, o listenin ortalamasını hesapla
        if type(value) == list:
            list_total = 0
            list_count = 0

            # Listedeki her eleman için toplam ve sayıyı al
            for v in value:
                if type(v) == int or type(v) == float:  # Eğer eleman sayı ise
                    list_total += v
                    list_count += 1

            total += list_total  # Liste toplamını genel toplamına ekle
            count += list_count  # Liste eleman sayısını genel sayıya ekle

            # Ortalama hesapla ve averages dictionary'sine ekle
            if list_count > 0:
                averages[key] = list_total / list_count
            else:
                averages[key] = 0  # Eğer eleman yoksa 0 ortalama olarak ekle

        # Eğer değer bir başka sözlükse, recursive çağrı yap
        elif type(value) == dict:
            sub_total, sub_count, sub_averages = average_nested_dict(value)  # Recursive olarak alt sözlüğün ortalamasını al
            total += sub_total  # Alt toplamı ekle
            count += sub_count  # Alt eleman sayısını ekle
            averages.update(sub_averages)  # Alt dictionary'yi ana dictionary'ye ekle

    return total, count, averages  # Toplam değeri, eleman sayısını ve ortalamaları döndür


# Test edilecek örnek nested dictionary
nested_dict = {
    "a": [2, 4, 6],        # Ortalama: (2+4+6)/3 = 4.0
    "b": [1, 3, 5],        # Ortalama: (1+3+5)/3 = 3.0
    "c": {
        "d": [10, 20],     # Ortalama: (10+20)/2 = 15.0
        "e": [15, 25]      # Ortalama: (15+25)/2 = 20.0
    },
    "f": [7, 8, 9]         # Ortalama: (7+8+9)/3 = 8.0
}

# Toplam, eleman sayısı ve her key için ortalamayı al
total, count, averages = average_nested_dict(nested_dict)

# Ortalamayı hesapla
if count > 0:
    average = total / count
else:
    average = 0

print("Overall Average:", average)  # Çıktı: 8.8
print("Key-wise Averages:", averages)  # Her key'in ortalamasını gösteren dictionary

"""

"""
def average_nested_dict(nested_dict):
    
    # Eğer sözlük boşsa, ortalama olarak 0 döndür
    if len(nested_dict) == 0:
        return {}

    averages = {}  # Her key için ortalamayı saklayacak dictionary

    for key, value in nested_dict.items():
        if type(value) == list:
            list_total = 0
            list_count = len(value)

            # Listedeki her eleman için toplamı hesapla
            for v in value:
                list_total += v  # Elemanı toplamına ekle

            # Ortalama hesapla ve averages dictionary'sine ekle
            if list_count > 0:
                averages[key] = list_total / list_count  # Ortalama
            else:
                averages[key] = 0  # Eğer liste boşsa ortalama 0

    return averages  # Her key'in ortalamalarını içeren dictionary döndür

# Test edilecek örnek nested dictionary
nested_dict = {
    "a": [2, 4, 6],        # Ortalama: (2+4+6)/3 = 4.0
    "b": [1, 3, 5],        # Ortalama: (1+3+5)/3 = 3.0
    "c": [10, 20],         # Ortalama: (10+20)/2 = 15.0
    "d": [15, 25],         # Ortalama: (15+25)/2 = 20.0
    "e": [7, 8, 9]         # Ortalama: (7+8+9)/3 = 8.0
}

# Her key için ortalamaları al
averages = average_nested_dict(nested_dict)

print("Key-wise Averages:", averages)  # Her key'in ortalamasını gösteren dictionary

"""
"""
def average_nested_dict(nested_dict):
    # Eğer sözlük boşsa boş bir dictionary döndür
    if len(nested_dict) == 0:
        return {}

    averages = {}
    for key, value in nested_dict.items():
        # Eğer değer bir liste ise toplamı ve ortalamayı manuel hesapla
        if type(value) == list:
            list_total = 0
            for num in value:  # Liste elemanlarını topla
                list_total += num
            list_count = len(value)  # Eleman sayısını hesapla

            # Ortalama hesaplama kısmını normal if-else ile yaz
            if list_count > 0:
                averages[key] = list_total / list_count
            else:
                averages[key] = 0
        # Eğer değer bir başka dictionary ise recursive çağrı yap
        elif type(value) == dict:
            averages[key] = average_nested_dict(value)
    return averages


# Test edilecek örnek nested dictionary
nested_dict = {
    "a": [2, 4, 6],          # Ortalama: (2+4+6)/3 = 4.0
    "b": {
        "x": [1, 3, 5],      # Ortalama: (1+3+5)/3 = 3.0
        "y": [10, 20]        # Ortalama: (10+20)/2 = 15.0
    },
    "c": [7, 8, 9]           # Ortalama: (7+8+9)/3 = 8.0
}

# Sonucu hesapla
result = average_nested_dict(nested_dict)

print("Key-wise Averages:", result)  # Çıktı olarak her key'in ortalamasını gösterir

"""


def findAverages(input_dict):
    # Base case: if the dictionary is empty, return an empty dictionary
    if len(input_dict)==0:
        return {}

    # Get the last key and its values
    last_key = list(input_dict.keys())[-1]
    values = input_dict[last_key]

    # Manually calculate the sum of the values
    total = 0
    count=0
    for val in values:
        total += val
        count+=1
    # Calculate the average for the current key
    
    if count > 0:
        average = total / count
    else:
        average = 0

    # Remove the last key from the dictionary for the recursive call
    remaining_dict=input_dict.copy()
    del remaining_dict[last_key]
    # Recursively call the function for the rest of the dictionary
    rest_of_averages = findAverages(remaining_dict)

    # Add the calculated average for the current key to the result
    rest_of_averages[last_key] = average
    
    return rest_of_averages

input_dict = {
    "a": [2, 4, 6],        
    "b": [1, 3, 5],        
    "c": [10, 20],         
    "d": [15, 25],        
    "e": [7, 8, 9]         
}

print(findAverages(input_dict))


def findOverall(input_dict):
    if len(input_dict)==0:
        return 0
    else:
        first_key=list(input_dict.keys())[0]
        values=input_dict[first_key]
        total=0
        count=0
        for value in values:
            total+=value
            count+=1
        if count>0:
            average=total/count
        else:
            average=0
        rest_of_dict={}
        for k,v in input_dict.items():
            if k!=first_key:
                rest_of_dict[k]=v
        
        
        total_count=count
        total_sum=total
        for value in rest_of_dict.values():
            for val in value:
                total_sum+=val
                total_count+=1
        if total_count>0:
            return total_sum/total_count
        else:
            return average

input_dict = {
    "a": [2, 4, 6],        
    "b": [1, 3, 5],        
    "c": [10, 20],         
    "d": [15, 25],        
    "e": [7, 8, 9]         
}
print(findOverall(input_dict))