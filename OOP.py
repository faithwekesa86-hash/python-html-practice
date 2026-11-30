#creating a class
class car:    
    x = 5
    print(x)
#creating object 
my_car = car()
print(my_car.x)
class fruit:
    name = 'mango'
    color = 'yellow'
my_fruit = fruit()
print(my_fruit.name)
print(my_fruit.color)  
class country:
    name = 'kenya'
    size = 'large'
    language = 'english'
my_country = country()
print(my_country.name) 
print(my_country.size)
print(my_country.language)  

class animal:
    name = 'dog'
    color = 'brown'
    age = 5
animal1 = animal()
animal2 = animal()
animal3 = animal()
print(animal1.name)
print(animal2.color)
print(animal3.age)
class person:
    def __init__(self, name):
         self.name = name
my_person = person('john')
print(my_person.name)
class car:
    def __init__(self, name, model, color):
        self.name = name
        self.model = model
        self.color = color
my_car = car('suzuki', '2020', 'blue') 
print(my_car.name)
print(my_car.model)
print(my_car.color)  
class person:
    def __init__(self, name, age, city, country):
        self.name = name
        self.age = age
        self.city = city
        self.country = country         
my_person = person('wekesa', '24', 'gwanzu', 'china')
print(my_person.name)
print(my_person.age)
print(my_person.city)
print(my_person.country)
class Person:
  def __init__(self, name, age=18):
    self.name = name
    self.age = age

p1 = Person("Emil")
print(p1.age)
class car:
    def __init__(self, name, color):
        self.name = name
        self.color = color
    def man(self):
        print(f"i love my {self.color} {self.name}")
my_car = car("Suzuki JIMNY", "pink")
my_car.man()
class person:
    def __init__(self, name):
        self.name = name
    def greet(self):
        return "Hello " + self.name
    def book(self):
        message = self.greet()
        print(message + "! welcome to our website")
my_person = person("Faith")
my_person.book()
#adding new properties 
class person:
    def __init__(self,name):
        self.name = name 
    my_person = person("Faith")
    my_person.age = 19
    print(my_person.name)
    print(my_person.age)
#modifying class properties
class car:
    def __init__(self,name):
        self.name = name
car1 = car("Ford")
car2 = car("Mazda")
car.my_car = "Range rover"
print(car1.my_car)
print(car2.my_car) 
class Calculator:
    def add(self, a, b):
        return a + b 
    def multiply(self, a, b):
        return  a * b
calc = Calculator()
print(calc.add(5,3))
print(calc.multiply(4,7))      
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def get_info(self):
    return f"{self.name} is {self.age} years old"

p1 = Person("Tobias", 28)
print(p1.get_info())
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

  def __str__(self):
    return f"{self.name} ({self.age})"

p1 = Person("Tobias", 36)
print(p1)



  
