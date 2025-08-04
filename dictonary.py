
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
minimum1=[]
lst2=[]

for i in range(0, n):
    ele = input()
    # adding the element
    lst2.append(ele)
print(lst2)
middle = len(lst) // 2
#print(lst2)
total=0
ele=0
for i in lst:
    if i<lst[middle]:
       minimum.append(i)
    for j in lst2:
        if j<lst[middle]:
         minimum1.append(j)
print(minimum)
print(minimum1)

while(ele < len(minimum)):
    total = total + int(minimum1[(ele)])
    ele += 1
print (total)
