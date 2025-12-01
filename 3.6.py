print("micwin2135")
def main():
    functionOne()
    sumResult = functionTwo()
    numericID = functionThree(sumResult)
    print(f'functionThree returned the value of {numericID}.')
def functionOne():
    print("micwin2135")  

def functionTwo():
    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    
    sumResult = num1 + num2
    print(f"The sum of {num1} and {num2} is {sumResult}.")
    return sumResult


def functionThree(sumValue):
    if sumValue > 5:
        print("The sum is greater than 5.")
    else:
        print("The sum is 5 or less.")
    
    return 2135
main()
