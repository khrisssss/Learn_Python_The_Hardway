from sys import argv
from os.path import exists
"arguments
script, from_file, to_file = argv
#print %s is like simple normal text that will not have (') for example
print ("Copying from %s to %s" % (from_file, to_file))

#opened the file and put it in the variable in_file
in_file = open(from_file)
# from the variable in_file it read means it is now a string and we put it in the variable indata
indata = in_file.read()
# print and count the string in the file that is in the variable indata. %d is for numbers
print (" The input file is %d bytes long" % len(indata))
#print and exist() result is TRUE or FALSE
print ("Does the output file exist ? %r" % exists(to_file))
#print
print(" Ready, hit RETURN to continue, CTRL-C to abort.")
input()
#we open the to_file and put it in th evariable out_file and be able to write on it
out_file = open(to_file, 'w')
# this is string and will be able to write but in here it copies the file
out_file.write(indata)
#print
print ("Alright, all done.")
# i opened the out_file in line 18
out_file.close()
#i opened the in_file from the line 9
in_file.close()
