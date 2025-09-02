def quicksort(arr,left_index,right_index):
    if left_index>=right_index:
        return
    pivot_element=arr[right_index]
    pivot_index=right_index
    ptr=left_index-1
    index=left_index
    while index<pivot_index:
        if arr[index]<=pivot_element:
            ptr+=1
            arr[ptr],arr[index]=arr[index],arr[ptr]
            index+=1
        else:
            index+=1
    ptr+=1
    arr[ptr],arr[pivot_index]=arr[pivot_index],arr[ptr]
    quicksort(arr,left_index,ptr-1)
    quicksort(arr,ptr+1,right_index)

arr=[10, 20, 5, 2]
quicksort(arr,0,len(arr)-1)
print(arr)

