# Dictionaries store data as key -> value pairs, looked up by key.

# ---------- Creating a Dictionary ----------
person = {'years_worked': [2019, 2020, 2021]}

employees = [
    {
        'name': 'Ana',
        'age': 28,
        'city': 'Cork',
        'is_employee': True,
        'years_worked': [2019, 2020, 2021],
    },
    {
        'name': 'Brian',
        'age': 38,
        'city': 'London',
        'is_employee': True,
        'years_worked': [2020, 2021, 2022],
    },
]

print(employees[0]['is_employee'])

empty = {}  # an empty dictionary

print(person)  # {'name': 'Ana', 'age': 28, 'city': 'Cork'}
print(len(person))  # 3  -> number of pairs

# ---------- Accessing Values ----------
# Use the key in square brackets, like an index but with a name.
print(person['name'])  # Ana
print(person['age'])  # 28

# get() returns None (or a default) instead of an error for missing keys
print(person.get('job'))  # None
print(person.get('job', 'unknown'))  # unknown

# ---------- Adding & Changing ----------
person['job'] = 'analyst'  # new key -> adds it
person['age'] = 29  # existing key -> updates it
print(person)  # {... 'age': 29, ... 'job': 'analyst'}

# ---------- Removing ----------
# removed = person.pop('city')  # remove by key, returns the value
print(removed)  # Cork
del person['job']  # delete a key
print(person)  # {'name': 'Ana', 'age': 29}

# ---------- Keys, Values, Items ----------
scores = {'maths': 90, 'english': 75}
print(list(scores.keys()))  # ['maths', 'english']
print(list(scores.values()))  # [90, 75]
print(list(scores.items()))  # [('maths', 90), ('english', 75)]

# ---------- Checking Keys with 'in' ----------
# 'in' checks the KEYS of a dictionary -> True or False
print('maths' in scores)  # True
print(90 in scores)  # False  (90 is a value, not a key)

if 'english' in scores:
    print('English score:', scores['english'])  # English score: 75

# ---------- Nested Dictionaries ----------
# Values can be dictionaries (or lists) themselves.
employees = {
    'e01': {'name': 'Ben', 'role': 'analyst'},
    'e02': {'name': 'Cara', 'role': 'engineer'},
}
print(employees['e01'])  # {'name': 'Ben', 'role': 'analyst'}
print(employees['e02']['name'])  # Cara

# A dictionary holding a list
report = {
    'title': 'Q1',
    'tags': ['draft', 'internal'],
}
print(report['tags'][0])  # draft

# ---------- Putting It Together ----------
inventory = {'apples': 5, 'pears': 2}
inventory['apples'] += 3  # update using the current value
inventory['bananas'] = 6  # add a new item

if 'pears' in inventory:
    del inventory['pears']

print(inventory)  # {'apples': 8, 'bananas': 6}
print(f'{len(inventory)} products, apples: {inventory["apples"]}.')
# 2 products, apples: 8.
