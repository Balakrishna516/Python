print("\n-----------------WELCOME TO THE GAME-----------------")
def GAME():
    while True:
        print("\nEnter 1 for the factorial of a number")
        print("Enter 2 for the sum of natural numbers")
        print("Enter 3 for a BMI calculator")
        print("Enter 4 for the fibonacci series")
        print("Enter 5 for an ATM use case")
        print("Enter Q to quit the game")
        n = input()
        if n == '1':
            def factorial(a):
                if a == 0 or a == 1:
                    return 1
                elif a < 0:
                    return "only positive numbers to be accepted"
                else:
                    return a*factorial(a-1)
            n = int(input("Enter a value:"))
            print(factorial(n))
        elif n == '2':
            def sum_of_the_naturalnumbers(a):
                if a == 0 or a == 1:
                    return 1
                elif a<0:
                    return "only positive numbers to be accepted"
                else:
                    return a+sum_of_the_naturalnumbers(a-1)
            n = int(input("Enter a value:"))
            print(sum_of_natural(n))
        elif n == '3':
            def calculate_bmi(n):
                if n <= 0:
                    return
                for i in range(n):
                    name = input("Enter the Name: ")
                    weight = float(input("Enter the Weight in Kgs: "))
                    height = float(input("Enter the Height in Meters: "))
                    if weight > 0 and height > 0:
                        bmi = weight / (height**2)
                        if bmi < 18.5:
                            print(f"{name} --> You are Under Weight as BMI is {bmi:.2f}")
                        elif 18.5 <= bmi <= 24.9:
                            print(f"{name} --> You have Perfect Physique, BMI is {bmi:.2f}")
                        elif 25 <= bmi <= 29.9:
                            print(f"{name} --> You are  Over Weight need to Maintain Diet, BMI is {bmi:.2f}")
                        else:
                            print(f"{name} --> Obesity, BMI is {bmi:.2f}")
                    else:
                        print("Enter only +ve values")
            total_users = int(input("How many Users: "))
            calculate_bmi(total_users)
        elif n == '4':
            def fibonacci_series(n):
                if n <= 0:
                    return 0
                elif n == 1:
                    return 1
                else:
                    return fibonacci_series(n-1)+fibonacci_series(n-2)
            number = int(input("Enter a value:"))
            for i in range(number):
                print(fibonacci(i),end=" ")
            print()
        elif n == '5':
            balance = 5000
            def ATM():
                nonlocal balance
                print("\n#### ATM MENU ####")
                while True:
                    print("\n1. Check Balance")
                    print("2. Withdraw")
                    print("3. Deposit")
                    print("4. Exit")
                    choice = int(input("Enter your Choice: "))
                    if choice == 1:
                        print("Your Current Balance is:", balance)
                    elif choice == 2:
                        amount = int(input("Enter withdrawal Amount: "))
                        if amount <= 0:
                            print("Enter a valid amount")
                        elif amount > balance:
                            print("You Have Insufficient Balance")
                        else:
                            balance -= amount
                            print("Withdrawal Successful!")
                    elif choice == 3:
                        amount = int(input("Enter how much money you want to deposit : "))
                        if amount <= 0:
                            print("Enter a valid amount")
                        else:
                            balance += amount
                            print("Deposit Successful!")
                    elif choice == 4:
                        print("Thank you for using ATM!")
                        break
                    else:
                        print("Invalid Choice!")
            ATM()
        elif n == 'Q':
            break
        else:
            print("Enter only numbers from 1 to 5")
GAME()
    
