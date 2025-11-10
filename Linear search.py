arr1 = [1, 1, 2, 3, 4, 5]
arr2 = [2, 3, 4, 4, 5, 6]

arr3 = sorted(arr1 + arr2)  # Merge and sort

l = 0
for r in range(1, len(arr3)):
    if arr3[r] != arr3[l]:
        l += 1
        arr3[l] = arr3[r]

# The unique portion is arr3[:l+1]
print(arr3[:l+1])
arr=[1,2,4,5]
def find_missing_bruteforce(arr, n):
    for i in range(1, n + 1):
        if i not in arr:   # Linear search in arr
            return i
    return -1 # if no element is missing
find_missing_bruteforce(arr,5)
print(arr)




