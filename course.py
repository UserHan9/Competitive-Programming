# array = [3,1,4,2,5]
# prefix sum = [3,4,8,10,15]

array = [3,1,4,2,5]

prefix=[0]
for x in array:
    prefix.append(prefix[-1] + x)
    print(prefix)