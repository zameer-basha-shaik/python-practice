# Selection Sort
def selection_sort():
    arr = list(map(int, input("Enter Array Elements:").split(' ')))
    n = len(arr)
    min = 0

    for i in range(0,n-1):
        min = i
        for j in range(i+1,n):
            if arr[j] < arr[min]:
                min = j
            j+=1
        arr[i], arr[min] = arr[min], arr[i]
        i+=1
    print(arr)
def r_selection_sort():
    arr = list(map(int, input("Enter Array Elements:").split(' ')))
    n = len(arr)
    max = 0

    for i in range(0,n-1):
        max = i
        for j in range(i+1,n):
            if arr[j] > arr[max]:
                max = j
            j+=1
        arr[i], arr[max] = arr[max], arr[i]
        i+=1
    print(arr)

r_selection_sort()

