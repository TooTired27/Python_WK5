class smartPhone:
    def __init__(self,color,model):
        self.color=color
        self.model=model#instance variable
    #color="pink" #atttribute

    #method
    def makeCall(self):
        print("Making a call")
    def sendMessage(self):
        print("Sending a message")
class IPhone:
    def ring(self):
        return "Getting a call"
    
class Samsung:
    def ring(self):
        return "Alarm ringing"
    
#Polymorphism
for smartphone in [IPhone(), Samsung()]:
    print(smartphone.ring())
#Creating an object
iphone=smartPhone("pink","Iphone 15")
samsung=smartPhone("baby blue","Samsung S23")
print(iphone.color)
print(samsung.model)
iphone.makeCall()
iphone.sendMessage()
samsung.makeCall()
samsung.sendMessage()