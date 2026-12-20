class BankAccount:
    def __init__(self, name, balance, pin):
        self.name = name
        self._balance = balance #protected attribute
        self.__pin = pin #private attribute
    def show_balance(self):
        print(f"{self.name}'s balance is: {self._balance}")
    def get_pin(self, pin):
        if pin == self.__pin:
            print(self.__pin, "is the correct PIN")
        else:
            print("Incorrect PIN")

b1 = BankAccount("Alice", 1000, 1234)
b1.show_balance()
b1.get_pin(1234)
