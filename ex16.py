from sys import argv
#the arguments that we can add on the terminal command line  
script, filename = argv
#print the file name and the rest
print ("we're going to erase %r " % filename)
print ("if you don't want that, hit CTRL-C (Ĉ).")
print ("if you do want that, hit RETURN.")
# just to write on the command line
input ("?")
#print
print ("opening the file....")
#we put the file in the variable target and we just open it the  'w' read and able to write'
target = open(filename, 'w')
#print
print ("truncating the file, bye")
#target(file) will be erase)
target.truncate()
#print
print ("Now I'm going to ask you for three lines.")
# we will be able to write on the terminal (line 1: (write here) )  ......
line1 = input ("line 1: ")
line2 = input ("line 2: ")
line3 = input ("line 3: ")
#just print
print ("I'm going to write these to the file")
#we write n the variable target (file) and this \n (next line)
target.write(f"{line1}\n{line2}\n{line3}")
#target is the file
print ("finally, it's close")
target.close()
