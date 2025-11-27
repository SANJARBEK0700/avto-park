"""
texnik topshiriq
Rent-Car
Class - Rent Car
Class - Car
Class - User
"""


# class RentCar:
#     def __init__(self, name, cars):
#         self.name = name
#         self.cars = []
#
#     def view_cars(self):
#         for car in self.cars:
#             print(f'Name: {car.name}, Price: {car.price}')
#
#
#     def take_rent(self):
#         print("Rent")
#
# class Car:
#     def __init__(self, model, num_plate, year, price):
#         self.model = model
#         self.num_plate = num_plate
#         self.year = year
#         self.price = price
#
#     def add_car(rent_car: RentCar):
#         model = input("Enter car name: ")
#         num_plate = input("Enter car plate number: ")
#         year = input("Enter car year: ")
#         price = input(float("Enter car price: "))
#         car = Car(model, num_plate, year, price)
#         rent_car.cars.append(car)
#
#
#
#
# class User:
#     def __init__(self, name):
#         self.name = name
#         self.number = input("Enter user number: ")
#         self.cars = []
#
#
#     def add_user(rent: RentCar):
#         name = input("Enter user name: ")
#         number = input("Enter user phone number: ")
#         def view_cars(self):
#             count = 0
#             for car in rent.cars:
#                 count += 1
#                 print(f'{count}. Name: {car.name}, Price: {car.price}')
#                 index = print(int("Enter the car index that you want to rent: "))
#                 rent.cars[index-1].append(self.car)
#
#
#
#     def give_car(rent: RentCar):
#         name = input("Enter car name: ")
#         number = input("Enter user phone number: ")
#         def view_cars(self):
#             count = 0
#             for car in rent.cars:
#                 count += 1
#                 print(f'{count}. Name: {car.name}, Price: {car.price}')
#                 index = print(int("Enter the car index that you want to rent: "))
#                 self.cars[index-1].append(rent.car)


class Car:
    def __init__(self, name, year, price_per_day):
        self.name = name
        self.year = year
        self.price_per_day = price_per_day
        self.is_rented = False


class User:
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary
        self.rented_cars = []


class RentCompany:
    def __init__(self):
        self.balance = 0
        self.cars = []
        self.users = []



    def add_car(self):
        print("\n--- Add Car ---")
        name = input("Car name: ")
        year = int(input("Car year: "))
        price = int(input("Price per day: "))

        car = Car(name, year, price)
        self.cars.append(car)
        print("Car added successfully!")

    def view_cars(self):
        print("\n--- All Cars ---")
        if not self.cars:
            print("No cars yet.")
            return

        for i, c in enumerate(self.cars, 1):
            status = "Rented" if c.is_rented else "Available"
            print(f"{i}. {c.name} ({c.year}) - {c.price_per_day}/day - {status}")

    def view_rented_cars(self):
        print("\n--- Rented Cars ---")
        count = 0
        for c in self.cars:
            if c.is_rented:
                count += 1
                print(f"{count}. {c.name} ({c.year}) - {c.price_per_day}/day")
        if count == 0:
            print("No rented cars.")

    def view_users(self):
        print("\n--- Users ---")
        if not self.users:
            print("No users registered.")
            return
        for i, u in enumerate(self.users, 1):
            print(f"{i}. {u.first_name} {u.last_name} - salary: {u.salary}")



    def register_user(self):
        print("\n--- Register User ---")
        first = input("First name: ")
        last = input("Last name: ")
        salary = int(input("Salary: "))

        user = User(first, last, salary)
        self.users.append(user)
        print("User registered!")

    def view_available_cars(self):
        print("\n--- Available Cars ---")
        available = []
        for c in self.cars:
            if not c.is_rented:
                available.append(c)

        if not available:
            print("No cars available.")
            return

        for i, c in enumerate(available, 1):
            print(f"{i}. {c.name} ({c.year}) - {c.price_per_day}/day")

    def rent_car(self):
        if not self.users:
            print("No registered users.")
            return

        print("\n--- Choose User ---")
        for i, u in enumerate(self.users, 1):
            print(f"{i}. {u.first_name} {u.last_name}")

        user_index = int(input("Select user index: ")) - 1
        user = self.users[user_index]


        available = [c for c in self.cars if not c.is_rented]
        if not available:
            print("No cars available to rent.")
            return

        print("\n--- Available Cars ---")
        for i, c in enumerate(available, 1):
            print(f"{i}. {c.name} ({c.year}) - {c.price_per_day}/day")

        car_index = int(input("Select car index: ")) - 1
        car = available[car_index]

        days = int(input("How many days? "))
        total_cost = days * car.price_per_day

        if total_cost > user.salary:
            print("User cannot afford this rent.")
            return


        car.is_rented = True
        user.rented_cars.append({"car": car, "days": days, "cost": total_cost})
        self.balance += total_cost

        print(f"Car {car.name} rented for {days} days.")

    def return_car(self):
        print("\n--- Users With Rented Cars ---")
        users_with_cars = [u for u in self.users if len(u.rented_cars) > 0]

        if not users_with_cars:
            print("No rented cars in the system.")
            return

        for i, u in enumerate(users_with_cars, 1):
            print(f"{i}. {u.first_name} {u.last_name}")

        user_index = int(input("Select user: ")) - 1
        user = users_with_cars[user_index]

        print("\n--- Cars rented by user ---")
        for i, record in enumerate(user.rented_cars, 1):
            car = record["car"]
            print(f"{i}. {car.name} ({car.year})")

        car_index = int(input("Select which car to return: ")) - 1
        record = user.rented_cars.pop(car_index)
        record["car"].is_rented = False

        print("Car returned successfully!")




def main():
    company = RentCompany()

    while True:
        print("\n=== CAR RENTAL SYSTEM ===")
        print("1. Admin panel")
        print("2. User panel")
        print("3. Exit")

        choice = input("Choice: ")

        if choice == "1":
            while True:
                print("\n--- ADMIN PANEL ---")
                print("1. Add car")
                print("2. View cars")
                print("3. View rented cars")
                print("4. View users")
                print("5. Back")

                c = input("Choice: ")

                if c == "1":
                    company.add_car()
                elif c == "2":
                    company.view_cars()
                elif c == "3":
                    company.view_rented_cars()
                elif c == "4":
                    company.view_users()
                elif c == "5":
                    break

        elif choice == "2":
            while True:
                print("\n--- USER PANEL ---")
                print("1. Register user")
                print("2. View available cars")
                print("3. Rent a car")
                print("4. Return a car")
                print("5. Back")

                c = input("Choice: ")

                if c == "1":
                    company.register_user()
                elif c == "2":
                    company.view_available_cars()
                elif c == "3":
                    company.rent_car()
                elif c == "4":
                    company.return_car()
                elif c == "5":
                    break

        elif choice == "3":
            print("Goodbye!")
            break


main()


