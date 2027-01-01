def selection_sort(arr):
    for i in range(len(arr) - 1): 
        min_indx = i

        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_indx]:
                min_indx = j

        if min_indx == i:
            print("No item change")
        else:
            arr[i], arr[min_indx] = arr[min_indx], arr[i]

arr = [5, 2, 8, 1, 9, 3]

selection_sort(arr)
print(arr)