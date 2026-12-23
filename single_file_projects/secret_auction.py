import os
print('''
                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                         /_________\
                         `'-------'`
                       .-------------.
                      /_______________\                                  ''')

bids_info = {}

print("\nwelcome to the silent auction\n")
name = input("What is your name?:  ")
bid = int(input("What is your bid?:  $"))
anyone_else = input("Are there any other bidders?Type yes or no:  ").lower()
bids_info[name] = bid

while anyone_else == "yes":
    os.system("cls")
    name = input("What is your name?:  ")
    bid = int(input("What is your bid?:  $"))
    anyone_else = input("Are there any other bidders?Type yes or no:  ").lower()
    bids_info[name] = bid

    if anyone_else == "no":
        break

    os.system("cls")

winner = max(bids_info,key = bids_info.get)

print(f"\nThe winner is {winner} with a bid of ${bids_info[winner]}")