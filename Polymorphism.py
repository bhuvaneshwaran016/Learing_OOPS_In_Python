class payment:
    def __init__(self,amount):
        self.amount=amount
    def pay(self):
        print("Pay Amount:",self.amount)

class GooglePay(payment):
    def __init__(self,amount):
        super().__init__(amount)
    def payment(self):
        print("Google Payment successful",self.amount)

class cash(payment):
    def payment(self):
        print("Payment Successfully",self.amount)

class card(payment):
    def payment(self):
        print("Card payment Successfully",self.amount)

def payment_process(method):
    method.payment()

g=GooglePay(5000)
payment_process(g)
