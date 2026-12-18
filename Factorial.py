def Factorial(x):
    '''this is a recursive function to find the factorial of an integer'''

    if x==0 or x==1:
        return 1
    else:

        return x*Factorial(x-1)

print(Factorial.__doc__)
print("the Factorial of 0:",Factorial(0))
print("the Factorial of 1:",Factorial(1))
print("the Factorial of 2:",Factorial(2))
print("the Factorial of 5:",Factorial(5))
print("the Factorial of 10:",Factorial(10))