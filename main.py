a = int(input("Enter the total number of days present: "))
b = int(input("Enter the total amount of days absent: "))

total = a + b
percentage = a/total

if percentage < 0.75:
    print("You will not be able to sit in the exam.")
else:
    print("You can attend the exam.")