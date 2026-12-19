print("welcome to the resturent")
def total_calc(bill_amount,tip_perc):
    total=bill_amount*(1+0.01*tip_perc)
    total=round(total,2)
    print(f"please pay ${total}")

total_calc(150,20)

def by_three(number):
    if number %3 ==0:
        return cube(number)
    else:
        return false

print(by_three(9))
print(by_three(4))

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