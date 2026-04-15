from sys import argv

script, filename = argv

txt = open(filename)     ### no output with just this 

print (txt.read())

print (" Print the file again:")
file_again = input ("type here: ")

txt_again = open(file_again)
print (txt_again.read())
