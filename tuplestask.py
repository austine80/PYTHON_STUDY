# 1. numbers = (10, 20, 30, 40, 50)Add 60 to the end,Replace 30 with 35.
numbers = (10, 20, 30, 40, 50)
numbers = list(numbers)
numbers[numbers.index(30)] = 35
numbers.append(60)
numbers = tuple(numbers)
print(numbers)

# 2. values = (15, 5, 30, 25, 10) arrange the elements in ascending order.
values = (15, 5, 30, 25, 10)
values = tuple(sorted(values))
print(values)

# Count occurrences of "banana",Remove all occurrences of "banana".
fruits = ("apple", "banana", "cherry", "banana", "mango", "banana")
banana = fruits.count("banana")
print(banana)

# 4. names = ("Alice", "Bob", "Charlie", "David") Reverse the order of elements using sort method.
names = ("Alice", "Bob", "Charlie", "David")
names_reversed = tuple(sorted(names, reverse=True))
print(names_reversed)
# 5. colors = ("red", "blue", "green")add "yellow" at index 1,Extend with ["purple", "orange"]
colors = ("red", "blue", "green")
colors = list(colors)
colors.insert(1, "yellow")
colors.extend(["purple", "orange"])
colors = tuple(colors)
print(colors)

