# Read File

rf = open("file.txt")
# readData = rf.read()

lines = rf.readlines()
print(lines)
# print(readData)
rf.close()

# You can also read as:
with open("file.txt") as f:
    print(f.read())

# Write File
st = "Mein Name ist Asha"
wf = open("myFile.txt", "w")
writeData = wf.write(st)
wf.close()