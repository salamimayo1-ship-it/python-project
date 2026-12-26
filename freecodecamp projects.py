"""#user configuration setting

def add_setting(test_settings, key_value):
    key = key_value[0].lower()
    value = key_value[1].lower()
    if key not in test_settings.keys():
        test_settings[key] = value
        response = f"Setting '{key}' added with value '{value}' successfully!"
    else:
        response = f"Setting '{key}' already exists! Cannot add a new setting with this name."
    return response

def update_setting(test_settings, key_value):
    key = key_value[0].lower()
    value = key_value[1].lower()
    if key in test_settings.keys():
        test_settings[key] = value
        response = f"Setting '{key}' updated to '{value}' successfully!"
    else:
        response = f"Setting '{key}' does not exist! Cannot update a non-existing setting."
    return response

def delete_setting(test_settings, key):
    key = key.lower()
    if key in test_settings:
        test_settings.pop(key)
        response = f"Setting '{key}' deleted successfully!"
    else:
        response = "Setting not found!"
    return response

def view_settings(test_settings):
    response = "Current User Settings:\n"
    if not test_settings:
        return "No settings available."

    for key, value in test_settings.items():
        response += f"{key.capitalize()}: {value}\n"
    return response

def main():
    print("Welcome! The configuration manager")
    print("1. Add \n"
          "2. Update \n"
          "3. Delete \n"
          "4. View \n"
          "5. Exit")
    print()
    test_settings = {"theme": "light", "notifications": "enabled"}
    while True:
        user = input("what setting do you want to manage: ").strip()

        if user == "1":
            key = input("Add setting: ").strip()
            value = input("Add value: ").strip()
            key_value = (key, value)
            print(add_setting(test_settings, key_value))
        elif user == "2":
            key = input("update setting: ").strip()
            value = input("update value: ").strip()
            key_value = (key, value)
            print(update_setting(test_settings, key_value))
        elif user == "3":
            key = input("deleting setting: ").strip()
            print(delete_setting(test_settings, key))
        elif user == "4":
            print(view_settings(test_settings))
        elif user == "5":
            print("Bye")
            quit()
        else:
            print("Invalid input")

if __name__ == "__main__":
    main() """

#Budget app
"""class Category:
    def __init__(self, name):
        self.name = name
        self.ledger = []
        
    def get_balance(self):
        return sum(ledger["amount"] for ledger in self.ledger)

    def withdraw(self, amount, description=""):
        if self.check_funds(amount):
            transaction = {"amount": -amount, "description": description}
            self.ledger.append(transaction)
            return True
        else:
            return False

    def check_funds(self, amount):
        if amount <= self.get_balance():
            return True
        else:
            return False

    def deposit(self, amount, description=""):
        transaction = {"amount":amount, "description":description}
        self.ledger.append(transaction)

    def transfer(self, amount, other_category):
        if self.withdraw(amount, f"Transfer to {other_category.name}"):
            other_category.deposit(amount, f"Transfer from {self.name}")
            return True
        else:
            return False

    def create_spend_chart(self, categories):
        output = "Percentage spent by category \n"
        total_withdrawals = 0
        total_withdrawal = []
        percentages = []

        #getting withdrawals value
        for objects in categories:
           category_withdrawal = 0
           for ledger in objects.ledger:
               if ledger["amount"] < 0:
                    category_withdrawal += abs(ledger["amount"])
           total_withdrawal.append(category_withdrawal)
           total_withdrawals += category_withdrawal
        #Calculation of percentage
        for withdrawal in total_withdrawal:
            if total_withdrawals == 0:
                percentages.append(0)
                #print("Can not be divided by zero")
            else:
                percentage = (withdrawal / total_withdrawals) * 100
                percentage = percentage//10 * 10
                percentages.append(percentage)

        #graphical display vertically
        for y in range(100, -1, -10):
            output += f"{y:>3}|"
            #print(f"{y:>3}|", end="")
            for percentage in percentages:
                if y <= percentage:
                    output += " o "
                else:
                    output += "   "
            output += " \n"
        #graphical display horizontally
        output += ("    " + "-" * (len(categories) * 3 + 1) + " \n")
        max_length = max((len(category.name) for category in categories), default=0)

        for x in range(max_length):
            output += "     "
            for category in categories:
                if x < len(category.name):
                    output += category.name[x] + "  "
                else:
                    output += "   "
            if x < max_length:
                output += "\n"
        return output

    def __str__(self):
        output = f"{self.name:*^30} \n"
        for ledger in self.ledger:
           output += f"{ledger['description'][:23]:<23} {ledger['amount']:>7.2f}\n"
        output += f"Total: {self.get_balance()}"
        return output

if __name__ == "__main__":
    try:
        print("Welcome to ATOM-Buldget app")
        category_name = {}
        user = input("Enter a category: ").strip().title()
        if user not in category_name:
            category_name[user] = Category(user)
        category = category_name[user]

        print("
              1. check balance
              2. Deposit
             3. Withdraw
              5. Total transaction
             6. Display chart bar
             7. Quit
              ")
        while True:
            print()
            user = input("Select an option: ")
            match user:
                case "1":
                    print("check if your money is up to the amount you enter")
                    amount = float(input("Enter amount to check: "))
                    if amount <= 0:
                        print("Enter positive number")
                        continue
                    print("Sufficient Balance☺" if category.check_funds(amount) else "Insufficient Balance😓" )

                case "2":
                    description = input("Enter description(optional): ")
                    amount = float(input("Enter amount to deposit: "))
                    if amount <= 0:
                        print("Enter positive number")
                        continue
                    category.deposit(amount, description)
                    print("Deposited Successfully")
                case "3":
                    amount = float(input("Enter amount to withdraw: "))
                    description = input("enter description(Optional): ")
                    if amount <= 0:
                        print("Enter positive number")
                        continue
                    print("Withdrawn Successfully☺" if category.withdraw(amount, description) else "Insufficient Balance😓" )

                case "4":
                    while True:
                        user = input("Enter category: ").strip().title()
                        if user not in category_name:
                            category_name[user] = Category(user)
                        other_category = category_name[user]
                        if other_category == category:
                            print("Cannot transfer to the same category")
                            continue
                        break
                    amount = float(input("Enter amount to transfer: ").strip())
                    print("Transfer successful☺" if category.transfer(amount, other_category) else "Insufficient fund😓" )

                case "5":
                    print()
                    print(category)

                case "6":
                    categories = list(category_name.values())
                    print(category.create_spend_chart(categories))

                case "7":
                    #quit("Bye, Thanks for patronizing")
                    print("Bye, Thanks for patronizing")
                    break

                case _:
                    print("Invalid selected")
                    continue

    except ValueError as e:
        print("Value error:", e) 
"""
"""
#Build a Polygon area calculator
from math import pow, sqrt

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @property
    def set_width(self):
        return self.width

    @set_width.setter
    def set_width(self, new_width):
        self.width = new_width
        return self.width

    @property
    def set_height(self):
        return self.height

    @set_height.setter
    def set_height(self, new_height):
        self.height = new_height
        return self.height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)

    def get_diagonal(self):
        return sqrt(pow(self.width, 2) + pow(self.height, 2))

    def get_picture(self):
        output = ""
        if self.width > 50 or self.height > 50:
            return "Too big for picture."
        for i in range(self.height):
            output += '*' * self.width + '\n'
        return output

    def get_amount_inside(self, shape):
        return (self.width // shape.width) * (self.height // shape.height)

    def __repr__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

class Square(Rectangle):
    def __init__(self, side):
        super().__init__(side, side)

    def set_width(self, side):
        self.width = side
        self.height = side

    def set_height(self, side):
        self.width = side
        self.height = side

    def set_side(self, side):
        self.width = side
        self.height = side

    def __repr__(self):
        return f"Square(side={self.width})"

print(Rectangle(15, 10).get_amount_inside(Square(5)))
#Hass Table
class HashTable:
    def __init__(self):
        self.collection = {}

    def hash(self, string):
        hashed_value = 0
        for letter in string:
            hashed_value += ord(letter)
        return hashed_value

    def add(self, key, value):
        hashed_value = self.hash(key)
        if hashed_value not in self.collection:
            self.collection[hashed_value] = {}
        self.collection[hashed_value][key] = value

    def remove(self, string):
        hashed_value = self.hash(string)
        if hashed_value in self.collection:
            if string in self.collection[hashed_value]:
                del self.collection[hashed_value][string]
                if not self.collection[hashed_value]:
                    del self.collection[hashed_value]

    def lookup(self, string):
        hashed_value = self.hash(string)
        if hashed_value in self.collection:
            return self.collection[hashed_value].get(string)
        return None

ht = HashTable()
ht.add('goft', 'sport')

#Binaarry search
def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= len(arr):
        mid = (low + high) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1
print(binary_search([1, 2, 3, 5, 7], 8))
"""
"""
#bi-secton search

def square_root_bisection(number, tolerance=0.01, max_num_of_itr=50):
    low = 0
    high = max(1, number)
    if number < 0:
        raise ValueError("Square root of negative number is not defined in real numbers")
    if number == 0 or number == 1:
        print(f"The square root of {number} is {number}")
        return number
    for i in range(max_num_of_itr):
        mid = (low + high) / 2
        mid_square = mid * mid
        mid_difference = high - low

        if mid_square == number or mid_difference <= tolerance:
            print(f"The square root of {number} is approximately {mid}")
            return mid

        elif mid_square > number:
            high = mid

        else:
            low = mid
    print(f"Failed to converge within {max_num_of_itr} iterations")
    return None

print(square_root_bisection(4))
"""

#merge and sort
def merge_sort_number(array):
    if len(array) <= 1:
        return array
    mid = len(array) // 2
    left_part = merge_sort_number(array[:mid])
    right_part = merge_sort_number(array[mid:])
    sorted_num = []
    i = 0
    j = 0

    while i < len(left_part) and j < len(right_part):
        if left_part[i] < right_part[j]:
            sorted_num.append(left_part[i])
            i += 1
        else:
            sorted_num.append(right_part[j])
            j += 1
    sorted_num.extend(left_part[i:])
    sorted_num.extend(right_part[j:])

    return sorted_num

print(merge_sort_number([2, 4, 1, 5, 3]))
