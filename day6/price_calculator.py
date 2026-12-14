def calculate_total (price, discount=0.0, tax=0.13,):

    if discount > 0:
        price = price - (price * discount)
    
    if tax > 0:
         price = price + (price * tax)

    return price


print(calculate_total(100,0.12))






