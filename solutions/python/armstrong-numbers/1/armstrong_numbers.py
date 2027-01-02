def is_armstrong_number(number):
    digits=str(number)        #convert number to string
    num=len(digits)            #calculte length for power
    total=0                    
    for digit in digits:
        total+=int(digit)**num    #checking for Armstrong number
    if total == number:
        return True
    return False