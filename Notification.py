"Polymorphism , Inheritance, Encapsulation For notification management"
class Notification:
    def __init__(self,name,content):
        self.__ar=[]

        self.name=name
        self.content=content
       

    

    def send_notification(self,response):
        self.response=response
        print("Replay Successfully sent",self.response)

class whatsapp(Notification):
    def __init__(self,sender_name,name,content):
        self.__ar=[]        
        self.sender_name=sender_name
        super().__init__(name,content)
        self.__ar.append([self.sender_name,self.content])
        

    def send_notification(self,respone):
        print("WhatsApp Notification Replay")
        super().send_notification(respone)

    def display(self):
        print(self.__ar)



class Email(Notification):
    def __init__(self,from_mail,name,content):
        self.__ar=[]
        self.from_mail=from_mail
        super().__init__(name,content)
        self.__ar.append([self.from_mail,self.content])
        

    def send_notification(self,response):
        print("Email Send Successfully")
        super().send_notification(response)

    def display(self):
        print(self.__ar)

class Message(Notification):
    def __init__(self,no,name,content):
        self.__ar=[]
        self.number=no
        super().__init__(name,content)
        self.__ar.append([no,content])
        
    def display(self):
        print(self.__ar)

    def send_notification(self,response):
        print("Message Successfully Send")
        super().send_notification(response)

def manage_send(app_name,content):
    app_name.send_notification(content)

wp=whatsapp("Arun","whatsapp","hii")

wp.display()
manage_send(wp,"hi")


em=Email("Akash","Email","hello")
manage_send(em,"hi")
em.display()

co=Message(123456,"My_World","Love You....")
manage_send(co,"Love you Tooo....")
co.display()

