income = int(input("enter your annual income honestly: "))
tax = 0 #define
is_special = False

if income <= 50000:
    tax = 2 # update 
if income <= 100000:
    tax = 4 # updating
if income <= 200000:
    tax = 6 # update 
if income >= 200000:
    tax = 8
    is_special = True

if not is_special:
    print(f"your income {income} has tax {tax}%")
else:
    print(f"respected sir your income is more tha 2L has tax {tax}%")