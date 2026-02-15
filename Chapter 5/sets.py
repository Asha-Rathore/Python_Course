s = {1, 5, 32, "Asha"}

e = set() #empty set
# s = {} -> empty dictionary

print(type(s))
print(type(e))

print(s)

s.add(4)
print(s)

s1 = {1, 45, 6}
s2 = {7, 8, 1, 78}

print(s1.union(s2))
print(s1.intersection(s2))