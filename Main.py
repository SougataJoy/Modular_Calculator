from File_Calculator_Add import calculator_add
from File_Calculator_Sub import calculator_sub
from File_Calculator_Mul import calculator_mul
from File_Calculator_Div import calculator_div
from File_Display_Tools import say_hello

nm = input("What's your name? ")
# Using the function from display_tools.py
say_hello(nm)
print("press '+' to Add (A + B)")
print("press '-' to Subtract (A - B)")
print("press 'x' or '*' to Multiplication (A x B)")
print("press '/' to Divide (A / B)")
while True:
    wrk = input("What u want to do ('+'/'-'/'x'/'*'/'/')? ")
    
    # Check if what they typed is IN our list of allowed symbols
    if wrk in ['+', '-', 'x', '*', '/']:
        break  # The input is valid! Break out of the loop.
    
    # If the code reaches here, the break didn't happen
    print("Invalid Input. Please try again.")

while True:
    try:
        # Try to ask for the input and convert it to an integer
        a = int(input("Give Input A: "))
        
        # If the line above succeeds, we have our number! Break the loop.
        break 
        
    except ValueError:
        # If they typed letters or symbols, it jumps here instead of crashing
        print("Invalid input! Please enter a whole number.")
while True:
    try:
        # Try to ask for the input and convert it to an integer
        b = int(input("Give Input B: "))
        
        # If the line above succeeds, we have our number! Break the loop.
        break 
        
    except ValueError:
        # If they typed letters or symbols, it jumps here instead of crashing
        print("Invalid input! Please enter a whole number.")

if wrk == '+':
    my_calc = calculator_add()  # Using the class from File_Calculator_Add.py
    result = my_calc.add(a, b)
    print(f"The calculation result is: {a} + {b} = {result}")
elif wrk == '-':
    my_calc = calculator_sub()  # Using the class from File_Calculator_Sub.py
    result = my_calc.sub(a, b)
    print(f"The calculation result is: {a} - {b} = {result}")
elif wrk == 'x' or wrk == '*':
    my_calc = calculator_mul()  # Using the class from File_Calculator_Mul.py
    result = my_calc.mul(a, b)
    print(f"The calculation result is: {a} x {b} = {result}")
elif wrk == '/':
    my_calc = calculator_div()  # Using the class from File_Calculator_Div.py
    result = my_calc.div(a, b)
    print(f"The calculation result is: {a} / {b} = {result}")
else:
    print(f"Please enter properly")

