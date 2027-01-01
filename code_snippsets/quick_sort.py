# Task 4 from tasks_algs
# Нужен способ сортировки для большого массива случайных чисел, когда на обычных данных важна скорость. 
# Старый порядок одинаковых чисел сохранять не нужно.
# Для проверки возьми короткий массив ниже. Опорным элементом бери последний.
# Поставь его на своё место так, чтобы слева оказались меньшие числа, а справа — большие.
# Затем то же самое сделай отдельно с левой частью и отдельно с правой.

# Массив: Quick sort (simple var with comprechention expression)

def quick_sort(arr):
    if not arr:
        return arr
    pivot = arr[-1]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quick_sort(left) + middle + quick_sort(right) 

arr = [5, 8, 2, 4, 8, 1, 9, 4]

print(quick_sort(arr))

def quick_sort_v2(arr, start, end):
    if start >= end:
        return arr
    pivot_indx = partition(arr, start, end)

    quick_sort_v2(arr, start, pivot_indx - 1)
    quick_sort_v2(arr, pivot_indx + 1, end )
    return arr

def partition(part, start, end):
    pivot = part[end]
    i = start
    for j in range(start, end):
        if part[j] < pivot:
            part[i], part[j] = part[j], part[i]
            i += 1
    part[i], part[end] = part[end], part[i]
    return i

tests = [
    [5, 2, 8, 1, 9],
    [],             
    [7],            
    [1, 2, 3, 4, 5],
    [5, 4, 3, 2, 1],
    [3, 1, 3, 2, 1],
    [0, -4, 7, -1], 
]

for arr in tests:
    print(quick_sort_v2(arr, 0, len(arr) - 1))
