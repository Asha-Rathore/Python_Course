a = "Asha"
b = 'Asha'
c = '''Asha'''

print(a)
print(b)
print(c)

nameShort = a[0:3] # start from index 0 all the way till 3 (excluding 3)

# print(nameShort)

print(a[-3:])

#Skip value

r = "0123456789"
print(r[0:7:2]) 

print(len(r))
print(r.endswith("89"))
print(a.endswith("a"))
print(a.startswith("As"))
print(a.capitalize())