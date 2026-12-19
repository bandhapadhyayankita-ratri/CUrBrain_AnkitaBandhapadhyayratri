
target = input("Enter target sequence: ")
stream = input("Enter event stream: ")

i = 0
j = 0

while i < len(target) and j < len(stream):

    if target[i] == stream[j]:
        i += 1

    j += 1

if i == len(target):
    print(True)
else:
    print(False)
