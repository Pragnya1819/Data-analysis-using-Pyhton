class Animal:
    def _init_(self,name):
        self.name = name
    def eat(self):
        print(f"{self.name} is eating.")
class dog(Animal):
    def bark(self):
        print(f"{self.name} is barking.")
class cat(Animal):
    def meow(self):
        print(f"{self.name} is meowing.")
#example usage
dog=dog("buddy")
cat=cat("whiskers")
dog.eat()
dog.bark()
cat.eat()
cat.meow()
