from unicodedata import digit


class Animal:
    color = 'green'
    paws = 4

Animal.paws = 2

cat = Animal()
dog = Animal()

cat.paws = 4
dog.color = 'white'

print(isinstance(cat, Animal))
print(isinstance(dog, Animal))

# print('Paws: ', Animal.paws)
# print('Paws cat: ', cat.paws)
# print('Paws dog: ', dog.paws)
# print('Color cat: ', cat.color)
# print('Color dog: ', dog.color)
print('All attr cat:', cat.__dict__)
print('All attr cat:', dog.__dict__)

# print('All attr: ', Animal.__dict__)

