def multiplier(number):
    def multiply(value):
        return number * value
    return multiply 
double = multiplier(2)
print(double(5))
print(double(10))