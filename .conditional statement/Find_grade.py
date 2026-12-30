#Find the grade of student when given 4 subject marks
sub1=int(input("Enter subject 1 marks:"))
sub2=int(input("Enter subject 2 marks:"))
sub3=int(input("Enter subject 3 marks:"))
sub4=int(input("Enter subject 4 marks:"))
total=sub1+sub2+sub3+sub4
percentage=total/4

if percentage > 100:
    print("invalid Percentage")
else:
    if percentage >=85:
        grade="A"
    elif percentage >=70:
        grade="B"
    elif percentage >=55:
        grade="C"
    elif percentage >=45:
       grade="D"
    elif percentage >=32:
        grade="E"
    else:
       grade="F"
    
    print(f"Grade:{grade}")
