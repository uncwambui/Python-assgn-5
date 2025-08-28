class Vehicle:
    def move(self) -> str:
        raise NotImplementedError("Subclasses must implement move()")


class Car(Vehicle):
    def move(self) -> str:
        return "Driving"


class Plane(Vehicle):
    def move(self) -> str:
        return "Flying"


class Boat(Vehicle):
    def move(self) -> str:
        return "Sailing"


class Bike(Vehicle):
    def move(self) -> str:
        return "Pedaling"


if __name__ == "__main__":
    fleet: list[Vehicle] = [Car(), Plane(), Boat(), Bike()]

    for v in fleet:
        # Same interface, different results — polymorphism in action
        print(f"{v.__class__.__name__}.move() -> {v.move()}")