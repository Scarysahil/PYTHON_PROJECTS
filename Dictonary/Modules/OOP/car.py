class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def start_engine(self):
        return f"The {self.year} {self.make} {self.model}'s engine has started."

    def stop_engine(self):
        return f"The {self.year} {self.make} {self.model}'s engine has stopped."
    
    def honk(self):
        return "Beep beep"

car1 = Car("Toyota", "Camry", 2020)
print(car1.start_engine())
print(car1.stop_engine())
print(car1.honk())