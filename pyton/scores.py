"""
with open("scores.txt","r") as file:
    lines=file.readlines()
with open("averagas.txt","w") as outputFile:
    for line in lines:
        linearr=line.strip().split(",")
        name=linearr[0]
        midterm=float(linearr[2])
        final=float(linearr[4])
        average=midterm*0.4 + final*0.6
        outputFile.write(f"Student name:{name}\tAverage:{average:.2f}\n")
with open("averagas.txt","r") as outputFile:
    print(outputFile.read())    

"""

with open("scores.txt","r") as file :
    lines=file.readlines()
total_sum=0
total_grades=0
with open("total_averages.txt","w") as outputFile:
    for line in lines:
        linearr=line.strip().split(",")
        grades=linearr[1:]
        
        for grade in grades:
            total_sum+=int(grade)
            total_grades+=1
        if total_grades>0:
            average=total_sum/total_grades
        else:
            average=0
    outputFile.write(f"Total  is {total_sum}\tAverage is {average:.2f}\n")  

with open("scores.txt","r") as file:
    lines=file.readlines()
with open("averagas.txt","w") as outfile:
    sum=0   
    for line in lines:
        linearr=line.strip().split(",")
        indexnumber=len(linearr) -1
        name=linearr[0]
        midterm1=float(linearr[1])
        midterm2=float(linearr[2])
        quiz=float(linearr[3])
        final=float(linearr[4])
        sum+=midterm1*0.2+midterm2*0.2+quiz*0.1+final*0.5
        average=sum/indexnumber 
        outfile.write(f"Name:{name}\tAverage:{average}\n")
