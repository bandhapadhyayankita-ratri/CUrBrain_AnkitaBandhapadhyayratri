
prices = list(map(int, input("Enter sorted book prices: ").split()))
budget = int(input("Enter budget: "))

left = 0
right = len(prices) - 1

found = False

while left < right:
    total = prices[left] + prices[right]

    if total == budget:
        found = True
        break
    elif total < budget:
        left += 1
    else:
        right -= 1

print(found)
