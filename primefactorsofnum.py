import math

prime_list = []

def primeFactors(num):
    """
    Returns the prime factors of a number
    """
    
    # for and while loop takes care of composite numbers
    while num % 2 == 0:
        prime_list.append(2)
        num = num/2
        
    # num will be odd by now, thus complexity can be reduced by discarding even numbers
    # sqrt is used to discard composite numbers
    for i in range(3, int(math.sqrt(num))+1, 2):
        while num%i == 0:
            prime_list.append(i)
            num = num/i

    if num > 2:
        num = int(num)
        prime_list.append(num)
    return prime_list
        
primeFactors(56)
