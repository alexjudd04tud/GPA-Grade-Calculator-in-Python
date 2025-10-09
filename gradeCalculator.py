from tabulate import tabulate

message1 = "Welcome to the Grade calculator for college:\n"
message2 = "Please input each module along with your grades:\n"

data = [[message1], [message2]]
print(tabulate(data, tablefmt="fancy_grid"))

class StudentGrades:
    def __init__(self):
        self.modules = []#defines modules as an empty list
        self.grades = []#defines grades as an empty list
        self.credits = []
        self.name = ''#this is defined as empty string to allow our user to enter their own name


    def get_input(self):

        self.name = input("Please enter your name: ")

        while True:
            module = input("Enter the module name (q to quit): ")
            
            if module == 'q':  
                break
               
            #error checking for valid grade input
            while True:
                try:
                    grade = int(input(f"Grade received for {module}: "))
                    
                    break
                except ValueError:#throws ValueError if anything other than an integer is inputted
                    print("Please enter a valid Grade")
            while True:
                credit = int(input(f"How many credits for {module}: "))
                break
            
        
            self.modules.append(module)#appends the module entered to our modules list
            self.grades.append(grade)#appends the grade entered to our module list
            self.credits.append(credit)

        #method for calculating the students average grades
    def averageGrade(self):
        if len(self.grades) == 0:#this handles incase the student doesnt enter any grades
            return 0
        return sum(self.grades)/len(self.grades)
        
    def display_results(self):
        print(f"\nHi {self.name}, Here is a Breakdown of your results of your results:\n")
        #for i in range(len(self.modules)):
            #print(f"Module:  {self.modules[i]}, Grade = {self.grades[i]}")
        headers = ["module", "grade", "credits"]
        table = list(zip(self.modules, self.grades, self.credits))
        print(tabulate(table, headers, tablefmt="fancy_grid"))

        average = self.averageGrade()
        print(f"\nYour current grade average is {average:2f}\n")

        match average:
            case a if average < 40:
                print("Based on your current trajectory, you will not successfully achieve your degree")
            case b if 40 <= average< 50:
                print("Based on your current trajectory, you will achieve a pass mark")
            case c if 50 <= average < 60:
                print("Based on your current trajectory, you will achieve a 2:2 grade average")
            case d if 60 <= average < 70:
                print("Based on your current trajectory, you will achieve a 2:1 grade average")
            case e if average >= 70:
                print("Based on your current trajectory, you will achieve a 1:1 grade average")
    #********************************************************************************************************************

student1 = StudentGrades()#creating an instance of our StudentGrades Class

student1.get_input()#gets an input for the students modules and grades

student1.display_results()#dosplays the students results
