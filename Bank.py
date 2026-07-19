def main():

    balance = 0

    if login():
        while True:
            print("Choose an option\n1. Deposit \n2. Withdraw \n3. Check Balance \n4. Exit")

            option = input("Choose an option from the menu: ")

            if option == '1':
                balance = deposit(balance)
            elif option == '2':
                balance = withdraw(balance)
            elif option == '3':
                check_balance(balance)
            elif option == '4':
                print("Thank you for using the ATM")
                break
            else:
                print("Invalid")

    else:
        print("The pin was invalid")
    

def check_balance(balance):

    print("Your balance is: R" , balance)

def deposit(balance):

    deposit_amount = float(input("Enter the amount you want to deposit: "))

    if deposit_amount > 0:
        balance += deposit_amount
        print("R", balance, " your money is successfully deposited")
    else:
        print("Error")

    return balance

def withdraw(balance):

    withdraw_amount = float(input("Enter the amount you want to withdraw"))

    if withdraw_amount > 0:
        if(withdraw_amount <= balance):
            balance -= withdraw_amount
            print("The withdrawal was successful")
        else:
            print("insuficient funds")
    else:
        print("Negative value")

    return balance

def login():
    pin = "1234"

    for i in range(3):
        enter_pin = input("Enter PIN")
        if(enter_pin == pin):
            return True
        else:
            print("Wrong pin try again")

    return False

main()
