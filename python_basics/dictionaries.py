# Create a dictionary
person = {
    'first_name': 'John',
    'last_name': 'Doe',
    'age': 30,
}
print(person, type(person))

# Useing constructors
person2 = dict(first_name='Sara', last_name='Williams', age=25)
print(person2, type(person2))

print(person['first_name'])

# Copy dict
person3 = person.copy()
person3['city'] = 'Boston'

print(person3)