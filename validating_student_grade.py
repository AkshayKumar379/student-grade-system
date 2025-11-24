"""
REQUIREMENTS:



Student Grade Validator

Requirements:

If grade is 90-100: "Excellent! [Name] got an A"

If grade is 75-89: "Good job! [Name] got a B"

If grade is 60-74: "[Name] passed with a C"

If grade is 40-59: "[Name] needs improvement - Grade D"

If grade is 0-39: "[Name] failed - Grade F"

If grade is invalid (<0 or >100): "Invalid grade entered"

"""


def validate_student_grade(grade,student_name=""):

    if not isinstance(grade,(int,float)):
        return "error: grade must be a number"
    
    if not isinstance(student_name,str):
        return "error: student name must be string"
    

    
    grade=int(grade)


    if grade<0 or grade>100:
        return "Invalid grade entered"


    else:
        if grade>=90 and grade<=100:
            return f"Excellent {student_name} got an A."
        elif grade>=75 and grade<=89:
            return f"Good job! {student_name} got a B."
        elif grade>=60 and grade<=74:
            return f"{student_name} passed with a C."
        elif grade>=40 and grade<=59:
            return f"{student_name} needs imporvement-Grade D"
        elif grade>=0 and grade<=39:
            return f"{student_name} failed- Grade F."
    



if __name__=="__main__":
    print("testing grade validator")
    print(validate_student_grade(95,"bahubali"))
    print(validate_student_grade(35,"kattappa"))
    print(validate_student_grade(25,"bhallaladeva"))