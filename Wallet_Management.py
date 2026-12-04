class wallet:
    def __init__(self,user_name,wallet_id,pin,balance):
        self.user_name=user_name
        self.wallet_id=wallet_id
        self.__pin=pin
        self.__balance=balance
        self.__ar=[]
        self.__daily_limit=3
        self.__daily_amount=1000

    def daily_limit(self,change):
        self.__daily_limit=change
        print(self.__daily_limit)

    def check_balance(self,enter_pin):
        if self.__pin==enter_pin:
            print("Balance:",self.__balance)
        else:
            print("Incorrect PIN")

    def deposit(self,amount,pin):
        if self.__pin==pin:
            if amount<=0:
                print("Insufficient Amount")
            else:
                self.__balance+=amount
                print("Available Balance")
                print("Name:",self.user_name)
                print("Balanace",self.__balance)
                self.__ar.append(["Deposit",self.__balance])
        else:
            print("Incorrect PIN")

    def withdraw(self,enter_pin,amount):
        if self.__pin==enter_pin:
            if self.__balance<amount or amount<0:
                print("Insufficient Balance")
            else:
                self.__daily_limit-=1
                self.__daily_amount-=amount
                if self.__daily_limit<0:
                    print("Limit For Day Is Over")
                elif self.__daily_amount<0:
                    print("DAILY LIMIT OVER")
                
                else:
                    self.__balance-=amount
                    print("Withdraw amount Successfully")
                    print("Available Balance",self.__balance)
                    self.__ar.append(["withdraw",self.__balance])
        else:
            print("INCORRECT PIN")

    def transaction_history(self,pin):
        if self.__pin==pin:
            print(self.__ar)
        else:
            print("Incorrect PIN")
    
    def change_pin(self,old_pin,new_pin):
        l=len(str(new_pin))
        if l!=4:
            print("INCORRECT PIN")
        else:
            if self.__pin==old_pin:
                self.__pin=new_pin
                print("PIN changed")

            else:
                print("Incorrect PIN")

user1=wallet("Arun",1012,1234,5000)
user1.check_balance(1235)    
user1.deposit(5000,1234)
user1.withdraw(1234,400)
user1.transaction_history(1234)
user1.daily_limit(5)
user1.withdraw(1234,500)
user1.withdraw(1234,500)
user1.withdraw(1234,500)
user1.withdraw(1234,500)
user1.withdraw(1234,500)
user1.withdraw(1234,500)
user1.change_pin(1234,12345)
