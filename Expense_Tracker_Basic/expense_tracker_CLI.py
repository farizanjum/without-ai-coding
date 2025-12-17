#Expense Tracker CLI Based Application
print("Welcome to Expense Tracker CLI")
user_name=input("What is you name?")
print(user_name,", What do you want to do?")

def main():
 while True:
    print(f"Hey,{user_name} Choose from below, what's the task today?")
    print("1. Add Expense")
    print("2. View Expense")
    print("3. Delete Expense")
    print("0. Exit")

    choice=input('Select your choice?')
    if choice=='1':
      add_expense()
    elif choice=='2':
      view_expenses()
    elif choice=='3':
      delete_expenses()
    elif choice=='0':
      print(f'Goodbye {user_name}!')
      break
    else:
      print ("Please, enter a valid input")

expenses=[]

def add_expense():
  item_name=input("Enter the name of the Item, please!")
  item_value=input(f'Enter the amount of the {item_name}.')
  item_category=input(f'Enter the category of the {item_name}.')
  expenses.append({f'Name of the Item':item_name,'Amount of Item':item_value,'Category of Item':item_category})
  print(f'{item_name} with price {item_value} in the {item_category} category has been added to your expense list')


def view_expenses():
  if not expenses:
    print(f'It feels empty, please {user_name}, add something to the expense tracker.')
  else:
    print(f'Hey {user_name}, Here is your Tracked Expenses!')
    for k, exp in enumerate(expenses, start=1):
      print(f'{k}. {exp['Name of the Item']}, {exp['Amount of Item']}, {exp['Category of Item']}')

def delete_expenses():
  view_expenses()
  if not expenses:
    return
  index=input('Enter the Index number, which you want to delete?')
  if index.isdigit() and 1<= int(index) <=len(expenses):
    delete_confirmation=input(str('Are you sure? that you want to delete {item_name} from you expenses? (Y/N)'))
    if delete_confirmation.lower() in ('y', 'yes'):
       removed_expense=expenses.pop(int(index)-1)
       print('Item Number, {k}. Named {item_name} has been deleted Succesfully.')
    else:
      print(f'No need to Worry {user_name}, You are good to go!')
  else:
    print(f'Please,{user_name} choose correct index to delete the expenses.')

main()