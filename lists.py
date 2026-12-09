# Lists store multiple values in a single ordered variable.

list1 = []
# print(type(list1))

# Creating a List ----------
fruits = ['apple', 'banana', 'cherry']
numbers = [4, 8, 15, 16, 23]

mixed = ['text', 10, True, 3.5]  # a list can hold any types
empty = []  # an empty list

print(fruits)  # ['apple', 'banana', 'cherry']
print(len(numbers))  # 5  -> len() gives the number of items
print()

for num in numbers:
    print(num * 2)

print()
# Indexing ----------
# Positions start at 0. Negative numbers count from the end.
print(fruits[0])  # apple   -> first item
print(fruits[2])  # cherry  -> third item
print(fruits[-1])  # cherry  -> last item

# Change an item by assigning to its index
fruits[1] = 'blueberry'
print(fruits)  # ['apple', 'blueberry', 'cherry']

numbers = [4, 8, 15, 16, 23]

# Slicing ----------
# list[start:stop] -> the stop index is not included
print(numbers[1:4])  # [8, 15, 16]
print(numbers[:3])  # [4, 8, 15]    -> from the start
print(numbers[2:])  # [15, 16, 23]  -> to the end
print(numbers[-2:])  # [16, 23]      -> last two
print(numbers[::2])  # [4, 15, 23]   -> every second item

# List Methods ----------
# Methods are actions you call on the list with a dot.
tasks = ['email', 'report']

tasks.append('call')  # add to the end
print(tasks)  # ['email', 'report', 'call']

tasks.insert(1, 'meeting')  # add at a position
print(tasks)  # ['email', 'meeting', 'report', 'call']

tasks.remove('report')  # remove by value
print(tasks)  # ['email', 'meeting', 'call']

last = tasks.pop()  # remove and return the last item
print(last)  # call
print(tasks)  # ['email', 'meeting']

scores = [50, 90, 70, 20]
scores.sort()  # sort in place, ascending
print(scores)  # [20, 50, 70, 90]
scores.reverse()  # flip the order
print(scores)  # [90, 70, 50, 20]

print(scores.count(70))  # 1  -> how many times 70 appears
print(scores.index(50))  # 2  -> position of the first 50


# Containment with 'in' ----------
# Check whether a value exists in the list -> gives True or False
print('apple' in fruits)  # False  (we replaced it earlier)
print('blueberry' in fruits)  # True
print(99 in numbers)  # False

# Combines naturally with if/else from earlier topics
if 'cherry' in fruits:
    print('We have cherries.')  # We have cherries.
else:
    print('No cherries.')

# Nested Lists ----------
# A list can hold other lists. Handy for rows and tables.
grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9],
]

grid2 = [[], [], []]

print(grid[0])  # [1, 2, 3]  -> the first row
print(grid[1][2])  # 6          -> row 1, then item 2 of that row

people = [
    ['Ana', 28],
    ['Ben', 35],
]
print(people[1][0])  # Ben

# Advanced: List Comprehensions ----------
# A compact way to build a new list from an existing one.
# Pattern: [expression for item in list]
nums = [1, 2, 3, 4, 5]

doubled = [n * 2 for n in nums]
print(doubled)  # [2, 4, 6, 8, 10]

# Add a condition on the end to filter items
evens = [n for n in nums if n % 2 == 0]
print(evens)  # [2, 4]
# Doing this without a comprehension needs a loop (next topic).
# Don't worry if it feels dense yet, it's optional for now.

# Putting It Together ----------
basket = ['milk', 'bread', 'eggs']
basket.append('butter')

if 'bread' in basket:
    basket.remove('bread')

print(basket)  # ['milk', 'eggs', 'butter']
print(f'{len(basket)} items, first is {basket[0]}.')  # 3 items, first is milk.
