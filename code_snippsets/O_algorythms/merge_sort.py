def merge(left, right):
    i = 0
    j = 0
    result = []

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid_ind = len(arr) // 2
    left = merge_sort(arr[:mid_ind])
    right = merge_sort(arr[mid_ind:])

    return merge(left, right)

arr = [5, 6, 3, 3, 1, 0]
print(merge_sort(arr))
