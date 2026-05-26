# expense tracker project, ya aapko aapka kharcha track karne me madad karega
expenses = [] # List of expenses in from of dictionary

print("Welcome to Expense Tracker!, Type 'help' to see available commands.")
while True:
    print("---*** Menu ***----")
    print("1. Add Expense by typing ")
    print("2. view All Expenses by typing")
    print("3. view Total Expenses by typing")
    print("4. Exit ")
    choice =  int(input("Enter your Choice: "))
    # choice 1: Add Expense
    if (choice == 1):
        date = input("Enter the date of expense (dd/mm/yyyy):")# user se kharche ki date lena matlab kharche kab hua
        category = input("Enter the category of expense (e.g., Food, Transport,Makeup,Books etc.):") # user se kharche ki category lena matlab kharche kis cheez ka hai
        description = input("Enter a description for the expense:")# user se kharche ka description lena matlab kya kharche kiya
        amount = int(input("Enter the amount of expense:"))# user se kharche ki amount lena matlab kitna kharcha hua

        # Descnery of expense in form of dictionary
        expense = {
            "date": date, # user se kharche ki date lena matlab kharche kab hua
            "category": category, # user se kharche ki category lena matlab kharche kis cheez ka hai
            "description": description, # user se kharche ka description lena matlab kya kharche kiya
            "amount": amount # user se kharche ki amount lena matlab kitna kharcha hua
        }
        expenses.append(expense)  # kharche ko list me add karna
        print("hye bro! Expense added successfully!")

        # choice 2 view all expenses 
        # esse ya peta chalega ki agar expenses list khali hai to user ko batayega ki koi kharcha nahi hai, aur agar kharche hai to unhe dikhayega
    elif (choice == 2): 
        if(len(expenses) == 0): # agar expenses list khali hai to user ko batayega ki koi kharcha nahi hai
            print("No Expenses to show! aap jao kuch kharcha nahi kiya hai") 
        else: 
            print("&&&& All Expenses &&&&") # agar kharche hai to unhe dikhayega
            count = 1
            for expense in expenses: # expenses list me se har ek kharche ko dikhayega
                print(f"kharcha Number {count}->{expense['date']},{expense['category']},{expense['description']},{expense['amount']}") # kharche ki date, category, description aur amount dikhayega
                count += 1
                # choice 3 view total expenses
                # esse ya peta chalega ki total kharcha kitna hua hai, aur agar kharche nahi hai to user ko batayega ki koi kharcha nahi hai
    elif ( choice == 3):# agar expenses list khali hai to user ko batayega ki koi kharcha nahi hai, aur agar kharche hai to total kharcha dikhayega
        print(expense)# expenses list me se har ek kharche ko dikhayega
        total =0 # total kharcha ko 0 se start karega 
        for expense in expenses:
          total += expense["amount"] # expenses list me se har ek kharche ki amount ko total me add karega
        print("\n Total Expense:", total) # total kharcha dikhayega
        # choice 4 exit
        # esse ya peta chalega ki user ne exit command diya hai to program ko band kar dega


    elif (choice == 4):
    
        print("Thank you for using Expense Tracker! Goodbye!") # user ko exit karne ke liye thank you
        break # program ko band karna


else:
          print("Invalid choice! Please try again.") # agar user ne galat command diya hai to user ko batayega ki galat command hai aur dubara try karne ke liye bolega


#     elif (choice == 3):
#      total = 3

#     for eachkharcha in expenses:
#         total = total + eachkharcha["amount"]  # add karega

#     print("\n Total Expenses:", total)

#     elif (choice == 4):
#     print("Thank you for using Expense Tracker! Goodbye!")
#     break

# else:
#     print("Invalid choice! Please try again.")

