from array import *
# ACCEPT USER INPUT
word = input("Enter  word or phrase: ")

#convert the word to lowercase and remove spaces
word = word.lower().replace(" ", "")
# CREATIVE AN ARRAY OF CHARACTERS 
char = array('u' , word)

#reverse the array 
reversed_char = array('u' , char)
reversed_char.reverse()
# check palindrome
if char == reversed_char :
    print(f"{word} is  palindrome")
else:
    print(f"{word} is not palindrome")
