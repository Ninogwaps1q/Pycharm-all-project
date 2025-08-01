
fNum = float(input("Enter first number: "))
sNum = float(input("Enter second number: "))
ope = input("Choose an operation: ")

result = None

if ope == '+':
    result = fNum + sNum
elif ope == '-':
    result = fNum - sNum
elif ope == '*':
    result = fNum * sNum
elif ope == '/':
    if sNum == 0 or fNum == 0:
        print("\nError: Division by zero is not allowed")
    else:
        result = fNum / sNum
else:
    print("\nInvalid operation. Please choose +,-,*,/.")

if ope == '+' or ope == '-' or ope == '*' or (ope == '/' and fNum > 0 and sNum > 0):
    print("\nThe result is "+str(result))