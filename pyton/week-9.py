

grades={
    "Sefa":100,
    "Egemen":100,
    "Ali":0,
    "Egemen":50

}
#value yerine fonksiyon koyabiliriz.
#print(grades["Egemen"])
#print(grades["Mehmet"]) #key error
#print(grades)   #egemen update oldu hata vermez.
"""
for key in grades.keys():
    print(f"{key}\t{grades[key]}")
"""
"""
for item in grades.items():
    print(f"{item[0]}\t{item[1]}")

"""
"""
for key,value in grades.items():
    print(f"{key}\t{value}")
    #print(f"{key}\r{value}")
"""

grades={
    "Sefa":{
        "Quiz1":50,
        "Quiz2":70,
        "Assignment":100,
    },
    "Ali":{
       "Quiz":100,
       "Quiz2":100,
       "Assignment":100,
    }
}

for k1,v1 in grades.items():
    average=0
    for k2,v2 in v1.items():
        if k2=="Quiz1" or k2=="Quiz2":
            average+=v2*0.2
        elif k2=="Assignment":
            average+=v2*0.6
    v1["average"]=average
    v1.update({"average":average})
    
print(grades)
"""
with open("grades.csv",'w') as grade_file:
    grade_file.write("Name\t")
    
    for k1,v1 in grades.items():
        key_list=list(v1.keys())
        for i in range(len(key_list)):
            if i==len(key_list) -1:
                grade_file.write(f"{key_list[i]},")
            grade_file.write(f"{key_list[i]}",)
        else:
            grade_file.write(f"{key_list}")
        break
    grade_file.write("\n")
    
    for k1,v1 in grades.items():
        for key in grades.keys():
            grade_file.write(f"{k1},")
            value_list=list(v1.values())
        for i in range(len(value_list)):
            if i==len(value_list) -1: 
                grade_file.write(f"{v2}")
            else:
                grade_file.write(f"{value_list[i]}",)         
            grade_file.write(f"{value_list[i]},")

        grade_file.write("\n")



"""