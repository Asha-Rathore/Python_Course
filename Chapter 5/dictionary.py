marks = {
    "Asha": 100,
    "Nelson": 100,
    "Unknown": 54
}

print(marks, type(marks))
print(marks["Asha"])

print(marks.items())
print(marks.keys())
print(marks.values())
print(marks.get("Nelson"))
marks.update({"Asha": 101, "AA": 33})
print(marks)