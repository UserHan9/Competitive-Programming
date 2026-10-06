# array = [3,1,4,2,5]
# prefix sum = [3,4,8,10,15]

array = [3,1,4,2,5]

prefix=[0]
for x in array:
    prefix.append(prefix[-1] + x) # prefix[-1] means the last element of the list of prefix
                                  # each iteration want to add x to the running total and is always the last element of the list.
                                  # prefix[-1] + x -> previous total + new element
    print(prefix)