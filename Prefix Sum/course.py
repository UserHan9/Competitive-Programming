# array = [3,1,4,2,5]
# prefix sum = [3,4,8,10,15]

# array = [3,1,4,2,5]

# prefix=[0]
# for x in array:
#     prefix.append(prefix[-1] + x) # prefix[-1] means the last element of the list of prefix
#                                   # each iteration want to add x to the running total and is always the last element of the list.
#                                   # prefix[-1] + x -> previous total + new element
#     print(prefix)




array1 = [3, 1, 4, 2, 5]
n = len(array1)

prefix = [0] * (n + 1)
for i in range(n):
    prefix[i + 1] = prefix[i] + array1[i]

print(prefix)  # [0, 3, 4, 8, 10, 15]


# array = [1,7,3,6,5,6]
# leftsum = array[0] + array[1] + array[2]

# for i in array:
#     print(array)





def range_sum(prefix,l,r):
    return prefix[r + 1] - prefix[l]

A = [2, 7, 1, 8, 2, 8]
prefix = [0]
for x in A:
    prefix.append(prefix[-1] + x)

print(range_sum(prefix, 0, 5))  
print(range_sum(prefix, 3, 3))  
print(range_sum(prefix, 1, 4))  

B = [1, 2, 3, 4, 5, 6]
k = 3
n = len(B)

prefix = [0]
for x in B:
    prefix.append(prefix[-1] + x)

best = 0
for i in range(n - k + 1):
    total = prefix[i + k] - prefix[i]
    best = max(best, total)

print(best)  