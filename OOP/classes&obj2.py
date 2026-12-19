class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year
    def display_info(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
        print("Year:", self.year)
    #method
    def start_engine(self):
        print(f"The engine of the {self.brand} {self.model} is starting.")

car1 = Car("Toyota", "Camry", 2020)
car2 = Car("Honda", "Civic", 2021)
car1.display_info()
car1.start_engine()
car2.display_info()
car2.start_engine()
