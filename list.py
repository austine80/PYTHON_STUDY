students=['Alex',' Mike','Mary','Ivy','Brian']
#if i want to display Alex
print(students[0])

#slicing- extracting a part of a list
print(students[1:4])

#list of fruits
fruits=['Mango','Banana','Apple','Oranges','Tomato']
#Display the type of fruits
print(type(fruits))
#Display Apple
print(fruits[2])
#display apple and oranges
print(fruits[2:4])
#update apple to lemom
fruits[2]='lemon'
print(fruits)

my_list=['Alex','Shaw',[10,20,[1,2,3,4,5,6],40],100,199.26,False,True]
print(my_list[2][2][4])

#in operator use to check membership (returns boolean)
print('Alex' in my_list)

colors=['red','yellow','blue','purple']
#update yellow to green
colors[1]='green'
print(colors)

info=['john','doe',[5,10,[100,200,300],20],55.5,True]
#display 20
print(info[2][3])
