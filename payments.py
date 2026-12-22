
"""
Go ahead and write your Google Pay class in VS Code right now! Include:

__init__ (starting balance and a secret __pin)

add_money(self, amount)

pay_money(self, amount, entered_pin)

check_balance(self, entered_pin)
"""

class Payments:
    def __init__(self, balance, pin):
        self.__balance = balance
        self.__pin = pin

    def add_money(self, amount):
        self.__balance += amount
        print(f"Added ₹{amount}. New balance: ₹{self.__balance}")

    def pay_money(self, amount, entered_pin):
        if entered_pin == self.__pin:
            if self.__balance >= amount:
                self.__balance -= amount
                print(f"Paid ₹{amount}. Remaining balance: ₹{self.__balance}")
            else:
                print(f"Insufficient Balance, your current balance is ₹{self.__balance}")
        else:
            print("You Entered Wrong PIN")


# Now create a real object and test it!
ashok_gpay = Payments(5000, 1234)
ashok_gpay.add_money(1000)          # Balance becomes 6000
ashok_gpay.pay_money(2000, 1234)    # Paid 2000, remaining 4000
ashok_gpay.pay_money(5500, 1234)     # Wrong PIN