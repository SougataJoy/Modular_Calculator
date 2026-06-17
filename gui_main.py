import tkinter as tk
# Import all your math classes!
from File_Calculator_Add import calculator_add
from File_Calculator_Sub import calculator_sub
from File_Calculator_Mul import calculator_mul
from File_Calculator_Div import calculator_div

# --- Functions that run when buttons are clicked ---
def perform_addition():
    try:
        a = int(entry_a.get())
        b = int(entry_b.get())
        my_calc = calculator_add()
        result = my_calc.add(a, b)
        label_result.config(text=f"Result: {a} + {b} = {result}", fg="green")
    except ValueError:
        label_result.config(text="Error: Please enter whole numbers!", fg="red")

def perform_subtraction():
    try:
        a = int(entry_a.get())
        b = int(entry_b.get())
        my_calc = calculator_sub()
        result = my_calc.sub(a, b)
        label_result.config(text=f"Result: {a} - {b} = {result}", fg="green")
    except ValueError:
        label_result.config(text="Error: Please enter whole numbers!", fg="red")

def perform_multiplication():
    try:
        a = int(entry_a.get())
        b = int(entry_b.get())
        my_calc = calculator_mul()
        result = my_calc.mul(a, b)
        label_result.config(text=f"Result: {a} x {b} = {result}", fg="green")
    except ValueError:
        label_result.config(text="Error: Please enter whole numbers!", fg="red")

def perform_division():
    try:
        a = int(entry_a.get())
        b = int(entry_b.get())
        my_calc = calculator_div()
        
        # Safety check: Prevent crashing if the user tries to divide by zero!
        try:
            result = my_calc.div(a, b)
            label_result.config(text=f"Result: {a} / {b} = {result}", fg="green")
        except ZeroDivisionError:
             label_result.config(text="Error: Cannot divide by zero!", fg="red")
             
    except ValueError:
        label_result.config(text="Error: Please enter whole numbers!", fg="red")

# --- Build the Window ---
window = tk.Tk()
window.title("My Modular Calculator")
# I made the window a bit taller (350px) to fit the new buttons!
window.geometry("300x350") 

# --- Create the UI Elements (Widgets) ---
label_instructions = tk.Label(window, text="Enter two numbers:")
label_instructions.pack(pady=10)

# Input A
entry_a = tk.Entry(window, width=10)
entry_a.pack(pady=5)

# Input B
entry_b = tk.Entry(window, width=10)
entry_b.pack(pady=5)

# Buttons (I added 'width=15' so all buttons are exactly the same size)
button_add = tk.Button(window, text="(+)", command=perform_addition, width=15)
button_add.pack(pady=5)

button_sub = tk.Button(window, text="(-)", command=perform_subtraction, width=15)
button_sub.pack(pady=5)

button_mul = tk.Button(window, text="(x)", command=perform_multiplication, width=15)
button_mul.pack(pady=5)

button_div = tk.Button(window, text="(/)", command=perform_division, width=15)
button_div.pack(pady=5)

# Result Label
label_result = tk.Label(window, text="Result will appear here", font=("Arial", 12, "bold"))
label_result.pack(pady=15)

# --- Start the App ---
window.mainloop()