my_tuple=(100,200,300,400,500)
print(type(my_tuple))
print(my_tuple[4])
print(my_tuple[1:4])

#immutable
#convert tuple to list using a list function
my_tuple=list(my_tuple)
print(my_tuple)

#convert back to a tuple by using the tuple function
my_tuple=tuple(my_tuple)
print(my_tuple)

#create a tumple of days of the week
days_of_the_week=('Monday','Tuesday','wednesday','thursday','friday','saturday','sunday')

#display friday
print(days_of_the_week[4])
#display tuesday to friday
print(days_of_the_week[1:4])
#change sunday to sun
days_of_the_week=list(days_of_the_week)
days_of_the_week[6]='sun'
print(days_of_the_week)

#display table
days_of_the_week=tuple(days_of_the_week)
print(days_of_the_week)