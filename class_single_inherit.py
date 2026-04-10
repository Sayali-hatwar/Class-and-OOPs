Bank_Name = {
    't1':'BOI',
    't2': 'SBI',
    't3': 'Central Bank'
}

# bank_dict = {
#         'Customer_name': 'Akash', 
#         'Account_number': 234, 
#         'Balance' : 1000,
#         'Acc_open_date' : '12/9/2024',
#         'Acc_type' : 'Saving'
#         }

class Bank:
    def __init__(self,bankname,branchnum):
        self.BankName = bankname
        self.branchNumber = branchnum
        print("This is Bank Class")
    
    def BankDetails(self):
        if self.BankName == Bank_Name.get('t1'):
            print(f"The {Bank_Name.get('t1')} bank has 4 branch")
        elif self.BankName == Bank_Name.get('t2'):
            print(f"The {Bank_Name.get('t2')} bank has 2 branch")
        elif self.BankName == Bank_Name.get('t3'):
            print(f"The {Bank_Name.get('t3')} bank has 1 branch")



class National(Bank):
    def __init__(self,BankName):
        super().__init__(Bank_Name.get('t1'),4)
        #self.BankName = BankName.get('t1')
        print("It's National Bank Class")
        self.BankName = BankName
        print(f"Bank name is {self.BankName}")
        
     

bk1 = National('SBI')
bk1.BankDetails()
#print(bk1)






