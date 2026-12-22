def add_item (item, items=[]):
    items.append(item)
    return items

print (add_item(10))
print (add_item(20))
print (add_item(30,[40]))
print (add_item(50))
