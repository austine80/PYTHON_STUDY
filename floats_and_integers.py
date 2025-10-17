# Convert a float to an integer with an inbuilt function in Python
# temp = 56.8926 to 57
temp=56.8926
temp=round(temp)
print(temp)
# Convert the float below to give the results as follows
# temp = 56.8926 to 56.89 
temp=56.8926
temp=round(temp,2)
print(temp)
# Convert the float below to give the results as follows
# temp = 56.8926 to 56.893 
temp=56.8926
temp=round(temp,3)
print(temp)
# Convert the float below to give the results as follows
# temp=56.8926 to 8.926 
temp=56.8926
temp=str(temp)
temp=temp[3:7]
temp=float(temp)
temp=temp/1000

#you can also use this method to concatenate str
temp=temp[0]+'.'+temp[1:]
print(temp)
# NB: Use string  slice & concatenation, but have result as float 
