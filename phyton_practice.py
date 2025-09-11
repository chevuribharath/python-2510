#a=10
#b=20
#c=a+b
#print("Sum:",c)
#test commit 
     
#text = "bharath"
#xtext = text*20
#print(xtext)

#Sep 11th 2025   
#[identifiers -varialbles -operators-cotrol statements -string]

#student grade tracker

# collect student iformation
student_id=input("Enter your ID:")
student_name=input("Enter your name:")
attendance =input("Enter your attendance:")
number_of_subjects =0
total_score =0
#suing while loop to read the user input fro scores
continue_input="yes"
while continue_input=="yes"or continue_input=="YES":
    current_score=int(input(f"Enter score for the subject {number_of_subjects+1}"))
    continue_input=input("Do you want to enter another score? yes/no")
    number_of_subjects +=1
    total_score +=int(current_score)
    average_score=total_score/number_of_subjects


    if average_score>=85:
        Performance="Excellent"
    elif average_score>=70:
        Performance="Good"
    elif average_score>=50:
        Performance="Average"
    else:
        Performance="Needs Improvement"
attendedance_status="WARNING LOW Attendence" if attendance<75 else "Good Attendence"
#display student report
print("="*50)
print("STUDENT REPORT")
print("student ID:",student_id)
print("student name:",student_name)
print("attendance:",attendance)
print("number of subjects:",number_of_subjects)
print("total score:",total_score)
print("average score:",average_score)
print("performance:",Performance)
print("attendance status:",attendedance_status)
print("="*50)


