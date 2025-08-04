'''def reverseArray(arr):
    
    resarr=[]
    for i in range(len(arr)-1, -1, -1):
        arrelement=arr[i]
        resarr.append(arrelement)

    print(resarr)

arr=[1,3,5,7]
reverseArray(arr)
'''
def rotateLeft(d, arr):
    arrleft=[]
    for i in range(d-1,len(arr)-1):
        if i < len(arr):
           arrpop=arr.pop(arr[i])
           arrleft.append(arrpop)
    arrleft=arrleft+arr
    print(arrleft)
arr=[41,73,89,7,10,1,59,58,84,77 ,77, 97, 58, 1, 86, 58 ,26 ,10, 86, 51]
rotateLeft(10,arr)