# Student Performance Prediction

mark = int(input("Enter student mark: "))

if mark >= 90:
    print("Grade A - Excellent")
elif mark >= 75:
    print("Grade B - Very Good")
elif mark >= 50:
    print("Grade C - Pass")
else:
    print("Grade D - Fail")