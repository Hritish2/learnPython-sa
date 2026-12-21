def get_average_rating(rating=[float]):
    try:
        print (rating)
        total = sum(rating)
        if len(rating) == 0:
            raise ZeroDivisionError
        average = total / len(rating)
        return round (average, 2)
    
    except ZeroDivisionError:
        return "No ratings available to calculate average."

    except TypeError:
        return "Invalid input: Please provide a list of numbers."
    

print(get_average_rating([0])) 
