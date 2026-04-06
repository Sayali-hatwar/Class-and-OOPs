from Bankclass import Bank
from Insuranceclass import Insurance



class Customer(Bank,Insurance):
    def __init__(self,custdetails):
        super().__init__(custdetails.get('bName'),custdetails.get('bId'))
        Insurance.__init__(self,custdetails.get('iName'),custdetails.get('iId'))
        self.customer_name = custdetails.get('custName')
        self.customer_id = custdetails.get('custId')

    def getcustomerdetails(self):
        bankdetails = self.getbankdetails()
        insurancedetails = self.getinsurancedetails()
        return{
            'Bank_Name' : bankdetails.get('BankName'),
            'Bank_Id' : bankdetails.get('BankID'),
            'Insurance_Name' : insurancedetails.get('InsuranceName'),
            'Insurance_Id' : insurancedetails.get('InsuranceID'),
            'Customer_Name': self.customer_name,
            'Customer_Id' : self.customer_id
        }


# c1 = Bank('Bank1',101)
# print(c1.getbankdetails())

# c2 = Insurance('Insurance','I1001')
# print(c2.getinsurancedetails())

cdetails = {
    'bName' : 'Bank1',
    'bId' : 'B1001',
    'iName' : 'Insurance1',
    'iId' : 'I9009',
    'custName' : 'cust1',
    'custId' : 'C0001'
}

bk = Customer(cdetails)
print(bk.getcustomerdetails())