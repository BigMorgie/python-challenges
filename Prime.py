def is_prime(number):

    if number <= 1:
        return False 
    elif number == 2:
        return True
    elif number % 2 == 0:
        return False

    for i in range(3, int(number**0.5) + 1, 2):
        if number % i == 0:
            return False  
    return True  


print(is_prime(2))   
print(is_prime(11)) 
print(is_prime(15))  
print(is_prime(1))   
print(is_prime(0))