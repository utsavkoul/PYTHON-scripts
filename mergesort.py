def mergeSort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]
    left_half = mergeSort(left_half)
    right_half = mergeSort(right_half)
    return merge(left_half, right_half)


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1
    return result
'''def merge(self, nums1arr: list[int], m: int, nums2: list[int], n: int) -> None:
    num1arr=[]
    num2arr=[]
    for num1 in range(m):
        num1arr.append(nums1arr[num1])
    for num2 in range(n):
        num2arr.append(nums2[num2])
    print(nums1,nums2)
    nums1=[]
    print(nums1) 
    i = j = 0
    while i < len(num1arr) and j < len(num2arr):
          if num1arr[i] <= num2arr[j]:
            nums1.append(num1arr[i])
            i += 1
          else:
            nums1.append(num2arr[j])
            j += 1
    while i < len(num1arr):
          nums1.append(num1arr[i])
          i += 1
    while j < len(num2arr):
         nums1.append(num2arr[j])
         j += 1
         
    return nums1'''
arr=[54,26,93,17,77,31,44,55,20]
print(mergeSort(arr))