
class Room:
    def __init__(self, room_no, price):
        self.room_no = room_no
        self.__price = price

    def get_price(self):
        return self.__price

    def set_price(self, price):
        if price > 0:
            self.__price = price
        else:
            print("Invalid price")


class Hotel:
    def __init__(self):
        self.rooms = []

    def add_room(self, room):
        self.rooms.append(room)

    def display_rooms(self):
        for r in self.rooms:
            print("Room:", r.room_no)
            print("Price:", r.get_price())

    def calculate_bill(self, room_no, days):
        for r in self.rooms:
            if r.room_no == room_no:
                total = r.get_price() * days

                if total > 5000:
                    total = total - (total * 0.10)

                print("Total Bill:", total)
                return

        print("Room not found")


# Main Program
h = Hotel()

n = int(input("Enter number of rooms: "))

for i in range(n):
    room_no = int(input("Enter room number: "))
    price = float(input("Enter room price: "))

    r = Room(room_no, price)
    h.add_room(r)

h.display_rooms()

room_no = int(input("Enter room number for booking: "))
days = int(input("Enter number of days: "))

h.calculate_bill(room_no, days)
