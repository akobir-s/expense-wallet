import datetime

class Auth:
    def __init__(self):
        self.file_name = 'wallet_users.txt'

        open(self.file_name, 'a').close()

    def get_users(self):
        users = []
        with open(self.file_name, 'r') as file:
            for line in file:
                line = line.strip()
                if line:
                    user = line.split(',') #['ali', '1234']
                    users.append(user)

        return users

    def register(self):
        username = input('Enter ur username ')
        password = input('Enter ur password ')

        if password=='' or username=='':
            print('Username and passwrod are required')
            return

        for user in self.get_users():
            if user[0]==username:
                print('This username is already taken plz choose another')
                return

        with open(self.file_name, 'a') as file:
            file.write(f'{username},{password}\n')

        print("You have been registered successfully")


    def login(self):
        username = input('Enter ur username ')
        password = input('Enter ur password ')
        
        if password=='' or username=='':
            print('Username and passwrod are required')
            return
        
        for user in self.get_users():
            if user[0]==username and user[1]==password:
                print(f'{username}, Welcome dear user')
                return username
        print('Username or password is not correct')
        return 


class Wallet:

    def __init__(self, username):
        self.username = username
        self.file_name = 'expenses.txt'

        open(self.file_name, 'a').close()

    def add_expense(self):
        name = input('Enter name of expense ')
        price = input('Enter price of expense ')

        if name=='':
            print(f'Name is requred')
            return
        if not price.isdigit() or int(price)<0:
            print(f'Price should be a postive number')
            return
        today = datetime.datetime.today().strftime(f'%d.%m.%Y')

        with open(self.file_name, 'a') as file:
            file.write(f'{self.username},{name},{price},{today}\n')

        print(f'Ur expense has been added')

    def get_my_expenses(self):
        expenses = []
        with open(self.file_name, 'r') as file:
            for line in file:
                line = line.strip()
                if line:
                    expense = line.split(',')
                    if expense[0]==self.username:
                        expenses.append([expense[1], expense[2], expense[3]])
        return expenses

    def show_expenses(self, expenses):
        if len(expenses)==0:
            print('U dont have any expense yet')
            return
        count = 0
        total = 0
        for name, price, date in expenses:
            print('==='*3)
            count += 1
            print(f'Count: {count}\nName: {name}\nPrice: {price}\nDate: {date}\n')
            total += int(price)

        print(f'Total: {total}')

    def show_all(self):
        self.show_expenses(self.get_my_expenses())

    def show_today(self):
        today = datetime.datetime.today().strftime('%d.%m.%Y')
        today_expenses = []
        for expense in self.get_my_expenses():
            if expense[2]==today:
                today_expenses.append(expense)

        self.show_expenses(today_expenses)



auth = Auth()

while True:
    print('1. Registger')
    print('2. Login')
    print('0. Exit')

    action = input('Enter ur acitoin ')
    match action:
        case '1': auth.register()
        case '2': 
            username = auth.login()
            if not username:
                continue
            else:
                wallet = Wallet(username)
                while True:
                    print(f'==== {username} ====')
                    print('1. Add expense')
                    print('2. All my expenses')
                    print('3. Today expenses')
                    print('0. Logout')
                    
                    action1 = input('Enter ur acitoin ')
                    match action1:
                        case '1': wallet.add_expense()
                        case '2': wallet.show_all()
                        case '3': wallet.show_today()
                        case '0': break
        case '0': 
            print('Bye')
            break
        


