
class Material:
    def __init__(self, name: str, quantity: int, price: float):
        self.name = name
        self.__quantity = quantity
        self.price = price

    def get_quantity(self) -> int:
        return self.__quantity

    def add_stock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        self.__quantity += quantity

    def deduct_stock(self, quantity: int) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        if quantity > self.__quantity:
            raise ValueError("Insufficient stock")

        self.__quantity -= quantity

    def display(self) -> str:
        return (
            f"{self.name} | Quantity: {self.__quantity} "
            f"| Price: {self.price}"
        )

    def __str__(self) -> str:
        return self.display()


class RawMaterial(Material):
    def display(self) -> str:
        return (
            f"Raw Material: {self.name} "
            f"| Quantity: {self.get_quantity()} "
            f"| Price: {self.price}"
        )


class Product:
    def __init__(self, name: str, price: float):
        self.name = name
        self.price = price

    def display(self) -> str:
        return f"{self.name} | Price: {self.price}"

    def __str__(self) -> str:
        return self.display()
