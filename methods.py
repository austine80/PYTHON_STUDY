#1. Create a file called methods.py
#2. Declare a variable
text='  Python Programming Is Amazing and FUN   '

#3. Remove leading and trailing spaces
text=text.strip()
print(text)

#4. Convert the sytring to all lowercase
text=text.lower()
print(text)

#5. Capitalize the first letter of the string
text=text.capitalize()
print(text)

#6. Count how many times the word 'is' apears
print(text.count('is'))

#7. Replace the word 'fun' with 'Powerful'
text=text.replace('fun','Powerful')
print(text)

#8. Check if the sentence starts with 'Python'
print(text.startswith('Python'))

#9. Check if the sentence ends with '!'
print(text.endswith('!'))

#10. Check if the string 'programming' is lowercase
print(text[7:18].islower())

#11.Check if the string 'fun' is uppercase
print(text.find('fun'))
print(text[34:37].isupper())

