#Create a fuction
def sayHello(name):
    print(f'Hello {name}!')


# sayHello('John Doe')

# Return values
def getSum(num1,num2):
    total = num1 +num2
    return total

print(getSum(3,4))

# Lambda function
getSum2 = lambda num1,num2: num1 + num2

print(getSum2(5,6))