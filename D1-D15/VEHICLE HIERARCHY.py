class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self._year = year
        self.__running = False   

    def __str__(self):
        return f"{self.model},{self.brand},{self._year},{self.__running}"

    @property               # 🔹 ADDED: property to safely expose _year as year
    def year(self):         # 🔹 ADDED: so self.year can be used in Car.__str__
        return self._year

    def start(self):
        if not self.__running:
            self.__running = True
            print(f"{self} [started].")
        else:
            print(f"{self} is [already running.]")

    def stop(self):
        if self.__running:
            self.__running = False
            print(f"{self} [stopped].")
        else:
            print(f"{self} is already off.")

    def move(self):
        print("Vehicle is Moving")


class Car(Vehicle):
    def __init__(self, brand, model, year, doors):
        super().__init__(brand, model, year)
        self.doors = doors
        self.__fuel_level = 100  # private

    @property
    def fuel_level(self):
        return self.__fuel_level
    
    @fuel_level.setter
    def fuel_level(self, value):
        # 🔹 CHANGED: better validation (no negative fuel, raise error instead of silently ignoring)
        if value < 0:
            raise ValueError("Fuel level cannot be negative")
        self.__fuel_level = value
    
    def move(self):
        super().move()
        print("Vehicle is Car")
       
    def __str__(self):
        # 🔹 CHANGED: now self.year works because of the @property in Vehicle
        return f"CAR: {self.brand},{self.model}<{self.year},{self.doors}>"

class Bike(Vehicle):
    def __init__(self, brand, model, year, tyres):
        super().__init__(brand, model, year)
        self.__tyres = tyres #prinate
        self.__air= 100  # private
    def move(self):
        print("Bike on move")
    def __str__(self):
        print("will retun main class str func")
        return super().__str__()
    @property
    def air(self):
        return self.__air
    @air.setter
    def air(self,value):
        if value>0:
            self.__air=value  
        
# 🔹 MOVED: these lines were inside the Car class before (which is wrong).
# They must be OUTSIDE the class definition so Car is fully defined first.
v = Vehicle("HONDA", "JAAP", 2023)
c = Car("TOYOTA", "SUDAN", 2020, 4)
print(v)
print(c)
v.start()
c.start()
c.fuel_level = 80
print(c.fuel_level)
v.move()
c.move()
c.stop()
v.stop()
print(v.year)
print(c.year)
print(v._Vehicle__running)
# print(v.__running) private cant be accesed like this
print("-"*20)
b=Bike("kawasaki","ninga",2005,2)
print(b)
print(b.air)
b.air=20
print(b.air)
# print(b.__tyres)
b.move()
b.start()
b.stop()
b.stop()
b.start()
b.start()
print(b._Vehicle__running)     #callinf private attribute