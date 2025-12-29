def bubblesort(arr):
    n=len(arr)
    for i in range(n-1,-1,-1):
        for j in range(i+1):
            arr[j]>arr[i]:
              arr[i],arr[j]=arr[j],arr[i]
    return arr
arr=[1,4,65,7,5,9,6,10]
print(bubblesort(arr))
    