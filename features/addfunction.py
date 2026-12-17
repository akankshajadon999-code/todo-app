def add(a,b):
    return a+b

def addWithVariableArgs(*args):
<<<<<<< HEAD
    return 0
=======
    s=0
    for i in range (0,len(args)):
        s+=args[i]

    return s
>>>>>>> f5c4752 (Core: square and subc)
