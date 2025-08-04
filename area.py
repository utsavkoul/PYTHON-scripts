n1=[]
lst = []
 
# number of elements as input
n = int(input())
 
# iterating till the range
for i in range(0, n):
    ele = input()
    # adding the element
    n1.append(ele)
for i in range(0, n):
    ele = input()
    # adding the element
    lst.append(ele)
def radius1(x,x1,y,y1):
    radius=((x-x1)**2 + (y-y1)**2)^2
    return radius
r1=radius1(1,2)
r2=radius1()
area1=3.14*r1**2
area2=3.14*r2**2
if area2>area1:
    print ("Shiva pay for reaining")
else:
    print("Krishna pay for remaning")
cost=20*(area1-area2)
print(cost)
    
