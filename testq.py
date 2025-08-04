
lst = []
 
# number of elements as input
n = int(input())
 
# iterating till the range
for i in range(0, n):
    ele = input()
    # adding the element
    lst.append(ele)  
 
print(lst)
minimum=[]
'''lst2=[]
tq=0
for i in range(0, n):
    ele = input()
    # adding the element
    lst2.append(ele)'''
middle = len(lst) // 2
#print(lst2)
total=0
ele=0
for i in lst:
    if i<lst[middle]:
       minimum.append(i)
while(ele < len(minimum)):
    total = total + int(minimum[int(ele)])
    ele += 1
print (total)
