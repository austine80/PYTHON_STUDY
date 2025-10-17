mixed_data = {
    'name': 'Alex',
    'age': '35',
    'height': 5.9,
    'is_employed': True,
    'hobbies': ['cycling', 'reading'],
    'spouse': None,
    'address': {
        'city': 'san fransisco',
        'zip':'94107',
        'coordinates':(37.7749,-122.4194)
        },
        'skills':{
            'programming':['python','javascript',],
            'tools':['Git','Docker']

        }
}
#1. display zip
print(mixed_data['address']['zip'])

#2. display Docker
print(mixed_data['skills']['tools'][1])

#3. add country key to address
mixed_data['address']['country'] = 'Kenya'
print(mixed_data['address'])

#4. add -400.123 to coordinates
mixed_data['address']['coordinates'] = mixed_data['address']['coordinates'] + (-400.123,)
print(mixed_data['address']['coordinates'])

#5. update spouse to Jane
mixed_data['spouse'] = 'Jane'
print(mixed_data['spouse'])

#6. add a skill experience to skills as a list of values 'google,microsoft,meta'
mixed_data['skills']['experience'] = ['google', 'microsoft', 'meta']
print(mixed_data['skills'])

