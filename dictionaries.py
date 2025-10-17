#creating a dictionary
my_dict={
    'name':'Austine',
    'age':25,
    'gender':'Male',
    'address':'345 kiambu'
}
print(my_dict['address'])

#adding or updating items
my_dict['city']='Nakuru'
my_dict['age']=40
my_dict['skills']=['HTML','CSS','JS','Python','Java']
print(my_dict['skills'])
print(my_dict['skills'][3])

#removing items
my_dict.pop('age')
print(my_dict)

