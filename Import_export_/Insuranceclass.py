class Insurance:
    def __init__(self,iName,iId):
        self.insurance_name = iName
        self.insurance_id = iId

    def getinsurancedetails(self):
        return{
            'InsuranceName': self.insurance_name,
            'InsuranceID' : self.insurance_id
        }