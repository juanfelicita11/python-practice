
student = {'name': 'John', 'age': 25, 'courses': ['Math', 'CompSci']}

# student['phone'] = '555-5555'
# student['name'] = 'Jane'

# Update using a library - you can modify existing variables or add new ones.
#student.update({'name':'Jane', 'age': 26, 'phone': '555-5555'})

# delite from library
#del student['age']

# you can remove something using pop but store it else where like another variable
#age = student.pop('age')

# How many keys
#print(len(student))

# Print the keys, values, keys AND values
#print(student.keys())
#print(student.values())
#print(student.items())

for key, value in student.items():
    print(key, value)
