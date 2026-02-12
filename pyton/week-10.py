def divHelper(a,b):
    if type(a)!=int or type(b)!=int:
        raise TypeError("You cannot divide non integer")
    if b==0:
        raise ZeroDivisionError("You cannnot no divide a number to zero")
    if a<b:
        return 0

    return divHelper(a-b,b)


def div(a,b):
    try :
        return divHelper(a,b)
    except Exception as e:
        return e
    

    if a<0 or b<0:
        a=abs(a)
        b=abs(b)
        return -(div(a-b,b) +1)
    if a<b:
        return 0
   
    return div(a-b,b)+1

     
    

print(div(12,0))


