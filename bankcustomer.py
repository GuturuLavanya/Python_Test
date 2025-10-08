class SavingsAccounts:
    def __init__(self,name,bal,Apin,AccountNum):
        self.name=name
        self.__bal=bal
        self.__pin=Apin
        self._active=True
        self.__AccountNum=AccountNum
        
    def check_bal(self,Apin):
        if self.__pin==Apin:
            if self._active:
                return"account active"
                print(f"{self.__bal}")
            else:
                return "in active"
    # def set_Bal(self):
    #     if self.__firstAmount<0:
    #         print("must be positive amount>0")
    #     else:
    #         self.__bal=self.__firstAmount
    #         print(self.__bal,"bal")
    def __validateaccountNumber(self,an):
        return self.__AccountNum==an


    def deposit(self,dAmt,aNumber):

        if self.__validateaccountNumber(aNumber):
            self.__Bal+=dAmt
            print(f"{self.__Bal} is main bal after depositing {dAmt}")
        else:
            print("wrong password..")

    def withdraw(self,pin,wAmt):
        if self.__pin==pin:
            if self.__bal>wAmt:
                self.__bal-=wAmt   
        else:
            print("insuffiecient balance")
savings=SavingsAccounts("lavanya",2000,"12345","123456789034") 
a=int(input("enter a pin here:")) 
print(savings.check_bal(12345)) 
print(savings.withdraw(wAmt,pin))
accNum=input("enter aaccount num:...")
savings.deposit(dAmt,accNum)




