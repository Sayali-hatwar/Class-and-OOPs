class Student:
    def __init__(self,sName,sClass):
        self.student_name = sName
        self.student_class = sClass

    def getstudentdetails(self):
        return{
            'Student_Name' : self.student_name,
            'Student_Class' : self.student_class
        }
    
class Teacher(Student):
    def __init__(self,sName,sClass,tName,tSubject):
        super().__init__(sName,sClass)
        self.teacher_name = tName
        self.teacher_subject = tSubject

    def getteachersdetail(self):
        #======== Method 1 ========#
        # studentdetail = self.getstudentdetails()
        # return
        # {
        #     'Student_Name' : studentdetail['Student_Name'],
        #     'Student_Class' : studentdetail['Student_Class'],
        #     'Teacher_Name' : self.teacher_name,
        #     'Teacher_Subject' : self.teacher_subject
        # }
        #========== METHOD 2 =============#
        return {
            'Student_Name' : self.student_name,
            'Student_Class' : self.student_class,
            'Teacher_Name' : self.teacher_name,
            'Teacher_Subject' : self.teacher_subject
        }
        
class School(Teacher):
    def __init__(self, schooldictionary):
        super().__init__(schooldictionary.get('sName'),schooldictionary.get('sClass'),schooldictionary.get('tName'),schooldictionary.get('tSubject'))
        self.school_name = schooldictionary.get('schoolName')
        self.school_strength = schooldictionary.get('strength')

    def getschooldetails(self):
        teacherdetails = self.getteachersdetail()
        return{
            'Student_Name' : teacherdetails.get('Student_Name'),
            'Student_Class' : teacherdetails.get('Student_Class'),
            'Teacher_Name' : teacherdetails.get('Teacher_Name'),
            'Teacher_Subject' : teacherdetails.get('Teacher_Subject'),
            'School_Name' : self.school_name,
            'School_Strength' : self.school_strength
      
        }


schooldict = {
    'sName' : 'Shubham',
            'sClass' : 10,
            'tName' : 'Jyoti',
            'tSubject' : 'Physics',
            'schoolName' : 'AVP',
            'strength' : 25000
      
}

tr = School(schooldict)
details = tr.getschooldetails()
print(details)