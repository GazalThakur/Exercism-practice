def square(number):
    if number<1 or number>64:
        raise ValueError("square must be between 1 and 64")
    return 2**(number-1)        #each square has twice as many grains as previous one


def total():
    return 2**64-1    # The total number of grains is the sum of a geometric series: 2**n -1
