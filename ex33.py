def build_numbers (blahblah, step):
    i = 0
    numbers = []

    while i < blahblah:
        print ("At the top i is %d" %i)
        numbers.append(i)
        
        i = i + step
        print (" Numbers now ", numbers)
        print ("at the bottom i is %d" %i)
        
    return numbers

num1 = build_numbers(6,2)
print (num1)



