my_set={10,20,30,40,50,40,50}
print(my_set)

#add values into a set
my_set.add(100)
print(my_set)

#remove values from a set
my_set.remove(10)
print(my_set)

#discard(doesnt give an error when you try to remove a value that is not available on the list, it ignores)
my_set.discard(100)
print(my_set)

#remove similar values
my_list=[10,20,30,20,10,30]

#convert to a set
my_list=set(my_list)

#convert back to list
my_list=list(my_list)
print(my_list)

days={'monday','tuesday','wednesday','thursday','friday'}
days.discard('friday')
days.discard('sunday')
print(days)

days.add('friday')
days.add('sunday')
print(days)
