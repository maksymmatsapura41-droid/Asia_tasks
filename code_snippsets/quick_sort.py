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

print(quick_sort([5, 8, 2, 4, 8, 1, 9, 4]))