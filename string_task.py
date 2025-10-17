text = "  JOHn  ."
text=text.lower()
print(text)
text=text.replace('.','')
print(text)
text=text.strip()
print(text)

#sentence_one = “The Dog Breed is German Shepherd” only display “Breed is German”
sentence_one = "The Dog Breed is German Shepherd"
result_one = sentence_one[8:24]
print(result_one)

#sentence_two = “Defeats for the Clinton forces, this was her moment of triumph” only display “Clinton forces”
sentence_two = "Defeats for the Clinton forces, this was her moment of triumph"
result_two = sentence_two[16:31]
print(result_two)

 
#“The lazy dog; ran so fast; it hit the wall.” 
sentence = "The lazy dog; ran so fast; it hit the wall."
parts = sentence.split(";")
print(len(parts))

#first_name="  Joh.n"  last_name="   Do,e" Clean up and display Full name i.e John Doe
first_name = "  Joh.n"
last_name = "   Do,e"
clean_first = first_name.strip().replace(".", "").capitalize()
clean_last = last_name.strip().replace(",", "").capitalize()
full_name = f"{clean_first} {clean_last}"
print(full_name)

#Having the string r = '["E","W","C"]' #Manipulate it to display EWC
r = '["E","W","C"]'
r=r.replace(',','')
r=r.replace('"','')
r=r.replace('[','')
r=r.replace(']','')
print(r)
