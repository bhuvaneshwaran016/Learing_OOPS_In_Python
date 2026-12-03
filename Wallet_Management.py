class wallet:
    def __init__(self,user_name,wallet_id,pin,balance):
        self.user_name=user_name
        self.wallet_id=wallet_id
        self.__pin=pin
        self.balance=balance
    def check_balance(self,enter_pin):
        if self.__pin==enter_pin:
            print("Balance:",self.balance)
        else:
            print("Incorrect PIN")

    def deposit(self,amount):
        self.balance+=amount
        print("Available Balance")
        print("Name:",self.user_name)
        print("Balanace",self.balance)

    def withdraw(self,enter_pin,amount):
        if self.balance<amount or amount<0:
            print("Insufficient Balance")
        elif self.__pin==enter_pin:
            self.balance-=amount
            print("Withdraw amount Successfully")
            print("Available Balance",self.balance)


    def change_pin(self,old_pin,new_pin):
        if self.__pin==old_pin:
            self.__pin=new_pin
        else:
            print("Incorrect PIN")

user1=wallet("Arun",1012,1234,5000)
user1.check_balance(1235)    
user1.deposit(5000)
user1.withdraw(1234,400)