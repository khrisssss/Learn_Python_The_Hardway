def cheese_and_crackers(cheese_count, boxes_of_crackers):
    print ("You have %s cheeses!" % cheese_count)
    print ("You have %s boxes of crackers!" % boxes_of_crackers)
    print ("Man that's enough for a party")
    print ("Get a blanket.\n")
    
    
print ("We can just give the function numbers directly:",
cheese_and_crackers(20,30))

#i made a mistake here. i think when we create a variable it should be outside the print
print ("Or, we can use variables from our script:")
amount_of_cheese = 10  # i put 10 in variable amount_of_cheese
amount_of_crackers = 50 #50 in variable amount_of_crackers

cheese_and_crackers (amount_of_cheese, amount_of_crackers)
#im calling the def cheese_and_crackers with the variables aoc and aoc

print ("WE can even do math inside too")
cheese_and_crackers (10+20, 5+6)

print ("And we can combine the two, variables and math:",
cheese_and_crackers (amount_of_cheese + 100, amount_of_crackers + 1000))

print (" La tête de Yacine c'est comme avatar") 
cheese_and_crackers ( "bite", "Grosse")





def i_am_pretty (nationality,color):
    print ("What is your nationality %s ?" %nationality)
    print ("What is the color %s of your hair?" %color)


print ("How to know if you are pretty?")
i_am_pretty ("filipina", "black")

i_am_pretty ( "indian", "blue")







