import datetime
import csv

# details of transaction such as txn date & time, income or expense , amount, and their source.
def txn_details():
    txn_date = datetime.datetime.now().strftime("%d-%m-%Y")
    txn_time = datetime.datetime.now().strftime("%I:%M %p")

    txn_type = input("\nWrite 'Income' or 'Expense' : ")
    txn_type = txn_type.lower().strip()

    if txn_type == "income":
        try:
            amount = float(input("Enter your new income amount : "))
        except:
            print("\nPlease enter amount in numbers")
            return
        source = input("Write income source : ")
        
    elif txn_type == "expense":
        try:
            amount = float(input("Enter your new expense amount : "))
        except:
            print("\nPlease enter amount in numbers")
            return
        source = input("Write expense source : ")

    else:
        print("\nPlease write 'Income' or 'Expense' only")
        return
    
    with open("fin_tracker.csv", "a") as f:
        f.write(f"{txn_date},{txn_time},{txn_type},{amount},{source}\n")
        print("added in fin_tracker.csv file")

# taking transaction detais as input
def add_txn():
    while True:
        add_txn = input('''
Do you want to add transaction?
if yes, then Press 'y' , otherwise Press'n' : ''')
        
        add_txn = add_txn.lower().strip()
        if add_txn in ("y" , "yes"):
            txn_details()

        elif add_txn in ("n" , "no" , "not"):
            print('''
Okay !!!
your transactions has saved in fin_tracker.csv file.
''')
            break

        else:
            print("\nPlease write 'y' , 'yes' , 'n' or 'no' only ")

# for showing summary of transactions.
def txn_summary():
    with open("fin_tracker.csv", "r") as f:
        reader = csv.reader(f)
        rows = list(reader)

        total_income = 0
        total_expense = 0
        i=0
        while i < len(rows):
            if rows[i][2].strip() == "income":
                total_income += float(rows[i][3])
            
            elif rows[i][2].strip() == "expense":
                total_expense += float(rows[i][3])
            i += 1

        print(f'''
===================== YOUR OVERALL SUMMARY ==========================
Till now, Your total income is {total_income} ₹ 🟢
Till now, Your total expense is {total_expense} ₹ 🔴
Your net Balance is {total_income - total_expense} ₹ ✅
=====================================================================
''')

# showing transaction details to the user.
def show_txn():
    print("\n========================= YOUR ALL TRANSACTION DETAILS =======================")
    with open("fin_tracker.csv", "r") as f:
        reader = csv.reader(f)
        rows = list(reader)

        i=0
        for row in rows:
        
            date = row[0]
            time = row[1]
            txn_type = row[2]
            amount = row[3]
            source = row[4]
        
            print(f"{i+1}. Date : {date}, Time : {time}, {txn_type} : {amount}, source : {source}")

            i += 1
    print("==============================================================================\n")

# menu system to run this entire code.
def run_fin_tracker():
    print('''
========= Finance tracker Menu system =========
To add any transaction details : Press 1
To view transaction summary : Press 2
To view all transaction : Press 3
To exit : Press 4  
===============================================
''')
    while True:
        try:
            menu = int(input("What do you want to do , Press according to Menu : "))
        
            if menu == 1:
                add_txn()

            elif menu == 2:
                txn_summary()

            elif menu == 3:
                show_txn()

            elif menu == 4:
                print("okay!!!\n" \
                "if you want use this again, please run code again")
                break

            else:
                print("Please enter valid menu between (1 to 4)")
            pass
        except:
            print("Please enter valid integral menu")
            
run_fin_tracker()