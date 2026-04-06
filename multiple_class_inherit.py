##  all class called at once in single class
## if using super() no need to use self for parameters call
## if using direct class name need to call self while calling class

class Bank:
    def __init__(self,bName,bId):
        self.bank_name = bName
        self.bank_id = bId

    def getbankdetails(self):
        return{
            'BankName': self.bank_name,
            'BankID' : self.bank_id
        }
    
class Insurance:
    def __init__(self,iName,iId):
        self.insurance_name = iName
        self.insurance_id = iId

    def getinsurancedetails(self):
        return{
            'InsuranceName': self.insurance_name,
            'InsuranceID' : self.insurance_id
        }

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


#===============================================*

class Animal:
    def __init__(self,animalName,animaltype):
        self.animal_name = animalName
        self.animal_type = animaltype


    def getanimaldetails(self):
        return{
            'AnimalName':self.animal_name,
            'AnimalType':self.animal_type
        } 
    
class Features:
    def __init__(self,legs,sound):
        self.num_legs = legs
        self.sound = sound

    def getfeaturedetails(self):
        return{
            'Number_of_legs':self.num_legs,
            'Sound_of_animal':self.sound
        }

class Pet(Animal,Features):
    def __init__(self,animalDetails):
        super().__init__(animalDetails.get('animalName'),animalDetails.get('animaltype'))
        Features.__init__(self,animalDetails.get('legs'),animalDetails.get('sound'))
        self.pet_name = animalDetails.get('petName')
        self.fav_food = animalDetails.get('favFood')

    def getpetdetails(self):
        petanimal=self.getanimaldetails()
        petfeature =  self.getfeaturedetails()
        return{
            'animal_name': petanimal.get('AnimalName'),
                    'animal_type': petanimal.get('AnimalType'),
                    'num_legs': petfeature.get('Number_of_legs'),
                    'sound': petfeature.get('Sound_of_animal'),
                    'pet_name': self.pet_name,
                    'fav_food': self.fav_food
        }
        

animal = {
    'animalName':'Dog',
    'animaltype':'Mammal',
    'legs': 4,
    'sound':'Bark',
    'petName':'Joy',
    'favFood':'Eggs'
}

ck = Pet(animal)
print(ck.getpetdetails())


# an = Animal('Dog','Mammal')
# print(an.getanimaldetails())

# fr = Features(4,'Bark')
# print(fr.getfeaturedetails())


