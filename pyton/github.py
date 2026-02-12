"""
schools = {
    "geometry": {
        "coordinates": [
            -81.50572799999999, 
            39.21675500000001
        ], 
        "type": "Point"
    }, 
    "properties": {
        "address": "300 Campus Drive, Parkersburg, WV 26104", 
        "marker-color": "#3F3040", 
        "marker-symbol": "circle", 
        "name": "West Virginia University at Parkersburg"
    }, 
    "type": "Feature"
}
coordinates=schools["geometry"]["coordinates"]
print(coordinates)
""" 
"""
kisi={"isim":"Ali","yas":20,"cinsiyet":"m","hobiler":["Sinema","Konser","Yazılım"]}
for x in kisi:
    print(kisi[x]) #bu şekilde valuelara ulaşabiliyoruz.

print(kisi.keys())
print(kisi.values())
print(kisi.items())


for k in kisi.items():
    print(k) #key value şeklinde çıktı veriyor.

for k ,v in kisi.items():
    print(k,v)
"""

sozluk={"kisi1":{
    "isim":"Tuba",
    "yas":20,
    "eposta":"jhfkbb",
    "phone":12332
},
"kisi2":{
    "isim":"irem",
    "yas":22,
    "eposta":"jhfşab",
    "phone":12398,
}}

print(sozluk["kisi1"]["yas"]) #20 cevabını verir.
print(sozluk["kisi2"]["phone"]) #12398 cevabınıı verir.       