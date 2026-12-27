import sys
import time

def type_print(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.04)
    print()

balance = 0

while True:
    type_print("\n-----WELCOME TO YOUR E-WALLET-----")
    type_print("1:DEPOSIT")
    type_print("2:WITHDRAW")
    type_print("3:CHECK BALANCE")
    type_print("4:EXIT")

    choice = input("\nplease enter your choice (1,2,3or4):")

    # 1: DEPOSIT WITH PIN
    if choice == "1":
        amount = float(input("enter the amount to deposit:"))
        pin = input("please enter your 4 digit pin: ")

        if pin == "1020":
            balance = balance + amount
            type_print("DEPOSIT SUCCESSFUL!")
            print("updated balance in account:", balance)
        else:
            print("invalid pin you are directed to main display")

    # 2: WITHDRAW WITH PIN
    elif choice == "2":
        amount = float(input("enter the amount to withdraw:"))
        pin = input("please enter your 4 digit pin: ")

        if pin == "1020":
            if amount <= balance:
                balance = balance - amount
                type_print("WITHDRAW SUCCESSFUL!")
                print("updated balance in account:", balance)
            else:
                print("INSUFFICIENT BALANCE IN YOUR ACCOUNT! YOUR BALANCE IS ONLY:", balance)
        else:
            print("invalid pin you are directed to main display")

    # 3: CHECK BALANCE WITH PIN
    elif choice == "3":
        pin = input("please enter your 4 digit pin: ")

        if pin == "1020":
            print("YOUR CURRENT BALANCE IS :", balance)
        else:
            print("invalid pin you are directed to main display")

    # 4: EXIT (No PIN needed)
    elif choice == "4":
        type_print("THANKS FOR USING E-WALLET!!!!!!!!")
        break

    else:
        type_print("INVALID CHOICE! please select 1, 2, 3 or 4.")