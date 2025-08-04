min=0
max=0
arr=[1,2,3,4,5,6,7,8,9]
for i in range(len(arr)):
    if arr[i]>max:
        max=arr[i]
    if arr[i]<min:
        min=arr[i]
print(max,min)