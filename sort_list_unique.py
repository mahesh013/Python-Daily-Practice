num=[3,1,4,1,5,9,2,6,5,3,5]

unique=[]
for n in num:
    if n not in unique:
        unique.append(n)
        
unique.sort()
print(unique)