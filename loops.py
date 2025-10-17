fruits=['apple','banana','mango','tomato','oranges']
for i in fruits:
    print(i)

numbers=[10,20,30,40,50]
for num in numbers:
    print(numbers)

#create a list of numbers between 1 and 100
numbers=list(range(1,100))
print(numbers)

#create a list of numbers between 10 and 150
numbers=list(range(1,151))
even_numbers=[]
for i in numbers:
    if i%2==0:
        even_numbers.append(i)
print(even_numbers)

#store numbers divisinble by 5 in a list of numbers btwn 1 and 500
numbers=list(range(1,500))
num=[]
for i in numbers:
    if i%5==0:
        num.append(i)
print(num)

#creating a PIN with three attempts
correct_pin='1234'
x=list(range(1,4))
tries=3
for i in x:
    pin=input('enter your pin: ')
    if pin==correct_pin:
        print('Access granted')
        break
    else:
        remaining_tries=tries-i
        if remaining_tries==0:
            print('account blocked')
        else:
            print('reenter pin remaining attempts:', remaining_tries)