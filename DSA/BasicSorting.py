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
        arr[i], arr[max] = arr[max], arr[i]
    print(arr)

def adj_bubble_sort():
    arr = list(map(int, input("Enter Array Elements:").split(' ')))
    n = len(arr) - 1
    is_swapped = False

    while n!=0:
        for j in range(0,n-1):
            if arr[j]>arr[j+1]:
                is_swapped = True
                arr[j], arr[j+1] = arr[j+1], arr[j]
        if not is_swapped:
            break
        n-=1
    print(arr)

def r_adj_bubblesort():
    arr = list(map(int, input("Enter Array Elements:").split(' ')))
    n = len(arr) - 1
    is_swapped = False

    while n!=0:
        for j in range(0,n):
            if arr[j]<arr[j+1]:
                is_swapped = True
                arr[j], arr[j+1] = arr[j+1], arr[j]
        if not is_swapped:
            break
        n-=1
    print(arr)

def insertion_sort():
    arr = list(map(int, input("Enter Array Elements:").split(' ')))
    n = len(arr)

    for i in range(0,n):
        j = i 
        while(j>0 and arr[j]<arr[j-1]):
            arr[j], arr[j-1] = arr[j-1], arr[j]
            j-=1
    print(arr)

def r_insertion_sort():
    arr = list(map(int, input("Enter Array Elements:").split(' ')))
    n = len(arr)

    for i in range(0,n):
        j = i 
        while(j>0 and arr[j]>arr[j-1]):
            arr[j], arr[j-1] = arr[j-1], arr[j]
            j-=1
    print(arr)

def merge_sort():
    arr = list(map(int, input("Enter Array Elements:").split(' ')))
    n = len(arr)

    def mergesort(arr,low,high):
        if low >= high:
            return
        mid = (low+high) // 2
        mergesort(arr, low, mid)
        mergesort(arr, mid+1,high)
        merge(arr, low, mid, high)


    def merge(arr, low, mid, high):
        left = low
        right = mid+1
        temp = []
        while(left<=mid and right<=high):
            if arr[left] < arr[right]:
                temp.append(arr[left])
                left+=1
            elif arr[left] > arr[right]:
                temp.append(arr[right])
                right+=1
            else:
                temp.append(arr[left])
                temp.append[arr[right]]
                left+=1
                right+=1
        while(left<=mid):
            temp.append(arr[left])
            left+=1
        while(right<=high):
            temp.append(arr[right])
            right+=1
        for j in range(low, high+1):
            arr[j] = temp[j-low]
        
    mergesort(arr,0,n-1)
    print(arr)


def r_merge_sort():
    arr = list(map(int, input("Enter Array Elements:").split(' ')))
    n = len(arr)

    def rmergesort(arr,low,high):
        if low >= high:
            return
        mid = (low+high) // 2
        rmergesort(arr, low, mid)
        rmergesort(arr, mid+1,high)
        merge(arr, low, mid, high)

    

    def merge(arr, low, mid, high):
        left = low
        right = mid+1
        temp = []
        while(left<=mid and right<=high):
            if arr[left] > arr[right]:
                temp.append(arr[left])
                left+=1
            elif arr[left] < arr[right]:
                temp.append(arr[right])
                right+=1
            else:
                temp.append(arr[left])
                temp.append(arr[right])
                left+=1
                right+=1
        while(left<=mid):
            temp.append(arr[left])
            left+=1
        while(right<=high):
            temp.append(arr[right])
            right+=1
        for j in range(low, high+1):
            arr[j] = temp[j-low]
        
    rmergesort(arr,0,n-1)
    print(arr)

r_merge_sort()
            


    
        


    


    

    
