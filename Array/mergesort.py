inversion_count=0

def merge_sort(arr,l,r):
    global inversion_count
    if l>=r:
        return [arr[l]]
    midpoint=(l+r)//2
    left_array=merge_sort(arr,l,midpoint)
    right_array=merge_sort(arr,midpoint+1,r)
    i,j=0,0
    new_array=[]
    while i<len(left_array) and j<len(right_array):
        if left_array[i]<right_array[j]:
            new_array.append(left_array[i])
            i+=1
        else:
            inversion_count+=len(left_array)-i
            new_array.append(right_array[j])
            j+=1
    if i<len(left_array):
        new_array.extend(left_array[i:])
    if j<len(right_array):
        new_array.extend(right_array[j:])
    return new_array
arr=[i for i in range(1000,0,-1)]
print(merge_sort(arr,0,len(arr)-1))
print(inversion_count)