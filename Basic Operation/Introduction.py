##Looping
for i in range(5):
    print(i)

    i = 0 # -> increase looping
    while i < 5:
        print(i);
        i+=1


    count = 10 # --> decerease looping
    while count > 0:
        print(count);
        count -= 1

    nilai = [70, 85, 90, 60, 75] # --. list and looping
    for i in nilai:
        print(nilai)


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