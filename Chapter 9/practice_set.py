# Problem 1
# poem = open("poem.txt")
# data = poem.read()
# if("twinkle" in data.lower()):
#     print("Twinkle is present in the file")
# else:
#     print("Twinkle is not present in the file")
# poem.close()

# Problem 2
# import random

# def game():
#     print("You are playing the game...")
#     score = random.randint(1, 62)
#     with open("highScore.txt") as f:
#         highScore = f.read()
#         if(highScore != ""):
#             highScore = int(highScore)
#         else:
#             highScore = 0
    
#     print(f"Your score: {score}")
#     if(score > highScore or highScore == ""):
#         with open("highScore.txt", "w") as f:
#             f.write(str(score))

#     return score

# game()


# Problem 3
# def generateTable(n):
#     table = ""
#     for i in range(1, 11):
#         table += f"{n} X {i} = {n*i}\n"

#     with open(f"table/table_{n}.txt", "w") as f:
#         f.write(table)

# for i in range(2,21):
#     generateTable(i)


# Problem 4
# word = "Twinkle"

# with open("poem.txt") as f:
#     content = f.read()

# contentNew = content.replace(word, "Tara")

# with open("poem.txt", "w") as f:
#     content = f.write(contentNew)

# Problem 5
# words = ["Twinkle", "Star", "diamond"]

# with open("poem.txt") as f:
#     content = f.read()

# for word in words:
#     content = content.replace(word, "#" * len(word))

# with open("poem.txt", "w") as f:
#     content = f.write(content)

# Problem 6
# with open("log.txt") as f:
#     content = f.read()

# if("python" in content):
#     print("Yes python is present")
# else:
#     print("Python is not present")

# Problem 7

# with open("log.txt") as f:
#     lines = f.readlines()

# lineNo = 1
# for line in lines:
#     if("python" in line):
#         print(f"Yes python is present. Line no {lineNo}")
#         break
#     lineNo += 1

# else:
#     print("Python is not present")

# Problem 8
# with open("this.txt") as f:
#     content = f.read()

# with open("this_copy.txt", "w") as f:
#     f.write(content)

# Problem 9
# with open("this.txt") as f:
#     content1 = f.read()

# with open("this_copy.txt") as f:
#     content2 = f.read()

# if(content1 == content2):
#     print("Files are identical")
# else:
#     print("Files are not identical")

# Problem 10
# with open("this_copy.txt", "w") as f:
#     f.write("")

# Problem 11
with open("this_copy.txt") as f:
    content2 = f.read()