import heapq
 
def merge_sort_algo(l):
    merge_sort(l, 0, len(l)-1)
    return l

def merge_sort(l, s, e):
    if s<e:
        m=(s+e)//2
        merge_sort(l, s, m)
        merge_sort(l, m+1, e)
        merge(l,s,m,e)
    return l


def merge(l,s,m,e):
    i=s
    j=m+1
    k=0
    tmp=[None]*(e-s+1)
    while i <= m and j <= e:
        if l[i] <= l[j]:
            tmp[k]=l[i]
            i+=1
        else:
            tmp[k]=l[j]
            j+=1
        k+=1
    while i<=m:
        tmp[k]=l[i]
        i+=1
        k+=1
    while j <= e:
        tmp[k]=l[j]
        j+=1
        k+=1
    k=0
    for i in range(s, e+1):
        l[i]=tmp[k]
        k+=1
    return l


def heapify(arr, n, i):
    large = i  
    left = 2 * i + 1
    right = 2 * i + 2
    if left < n and arr[i] < arr[left]:
        large = left
    if right < n and arr[large] < arr[right]:
        large = right
    if large != i:
        arr[i], arr[large] = arr[large], arr[i]
        heapify(arr, n, large)

def heap_sort(arr):
    n = len(arr)
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)
    for i in range(n - 1, 0, -1):
        arr[i], arr[0] = arr[0], arr[i]
        heapify(arr, i, 0)
    return arr


def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    left = []
    right = []
    for x in arr[1:]:
        if x <= pivot:
            left.append(x)
        else:
            right.append(x)
    return quick_sort(left) + [pivot] + quick_sort(right)


def find_min_max(arr, low, high):
    if low == high:
        return arr[low], arr[low]
    mid = (low + high) // 2
    min1, max1 = find_min_max(arr, low, mid)
    min2, max2 = find_min_max(arr, mid + 1, high)
    return min(min1, min2), max(max1, max2)


def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1


class HashTable:
    def __init__(self, size):
        self.table = [None] * size

    def insert(self, key):
        index = key % len(self.table)
        while self.table[index] is not None:
            index = (index + 1) % len(self.table)
        self.table[index] = key


l= [5, 6, 89, 0, 33, 23, 1, 4]
print(merge_sort_algo(l))
my_list = [38, 27, 43, 3, 9, 82, 10, 15]
print(heap_sort(my_list))