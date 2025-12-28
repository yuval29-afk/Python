print("***Welcome To Calculator***")
op = input("Enter the operation you want to perform (+, -, x, %): ")
n1 = float(input("Enter the first number: "))
n2 = float(input("Enter the second number: "))
if(op == '+'):
     print("Result: ", n1 + n2)
elif(op == '-'):
     print("Result: ", n1-n2)
elif(op == 'x'):
     print("Result: ", n1*n2)
elif(op == '%'):
    if(n2 == 0):
        print("Division with zero is not possible")
    else:
        print("Result: ", n1/n2)
else:
    print("Please Enter a valid operator")
print("Thank You")    
