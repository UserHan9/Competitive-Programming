list =  [64, 34, 25, 12, 22, 11, 90, 5]                        

n = len(list)
for i in range(n-1):
 for j in range(n-i-1):
  if list[j] > list[j+1]:
   list[j], list[j+1] = list[j+1], list[j]

 print(list)