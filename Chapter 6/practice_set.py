# Problem 1
# a1 = int(input("Enter number 1: "))
# a2 = int(input("Enter number 2: "))
# a3 = int(input("Enter number 3: "))
# a4 = int(input("Enter number 4: "))

# if(a1 > a2 and a1 > a3 and a1 > a4):
#     print("Greatest number is a1: ", a1)
# elif(a2 > a1 and a2 > a3 and a2 > a4):
#     print("Greatest number is a2: ", a2)
# elif(a3 > a2 and a3 > a1 and a3 > a4):
#     print("Greatest number is a3: ", a3)
# elif(a4 > a2 and a4 > a3 and a4 > a1):
#     print("Greatest number is a4: ", a4)


# Problem 2
# a1 = int(input("Enter marks 1: "))
# a2 = int(input("Enter marks 2: "))
# a3 = int(input("Enter marks 3: "))

# total_percentage = (100*(a1 + a2 + a3))/300

# if(total_percentage >= 40 and a1 >= 33 and a2 >= 33 and a3 >= 33):
#     print("You are passed", total_percentage)

# else:
#     print("You failed", total_percentage)

# Problem 3
# p1 = "Make a lot of money"
# p2 = "buy now"
# p3 = "subscribe this"
# p4 = "click this"

# message = input("Enter a message: ")

# if((p1 in message) or (p2 in message) or (p3 in message) or (p4 in message)):
#     print("This message is a spam")

# else:
#     print("Message is not a spam")

# Problem 4
# userName = input("Enter user name: ")

# if(len(userName) < 10):
#     print("Your user name contain less than 10 characters")

# else:
#     print("All is well")

# Problem 5
# l = ["Asha", "Nelson", "Jannat", "Saba"]

# name = input("Enter your name: ")

# if(name in l):
#     print("Your name is in the list")

# else:
#     print("Your name is not in the list")

# Problem 6
# marks = int(input("Enter your marks: "))

# if(marks <= 100 and marks >= 90):
#     grade = "Ex"
# elif(marks < 90 and marks >= 80):
#     grade = "A"
# elif(marks < 80 and marks >= 70):
#     grade = "B"
# elif(marks < 70 and marks >= 60):
#     grade = "C"
# elif(marks < 60 and marks >= 50):
#     grade = "D"
# elif(marks < 50):
#     grade = "F"

# print("Your grade is: ", grade)

# Problem 7
post = input("Enter the port: ")

if("Harry".lower() in post.lower()):
    print("This post is talking about harry")

else:
    print("This post is not talking about harry")