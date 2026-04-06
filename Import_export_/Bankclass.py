class Bank:
    def __init__(self,bName,bId):
        self.bank_name = bName
        self.bank_id = bId

    def getbankdetails(self):
        return{
            'BankName': self.bank_name,
            'BankID' : self.bank_id
        }