from collections import Counter

data = input().strip()

frequency = Counter(data)

security_key = 578378923

for digit in frequency:
    if frequency[digit] > 1:
        security_key += 1

print(security_key)