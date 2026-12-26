#Budget app
class Category:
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

        print("""
              1. check balance
              2. Deposit
             3. Withdraw
              5. Total transaction
             6. Display chart bar
             7. Quit
              """)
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

