items = ["apple", "mango", "rotten mango", "banana", "stop", "orange"]
n = 0
for item in items:
    if item == "stop":
        break
    if "rotten" in item:
        continue
    n += 1


print(f"good items: {n}")
