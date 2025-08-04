
lst = []
 
# number of elements as input
n =4
 
# iterating till the range
for i in range(0, n):
    ele = int(input())
    # adding the element
    lst.append(ele)  
 
print(lst)


numcho=int(input("Enter no"))
point=1
for i in lst:
    if numcho>i:
       
       point=point+1
else:
    
    point=point-1
print( point)
    
