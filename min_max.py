def min_max(a,i,j):
    if i == j :
        return a[i],a[i]
    elif i == j-1 :
        if a[i] < a[j] :
            return a[i],a[j]
        else :
            return a[j],a[i]
    else :
        mid = (i+j)//2
        min1,max1 = min_max(arr, i, mid)
        min2,max2 = min_max(arr, mid+1, j)
        min_val = min(min1,min2)
        max_val = max(max1,max2)
        return min_val,max_val
n = int(input("Enter array size : "))
arr = list(map(int,input("Enter Elements in array :").split()))
minimum,maximum = min_max(arr, 0, n-1)
print("Minimum value of the array : ",minimum)
print("Maximum value of the array : ",maximum)
        
            
