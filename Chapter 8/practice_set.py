# Problem 1
# def greatest(a,b,c):
#     if(a>b and a>c):
#         return a
#     elif(b>a and b>c):
#         return b
#     elif(c>b and c>a):
#         return c
    
# a = 1
# b = 2
# c = 3

# print(greatest(a,b,c))

# Problem 2
# def f_to_c(f):
#     c = 5*(f-32)/9
#     return c

# f = int(input("Enter temperature in F "))
# c = f_to_c(f)
# print(f"{round(c, 2)}\u00B0C")


# Problem 3
# print("a")
# print("b")
# print("c", end="")
# print("d", end="")

# Problem 4
# def sum(n):
#     if(n == 1):
#         return 1
#     return sum(n-1) + n

# print(sum(4))

# Problem 5
# def pattern(n):
#     if(n==0):
#         return
#     print("*" * n)
#     pattern(n-1)

# pattern(6)

# Problem 6
# def inchTocm(inch):
#     return inch * 2.54

# n = int(input("Enter value in inches: "))

# print(f"The value in cm is {inchTocm(n)}")

# Problem 7
# def rem(l, word):
#     n = []
#     for item in l:
#         if not(item == word):
#             n.append(item.strip(word))
#     return n
# l = ["Harry", "Rohan", "Shubham", "an"]

# print(rem(l, "an"))

# Problem 8
def multiply(n):
    for i in range(1, 11):
        print(f"{n} X {i} = {n*i}")

multiply(5)