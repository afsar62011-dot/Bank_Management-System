import json
import random
import string
from pathlib import Path
class Bank:
    database='data.json'
    data=[]
    try:
        if path(database).exists():
         with open(database) as fs:
          data=json.loads(fs.read())
        else:
           print("No such files exists")
    except Exception as err:
       print(f"an exception occured ad {err}")
    @classmethod
    def __update(cls):
       with open(cls.database,'w') as fs:
          fs.write(json.dumps(Bank.data))
    @classmethod
    def __accountgenerate(cls):
       alpha=random.choices(string.ascii_letters,k=3)
       num=random.choices(string.digits,k=3)
       spchar=random.choices("!@#$%^&*",k=1)  
       id=alpha+num+spchar
       random.shuffle(id) 
       return "".join(id)

    
    def createaccount(self):
       info={
          "name" : input("Tell your name:- "),
          "age": int(input("Tell your age:-")),
          "email":input("tell your email:-"),
          "pin": int(input("please enter your pin")),
          "account":Bank.__accountgenerate(),
          "balance":0
       }
       if info['age']<18 or len(str(info['pin']))!=4:
          print("Sorry you cannot create your account")
       else:
          print("account has been created successfully")
          for i in info:
             print(f"[{i}: {info[i]}]")
          print("please note down your account No.") 
          Bank.data.append(info)
          Bank.__update()
    def depositmoney(self):
       accnumber=input("please tell your account number")
       pin=int(input("please tell your pin aswell"))
       userdata=[i for i in Bank.data if i['account.']==accnumber and i['pin']==pin]
       if userdata==False:
          print("Sorry no data found")
       else:
          amount=int(input("how much amount do you want to deposit"))
          if amount>10000 or amount<0:
             print("sorry  amount should be below 10000 and above 0")
          else:
             print(userdata)
             userdata[0]['balance'] += amount
             Bank.__update()
             print("amout deposited sucessfully")


    def withdrawmoney(self):
       accnumber=input("please tell your account number")
       pin=int(input("please tell your pin aswell"))
       userdata=[i for i in Bank.data if i['account.']==accnumber and i['pin']==pin]
       if userdata==False:
          print("Sorry no data found")
       else:
          amount=int(input("how much amount do you want to withdraw"))
          if userdata[0]['balance']< amount:
             print("sorry  you dont have that much amount of money")
          else:
             print(userdata)
             userdata[0]['balance'] -= amount
             Bank.__update()
             print("amout withdrew sucessfully")        

    def showdetails(self):
        accnumber=input("please tell your account number")
        pin=int(input("please tell your pin aswell"))        
        userdata=[i for i in Bank.data if i['account.']==accnumber and i['pin']==pin]
        print("your information are:-\n\n\n\n")
        for i in userdata[0]:
           print(f"{i}: {userdata[0][i]}")

    def updatedetails(self):
        accnumber=input("please tell your account number")
        pin=int(input("please tell your pin aswell"))        
        userdata=[i for i in Bank.data if i['account.']==accnumber and i['pin']==pin]
        if userdata==False:
           print("No such data found")
        else:
           print("you cannot change the age , account number and balance  ")
           print("fill the details of change or live it empty if no change ")
           newdata={
              "name":input("please tell your new name or press enter"),
              "email":input("please enter new email press enter to skip "),
              "pin":input("please enter the new pin or press enter to skip")
           }
        if newdata["name"]=="":
           newdata["name"]=userdata[0]['name']
        if newdata["email"]=="":
           newdata["email"]=userdata[0]['email']
        if newdata["pin"]=="":
           newdata["pin"]=userdata[0]['pin']
        newdata['age'] =userdata[0]['age']
        newdata['account'] =userdata[0]['account']
        newdata['balance'] =userdata[0]['balance']   
        if type(newdata['pin'])==str:
           newdata['pin']=int(newdata['pin'])

        for i in newdata:
           if newdata[i]==userdata[0][i]:
              continue  
           else:
              userdata[0][i]=newdata[i]
        Bank.__update()
        print("details updated successfully")


    def delete(self):
        accnumber=input("please tell your account number")
        pin=int(input("please tell your pin aswell"))        
        userdata=[i for i in Bank.data if i['account.']==accnumber and i['pin']==pin]         
        if userdata==False:
           print(" sorry no such data found")
        else:
           check=int("press y if you actually wants to delete the account or press n")


user=Bank()


print("press 1 for creating an account ")
print("press 2 for depoting the money in the bank")
print("press 3 for withdrawing the money ")
print("press 4 for details ")
print("press 5 for updating the details ")
print("press 6 for deleting the account ")


check=int(input("tell your response:- "))
if check==1:
  user.createaccount()
if check==2:
   user.depositmoney()
if check==3:
   user.withdrawmoney()
if check==4:
   user.showdetails()
if check==5:
   user.updatedetails()
if check==6:
   user.delete()