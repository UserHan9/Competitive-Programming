array = [1,8,7,9,2,12,11]
l = len(array)

for i in range(l - 1):
    for j in range (l-1-i):
        if array[j] > array[j+1]:
            array[j], array[j+1] = array[j+1], array[j]

print(array)



def linearSearch(arr, targetval):
    for i in range(len(arr)):
        if arr[i] == targetval:
            return i
        return -1

mylist = [3, 7, 2, 9, 5, 1, 8, 4, 6]
x = 4

result = linearSearch(mylist,x)
if result != -10:
    print("found ", result)
else:
    print("no found")