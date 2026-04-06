
class Bank:
    def __init__(self,bName,bID):
        self.bank_name = bName
        self.bank_id = bID

    def getbankdetails(self):
        return{
            'Bank_Name' : self.bank_name,
            'Bank_ID' : self.bank_id
        }

class Insurance(Bank):
    def __init__(self,iName,iID,bName,bID):
        super().__init__(bName,bID)
        self.insurance_name = iName
        self.insurance_id = iID

    def getinsurancedetails(self):
        #bdetails = self.getbankdetails()
        return{
            'Insurance_Name' : self.insurance_name,
            'Insurance_ID' : self.insurance_id,
            'Bank_Name' : self.bank_name,
            'Bank_ID' : self.bank_id
            #'Bank_Name' : bdetails['Bank_Name'],
            #'Bank_ID' : bdetails['Bank_ID']
        }

# ck = Insurance('Life Insurance', 'INS123', 'ABC Bank', 'BANK456')
# details = ck.getinsurancedetails()
# print(details)


class customer(Insurance):
    def __init__(self, cName,cID,iName,iID,bName,bID):
        super().__init__(bName,bID,iName,iID)
        self.customer_name = cName
        self.customer_id = cID

    def getcustomerdetails(self):
        insurancedetails = self.getinsurancedetails()
        return{
            'Bank_Name' : insurancedetails['Bank_Name'],
            'Bank_ID' : insurancedetails['Bank_ID'],
            'Insurance_Name' : self.insurance_name,
            'Insurance_ID' : self.insurance_id,
            'Customer_Name' : self.customer_name,
            'Customer_ID' : self.customer_id
        }


ck = customer('Bank1','BK230','Insurance1','IN2003','Rohit Shah','CK1993')
print(ck.getcustomerdetails())