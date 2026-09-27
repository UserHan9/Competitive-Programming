##Looping
for i in range(5):
    print(i)

    i = 0
    while i < 5:
        print(i);
        i+=1


##List array
nums = [2, 7, 11, 15]
nums[0]        # -> element access
nums.append(3) # -> add element
len(nums)      # -> long list


##Dictionary Hash Map
d = {}
d["apel"] = 5
print(d["apel"])       # 5
print("apel" in d)     # True