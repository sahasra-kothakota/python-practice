import os

print('''
 _____________________
|  _________________  |
| | Pythonista   0. | |  .----------------.  .----------------.  .----------------.  .----------------. 
| |_________________| | | .--------------. || .--------------. || .--------------. || .--------------. |
|  ___ ___ ___   ___  | | |     ______   | || |      __      | || |   _____      | || |     ______   | |
| | 7 | 8 | 9 | | + | | | |   .' ___  |  | || |     /  \     | || |  |_   _|     | || |   .' ___  |  | |
| |___|___|___| |___| | | |  / .'   \_|  | || |    / /\ \    | || |    | |       | || |  / .'   \_|  | |
| | 4 | 5 | 6 | | - | | | |  | |         | || |   / ____ \   | || |    | |   _   | || |  | |         | |
| |___|___|___| |___| | | |  \ '.___.'\  | || | _/ /    \ \_ | || |   _| |__/ |  | || |  \ '.___.'\  | |
| | 1 | 2 | 3 | | x | | | |   '._____.'  | || ||____|  |____|| || |  |________|  | || |   '._____.'  | |
| |___|___|___| |___| | | |              | || |              | || |              | || |              | |
| | . | 0 | = | | / | | | '--------------' || '--------------' || '--------------' || '--------------' |
| |___|___|___| |___| |  '----------------'  '----------------'  '----------------'  '----------------' 
|_____________________|''')


def add(number_1, number_2):
    return number_1 + number_2

def subtract(number_1, number_2):
    return number_1 - number_2

def multiply(number_1, number_2):
    return number_1 * number_2

def divide(number_1, number_2):
    return number_1 / number_2


functions = {
    "+" : add,
    "-" : subtract,
    "*" : multiply,
    "/" : divide
}

number_1 = float(input("What's the first number?: "))
operation = input("+\n-\n*\n/\nPick an operation: ")
number_2 = float(input("what is the second number?: "))

answer = functions[operation](number_1, number_2)
print(f"{number_1} {operation} {number_2} = {answer}")

continue_same = input(f"Type 'y' if you want to continue with {answer}, or Type 'n' is you want to start a new calculation.  ").lower()


while continue_same == "y":
    number_1 = answer
    operation = input("+\n-\n*\n/\nPick an operation: ")
    number_2 = float(input("what is the next number?: "))
    answer = functions[operation](number_1, number_2)
    print(f"{number_1} {operation} {number_2} = {answer}")
    continue_same = input(f"Type 'y' if you want to continue with {answer}, or Type 'n' is you want to start a new calculation.  ").lower()

if continue_same == "n":
    os.system("cls")
    print('''
 _____________________
|  _________________  |
| | Pythonista   0. | |  .----------------.  .----------------.  .----------------.  .----------------. 
| |_________________| | | .--------------. || .--------------. || .--------------. || .--------------. |
|  ___ ___ ___   ___  | | |     ______   | || |      __      | || |   _____      | || |     ______   | |
| | 7 | 8 | 9 | | + | | | |   .' ___  |  | || |     /  \     | || |  |_   _|     | || |   .' ___  |  | |
| |___|___|___| |___| | | |  / .'   \_|  | || |    / /\ \    | || |    | |       | || |  / .'   \_|  | |
| | 4 | 5 | 6 | | - | | | |  | |         | || |   / ____ \   | || |    | |   _   | || |  | |         | |
| |___|___|___| |___| | | |  \ '.___.'\  | || | _/ /    \ \_ | || |   _| |__/ |  | || |  \ '.___.'\  | |
| | 1 | 2 | 3 | | x | | | |   '._____.'  | || ||____|  |____|| || |  |________|  | || |   '._____.'  | |
| |___|___|___| |___| | | |              | || |              | || |              | || |              | |
| | . | 0 | = | | / | | | '--------------' || '--------------' || '--------------' || '--------------' |
| |___|___|___| |___| |  '----------------'  '----------------'  '----------------'  '----------------' 
|_____________________|''')
    number_1 = float(input("What's the first number?: "))
    operation = input("+\n-\n*\n/\nPick an operation: ")
    number_2 = float(input("what is the second number?: "))

    answer = functions[operation](number_1, number_2)
    print(f"{number_1} {operation} {number_2} = {answer}")

    continue_same = input(f"Type 'y' if you want to continue with {answer}, or Type 'n' is you want to start a new calculation.  ").lower()