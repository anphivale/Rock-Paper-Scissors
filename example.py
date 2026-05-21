print("==================")
print("Area Calculator 📐")
print("==================")

print("1) Triangle")
print("2) Rectangle")
print("3) Square")
print("4) Circle")
print("5) Quit")

shape = int(input("Choose a geometric shape (1-4) or 5 for quit: \n"))
while shape != 1 or shape != 2 or shape != 3 or shape != 4 or shape != 5:
    if shape == 1:
        print("Which shape: 1")
        print()
        base = float(input("Enter the base: \n"))
        print("Base:", base)
        height = float(input("Enter the height: \n"))
        print("Height:", height)
        area = (height * base) / 2
        print("The area is", area)
        break
    elif shape == 2:
        print("Which shape: 2")
        length = float(input("Enter the length: \n"))
        width = float(input("Enter the width: \n"))
        area = length * width
        print("The area is", area)
        break
    elif shape == 3:
        print("Which shape: 3")
        side = float(input("Enter the side: \n"))
        area = side ** 2
        print("The area is", area)
        break
    elif shape == 4:
        print("Which shape: 4")
        radius = float(input("Enter the radius: \n"))
        area = 3.14 * (radius ** 2)
        print("The area is", area)
        break
    elif shape == 5:
        print("Which shape: 3")
        break
    else:
        print("Try again")
        shape = int(input("Choose a geometric shape (1-4) or 5 for quit: \n"))



class Pokemon:
    def __init__(self, entry, name, types, description, is_caught):
        self.entry = entry
        self.name = name
        self.types = types
        self.description = description
        self.is_caught = is_caught

    def speak(self):
        print(self.name * 2)

    def display_details(self):
        print("Entry Number:", self.entry)
        print("Name:", self.name)
        print("Type:", self.types)
        print("Description:", self.description)
        if self.is_caught == True:
            print("Pikachu has already been caught!")
        else:
            print("Pikachu has not been caught yet!")


bulbasaur = Pokemon(1, "Bulbasaur", ["Grass", "Poison"], "For some time after its birth, it \
  uses the nutrients that are packed into the seed on its back in order to grow.", True)

venusaur = Pokemon(3, "Venusaur", ["Grass", "Poison"], "While it basks in the sun, it can \
  convert the light into energy. As a result, it is more powerful in the summertime. to grow.", False)

charmander = Pokemon(4, "Charmander", ["Fire"], "The flame on its tail shows the \
  strength of its life-force. If Charmander is weak, the flame also burns weakly.", True)

bulbasaur.speak()
bulbasaur.display_details()

venusaur.speak()
venusaur.display_details()

charmander.speak()
charmander.display_details()


class BankAccount():
    def __init__(self, first_name, last_name, account_id, account_type, pin, balance):
        self.first_name = first_name
        self.last_name = last_name
        self.account_id = account_id
        self.account_type = account_type
        self.pin = pin
        self.balance = balance

    def deposit(self):
        money_in = float(input("На какую сумму хотите пополнить баланс? \n"))
        new_balance = float(self.balance) + money_in
        print("Остаток на вашем счете:", new_balance)

    def withdraw(self):
        money_out = float(input("Введите сумму, которую хотите снять:\n"))
        self.balance = float(self.balance) - money_out
        print("Вы сняли сумму: ", money_out)

    def display_balance(self):
        print("Ваш текущий баланс:", self.balance)


my_bank = BankAccount("Gradints", "Mary", 2345, "business", "12345", "32434356354.78")
my_bank.deposit()
my_bank.withdraw()
my_bank.display_balance()
