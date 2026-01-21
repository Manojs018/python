work_hours = [int(x) for x in input("Enter hours,seperated by space").split()]
cost = int(input("Enter a cost"))

total_hours = sum(work_hours)

total_salary = cost * total_hours

print(total_salary)