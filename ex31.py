print ("Behind the doors there's someone waiting for you.")
print ("Do you go through door #1 or door #2 ?")

door = input ("> ")

if door == "1" :
    print ("There's a dwarf named 'Yacine' who is waiting for you.")
    print ("what do you do ?")
    print ("1. Give him a kick")
    print ("2. Scream at him petit bite")
    
    dwarf = input ("> ")
    
    if dwarf == "1":
        print ("You are doing the right thing.")
        print ("He likes to be kick in the ass")
        
    elif dwarf == "2":
        print ("Yacine the dwarf will show off his petit bite")
        print ("you better run away!")
        
    else:
        print ("There's only 2 options. Dégage! ")
        
elif door == "2":
    print (" Lilian is staring at you from head to toe.")
    print ("He's thinking:  who is this mother fucker?")
    print (" What do you do?")
    print ("1. Stare at him back")
    print ("2. Pretend you saw nothing and run away")
    
    lilian = input ("> ")
    
    if lilian == "1":
        print ("Now you are playing staring contest and Lilian won")
        
    elif lilian == "2":
        print ("He's now watching your ass while you are walking away")
        print ("I would like you to slap him")
        
    else: 
        print ("Hmm! I said two options you heck !")
        
        
else: 
    print ("You don't know how to follow instructions.")
    print ("You stumble around and fall on a knife and die. Good job!")
