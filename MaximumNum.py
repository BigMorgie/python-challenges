def find_max(numbers):
    
    max_value = numbers[0] 
    for number in numbers:
        if number > max_value:
            max_value = number 
    return max_value
print(find_max([4,9,1,17,2]))
print(find_max([-5,-9,-2,-12]))
print(find_max([42]))