from abc import ABC, abstractmethod
import uuid

class payment(ABC):
    def __init__(self,amount):
        self.tran=[]
        self.amount=amount

    @abstractmethod
    def validate_payment():
        pass
    def payment_process():
        pass

class upi(payment):
    def __init__(self,upi_id,amount):
        self.__upi_id=upi_id
        super().__init__(amount)

    def validate_payment(self):
        if "@" in self.__upi_id :
            self.payment_process()
        else:
            print("Incorrect UPI ID")

    def payment_process(self):
        if self.amount<=0:
            print("INVALIDE AMOUNT")
        else:
            print("AMOUNT SUCCESSFULLY PAID")
            self.trans_id=(str(uuid.uuid4()))
            self.tran.append([self.__upi_id,self.trans_id])


class netbanking(payment):
    def __init__(self,amount,acc_no):
        self.__acc_no=acc_no
        super().__init__(amount)

    def validate_payment(self):
        self.__str_acc=str(self.__acc_no)
        if len(self.__str_acc)==10:
            self.payment_process()
        else:
            print("INVALIDE ACCOUNT NUMBER")

    def payment_process(self):
        if self.amount<=0:
            print("INVALIDE AMOUNT")
        else:
            print("PAYMENT SUCCESSFULL")
            self.trans_id=str(uuid.uuid4())
            self.tran.append([self.__acc_no,self.trans_id])

class cash(payment):
    def __init__(self,payment_id,amount):
        self.payment_id=payment_id
        super().__init__(amount)

    def validate_payment(self):
        if len(str(self.payment_id))==12:
            self.payment_process()
        else:
            print("INVALIDE PRODUCT ID")

    def payment_process(self):
        if self.amount<=0:
            print("INVALIDE AMOUNT")
        else:
            print("PAYMENT SUCCESSFULLY")
            self.trans_id=str(uuid.uuid4())
            self.tran.append(self.trans_id)

k=upi("123@123",100)                  
k.validate_payment()
print(k.tran)

u=cash("123456789012",123)
u.validate_payment()