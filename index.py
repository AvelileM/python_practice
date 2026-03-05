x = [100, 200]
# y = x.append(300)
# print(type(y))
# print(x.extend(300))

# print(x)
# print(y)

z = []
for i in x:
    z.append(f"R{i}")
print(z)


allNum = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21]
# print(sum(allNum))
total = 0
for i in allNum:
    total+=i
print(total)


for n in allNum:
    if n%2==0:
        print(n)

amount = 23.35
amoun = 12.3456 
print(f"{amoun:.2f}")
print(f"{amount:.1f}")
