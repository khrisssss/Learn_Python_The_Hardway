def add ( a, b ):
    print (" I have %d apples and %d bananas." %(a, b))
    return a + b
    
def subtract (a,b):
    c = a + b
    print (" I bought %d bags and %d shoes. So, I have ,"
    "bought %d new items in total" %(a,b,c))
    return  c
    
grocery = add ( 10, 5)
gave = subtract ( 5, 2 ) 


print ( f" I went to the {grocery} and I gave {gave} euros to the cashier.")
