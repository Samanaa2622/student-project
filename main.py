from student import Avg, Max, Min, check_status

name = input("Enter student name: ")
grades = [20, 15, 17, 18]

avg = Avg(grades)

print("student:", name)
print("Avg =", avg)
print("max =", Max(grades))
print("status =", check_status(avg))
print("min =", Min(grades))