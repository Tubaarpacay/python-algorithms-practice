with open("newfile.txt","w") as file:

    students={}
    for i in range(3):
        studentid=input("Enter your student id:")
        name=input("Enter your name:")
        surname=input("Enter your surname:")
        grade=input("Enter your grade:")
        students[studentid]={"student name":name,"student surname":surname,"student grade":grade}
        file.write(f"{studentid}\t{name}\t{surname}\t{grade}\n")
with open("newfile.txt","r") as file:
    print(file.read())