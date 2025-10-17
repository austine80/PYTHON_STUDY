#Write that prompts the user to input student marks. The input should be between 0 and 100.Then output the correct grade: A > 79 , B - 60 to 79, C > 49 to 59, D - 40 to 49, E - less 40
marks = int(input("Enter student marks (0 - 100): "))

if marks < 0 or marks > 100:
    print("Invalid input! Marks must be between 0 and 100.")
elif marks > 79:
    print("Grade: A")
elif marks >= 60:
    print("Grade: B")
elif marks >= 50:
    print("Grade: C")
elif marks >= 40:
    print("Grade: D")
else:
    print("Grade: E")