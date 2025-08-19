from abc import ABC , abstractmethod

class animal(ABC):
    @abstractmethod
    def move(self):
        pass

class dog(animal):
    def move(self):
        print("I can bark")

class Lion(animal):
    def move(self):
        print("I can roar")

class human(animal):
    def move(self):
        print("I can walk and run")

class snake(animal):
    def move(self):
        print("I can crawl")
        
d=dog()
d.move()
l=Lion()
l.move()
h=human()
h.move()
s=snake()
s.move()