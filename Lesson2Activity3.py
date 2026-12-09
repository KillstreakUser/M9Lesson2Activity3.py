n = int(input("Enter any number for n: "))

input("One loop -- runs once per item. Press <Enter> To Run")
for i in range(n):
    pass
print(" n =", n, "Stels =", n, " -> O(n) Linear Time")

input("Two nested loops -- runs n x n times, Press <Enter> To Run")
for i in range(n):
    for j in range(n):
        pass
print(" n =", n, " steps =", n*n, " -> O(n^2) quadratic time")