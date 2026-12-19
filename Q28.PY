
log = input("Enter drone path: ")

left = 0
right = len(log) - 1

valid = "NSEW"
result = True

while left < right:

    while left < right and log[left] not in valid:
        left += 1

    while left < right and log[right] not in valid:
        right -= 1

    if log[left] != log[right]:
        result = False
        break

    left += 1
    right -= 1

print(result)
