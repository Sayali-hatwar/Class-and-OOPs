#####School######


class School:
    def __init__(self,schoolName,studentCount,teacherCount):
        self.school_name = schoolName
        self.student_count = studentCount
        self.teacher_count = teacherCount
        print()
        print("Welcome to our School!")

    def getschooldetails(self):
        return{
            'School_Name' : self.school_name,
            'Student_Count' : self.student_count,
            'Teacher_Count' : self.teacher_count
        }


# st = School('AVP',1000,20)
# print(st.getschooldetails())

class Teacher:
    def __init__(self,tsubject,tclass):
        self.teacher_subject = tsubject
        self.teacher_class = tclass
        print()
        print('We have best teachers!')

    def getteachersdetails(self):
        return{
            'Teacher_Subject' : self.teacher_subject,
            'Teacher_Class' : self.teacher_class
        }

        
# st = Teacher('maths',9)
# print(st.getteachersdetails())


class Student(School,Teacher):
    def __init__(self,stdetail):
        super().__init__(stdetail.get('schoolName'), stdetail.get('studentCount'),stdetail.get('teacherCount'))
        Teacher.__init__(self,stdetail.get('tsubject'),stdetail.get('tclass'))
        self.student_name = stdetail.get('studentName')
        self.stclass = stdetail.get('studentClass')
        print()
        print("Let's meet our students!")

    def getstudentdetails(self):
        schooldetail = self.getschooldetails()
        teacherdetail = self.getteachersdetails()

        return{
            'School_Name' : schooldetail.get('School_Name'),
            'Student_count' : schooldetail.get('Student_Count'),
            'Teachers_count' : schooldetail.get('Teacher_Count'),
            'Teacher_subject' : teacherdetail.get('Teacher_Subject'),
            'Teacher_class' :  teacherdetail.get('Teacher_Class'),
            'Student_name' : self.student_name,
            'Student_class' : self.stclass,
        }

scdetail = {
    'schoolName' : 'BPO',
    'studentCount' : 2000,
    'teacherCount' : 50,
    'tsubject' : 'Science',
    'tclass' : 10,
    'studentName' : 'Apurva',
    'studentClass' : 8
}   

sc = Student(scdetail)
print(sc.getstudentdetails())