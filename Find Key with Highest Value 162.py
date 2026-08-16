marks = {
    "Mushvik": 85,
    "Mehatab": 92,
    "Hirrey": 95,
    "Hanna": 84
}

highest = max(marks, key=marks.get)

print("Highest marks:", highest)
print("Marks:", marks[highest])