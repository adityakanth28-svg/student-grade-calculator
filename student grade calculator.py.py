Name = "Aditya"
Maths = 96
Science = 88
English = 82

Total = Maths + Science + English
Percentage = (Total / 300) * 100

if Percentage >= 90:
    Grade = "A"
elif Percentage >= 75:
    Grade = "B"
elif Percentage >= 60:
    Grade = "C"
else:
    Grade = "D"

print("Name =", Name)
print("Total =", Total)
print("Percentage =", Percentage)
print("Grade =", Grade)