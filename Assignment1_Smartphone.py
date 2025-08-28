# Class definition
class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.battery = battery

    def call(self, number):
        return f"Calling {number} from {self.model}..."

    def charge(self, amount):
        self.battery += amount
        return f"{self.model} charged to {self.battery}%."

# Inherited class
class Smartwatch(Smartphone):
    def __init__(self, brand, model, battery, strap_color):
        super().__init__(brand, model, battery)
        self.strap_color = strap_color

    def track_steps(self, steps):
        return f"{self.model} tracked {steps} steps!"

# Objects
phone = Smartphone("Samsung", "Galaxy S23", 80)
watch = Smartwatch("Apple", "Watch Series 9", 60, "White")

print(phone.call("123456789"))
print(watch.track_steps(5000))
print(watch.charge(20))