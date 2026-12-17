def add(a,b):
    return a+b

def addWithVariableArgs(*args):
    sum=0
    for i in range (0,len(args)):
        sum+=args[i]

    return sum