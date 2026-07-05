def add(x, y):
    return x + y
def substract(x, y):
    return x - y
def multiply(x, y):
    return x * y 
def divide(x, y):
    return x / y 
print("welcome to the calculator!")
print("choose an operator:")
print("1. add")
print("2. substract")
print("3. multiply")
print("4. divide")
choice = input("enter your choice(1/2/3/4): ")
num1 = float(input("enter first number: "))
num2 = float(input("enter your secomd number: "))
if choice == '1':
    print("Result:", add(num1,num2))
elif choice =='2':
    print("Result:", substract(num1,num2))
elif choice =='3':
    print("Result:", multiply(num1,num2))
elif choice =='4':
    print("Result:", divide(num1,num2))
else:
    print("invalid choice")
    
