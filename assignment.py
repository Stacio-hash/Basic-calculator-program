#This is a basic calculator program
#Ask user to input the first number
num1=float(input("Enter first number: "))

#Ask user to input the second number
num2=float(input("Enter second number: "))

#Ask user to input the operation
operation=input("Enter operation (+, -, *, /): ")   

#Calculate and provide result of operation
#Addition
sum_result=num1 + num2
print(sum_result)

#Subtraction
sub_result=num1 - num2
print(sub_result)

#Multiplication
mul_result=num1 * num2
print(mul_result)

#Division
div_result=num1 / num2
print(div_result)
