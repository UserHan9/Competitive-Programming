list =  [64, 34, 25, 12, 22, 11, 90, 5]                        

n = len(list) # 8
for i in range(n-1): # 0 1 2 3 4 5 6 An outer loop
 for j in range(n-i-1): # The inner loop, where j points to the position that will be compared with its neighbor
  if list[j] > list[j+1]: # Compares two adjacent elements. If the left one is greater than the right one, the order is wrong
   list[j], list[j+1] = list[j+1], list[j] # Swaps those two elements at once

 print(list)