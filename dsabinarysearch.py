# # # a=[1,2,3,4,5,6,7,8]
# # # def binarysearch(arr, target):
# # #     start=0
# # #     end=len(arr)-1
# # #     mid=(start+end)//2
# # #      # while start<=end:
    
# # #     if arr[mid]==target:
# # #         return mid
# # #     elif target>arr[mid]:
# # #         start=mid +1 
# # #         binarysearch(arr, target)

# # #     elif target<arr[mid]:
# # #         end=mid -1 
# # #         binarysearch(arr, target)
# # # print(binarysearch(a,8))
# # a=[1,2,3,4,5,6,7,8]
# # def binarySearch(arr,target):
# #     start=0
# #     end=len(arr)-1
# #     result=binarysearchrecusion(arr,target,start,end)
# #     return result
# # def binarysearchrecusion(arr,target,start,end):
# #     mid=(start+end)//2
# #     if target==arr[mid]:
# #         return mid
# #     elif target<arr[mid]:
# #         end=mid-1
# #         return binarysearchrecusion(arr,target,start,end)

# #     elif target>arr[mid]:
# #         start=mid+1
# #         return binarysearchrecusion(arr,target,start,end)

# # print(binarySearch(a,8))
# a=[1,2,6,0,3,4,0,9,8,7,6]
# def insertionsort(arr):
#     for i in range(1,len(arr)):
#         key=i
#         last=i-1
#         while last>=0 and key>arr[last]:
#             arr[last+1]=arr[last]
#             last=last-1
#         arr[last+1]=key
# print(insertionsort(a))
def sortingbubble(arr):
    for iter in range(len(arr)):

     for i in range(0,len(arr)-1-iter):
        if arr[i]>arr[i+1]:
            arr[i],arr[i+1]=arr[i+1],arr[i]
    return arr
# a=[31415926535897932384626433832795,1,3,10,3,5]

# print(sortingbubble(a))