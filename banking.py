# Banking Application
# balance = 10000
# print("Welcome to ABC Bank")
# print("Account Balance:", balance)


# Banking Application

# balance = 10000

# print("Welcome to ABC Bank")

# deposit = 2000

# balance = balance + deposit

# print("Deposited Amount:", deposit)

# print("Updated Balance:", balance)



# Banking Application

balance = 10000

print("Welcome to ABC Bank")

# Deposit
deposit = 2000
balance = balance + deposit

print("Deposited:", deposit)

# Withdrawal
withdraw = 3000

if withdraw <= balance:
    balance = balance - withdraw
    print("Withdrawn:", withdraw)

else:
    print("Insufficient Balance")

print("Final Balance:", balance)