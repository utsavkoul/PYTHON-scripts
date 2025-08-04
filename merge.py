
'''def merge(self,arr, l, m, r): 
        n1=l-m+1
        n2=r-m
        arr1=[0]*n1
        arr2=[0]*n2
      
        for i in range(n1):
            arr1=arr[l+1]
        for j in range(n2):
            arr2=arr[m+1+j]
        i=0
        j=0
        k=0
        while i<n1 and j<n2:
            
                if arr1[i]<=arr2[j]:
                   arr[k]=arr1[i]
                   i+=1
                else:
                   arr[k]=arr2[j]
                   j+=1
                k+=1
        while i < n1:
              arr[k] = L[i]
              i += 1
              k += 1
        while j < n2:
              arr[k] = R[j]
              j += 1
              k += 1
def mergeSort(arr, l, r):
    if l<r:
        mid=(l+r)//2
        mergeSort(arr,l,mid)
        mergeSort(arr,mid,r)
        merge(arr,l,mid,r)
arr=[1,2,3,10,10,18,10]
mergeSort(arr,1,10)


'''
def power(N,R):
        # If x^0 return 1
      if (R == 0):
        return 1
      elif (int(R % 2) == 0):
        p=(power(N, int(R / 2)) *
                power(N, int(R / 2)))
      else:
        p=(N * power(N, int(R / 2)) *
                power(N, int(R / 2)))
      return (p)
print(p(power(10,9)+7))
