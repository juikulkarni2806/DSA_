
class PaymentFailed(Exception):
    pass


class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.__price = price
        self.quantity = quantity

    def get_price(self):
        return self.__price

    def set_price(self, price):
        if price > 0:
            self.__price = price
        else:
            print("Invalid price")


class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def display_products(self):
        for p in self.products:
            print(p.name, p.get_price(), p.quantity)

    def calculate_total(self):
        total = 0

        for p in self.products:
            total = total + (p.get_price() * p.quantity)

        if total > 5000:
            total = total - (total * 0.10)

        return total


class Payment:
    def make_payment(self, amount, balance):
        try:
            if balance < amount:
                raise PaymentFailed("Insufficient Balance")

            print("Payment Successful!")
            print("Amount Paid:", amount)

        except PaymentFailed as e:
            print("Payment Error:", e)


# Main Program
cart = ShoppingCart()

n = int(input("Enter number of products: "))

for i in range(n):
    name = input("Enter product name: ")
    price = float(input("Enter product price: "))
    quantity = int(input("Enter quantity: "))

    p = Product(name, price, quantity)
    cart.add_product(p)

print("\nShopping Cart:")
cart.display_products()

total = cart.calculate_total()

print("\nFinal Amount:", total)

balance = float(input("Enter available balance: "))

payment = Payment()
payment.make_payment(total, balance)
