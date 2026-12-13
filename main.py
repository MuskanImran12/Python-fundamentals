food ="biryani"
price = 500
weight = 33.8
is_biryani_available = True
is_biryani = False

print("food:", food)
print("price:", price)
print("weight:", weight)
print("is_biryani_available:", is_biryani_available)
print("is_biryani:", is_biryani)

fruits = ["cherry", "mango", "apple"]
print("fruits:", fruits)
fruits[0] = "watermelon"
print(fruits)

#test
name = "Ali"  #string
marks = [85, 72, 90, 80, 85, 90, 65, 78]    #int
subjects = ("English", "Math", "Science", "Computer", "Urdu")
attendance = {"present": 22, "absent": 3}
bonus = {2, 5, 10}

print("student name:", name)
print(marks)

total = sum(marks)
percentage = (total / 500) * 100

print("Total Marks:", total)
print("Percentage:", percentage)

percentage = 77.5

if percentage >= 80:
    grade = "A"

elif percentage >= 70:
    grade = "B"

elif percentage >= 60:
    grade = "C"

else:
    grade = "D"

print("Grade:", grade)

marks.append(66)
print(marks)
print(subjects)

marks = {85, 72, 80, 85,90, 90, 66, 66}
print(marks)