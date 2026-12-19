
arr = list(map(int, input("Enter array elements: ").split()))

slow = 0

for fast in range(len(arr)):
    if arr[fast] % 2 == 0:
        arr[slow], arr[fast] = arr[fast], arr[slow]
        slow += 1

print("Array after segregation:", arr)
