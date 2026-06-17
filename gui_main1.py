import tkinter as tk
# Import all your math classes!
from File_Calculator_Add import calculator_add
from File_Calculator_Sub import calculator_sub
from File_Calculator_Mul import calculator_mul
from File_Calculator_Div import calculator_div
# Import your checking function from your controller file
from Overall_Controller import only_allow_integers


# --- Build the Window ---
window = tk.Tk()
window.title("My Modular Calculator")
# I made the window a bit taller (350px) to fit the new buttons!
window.geometry("300x350") 

# --- Dropdown Menu Action Handlers ---
def menu_new_action():
    # Example action: Wipes the inputs to start fresh
    entry_a.delete(0, tk.END)
    entry_b.delete(0, tk.END)
    label_result.config(text="Cleared fields for a new file!", fg="blue")

def menu_open_action():
    label_result.config(text="Open Option Clicked", fg="blue")

def menu_save_action():
    label_result.config(text="Save Option Clicked", fg="blue")

def menu_save_as_action():
    label_result.config(text="Save As Option Clicked", fg="blue")


# --- Configure the Menu System ---
# 1. Create the overarching Menu Bar container
menubar = tk.Menu(window)

# 2. Create the "File" dropdown panel
# tearoff=0 prevents users from detaching the menu into an ugly separate floating pop-up box
file_dropdown = tk.Menu(menubar, tearoff=0)

# 3. Add entries to the dropdown panel
file_dropdown.add_command(label="New", command=menu_new_action)
file_dropdown.add_command(label="Open", command=menu_open_action)
file_dropdown.add_command(label="Save", command=menu_save_action)
file_dropdown.add_command(label="Save as", command=menu_save_as_action)

# 4. Bind the vertical dropdown panel underneath the horizontal header word "File"
menubar.add_cascade(label="File", menu=file_dropdown)

# 5. Tell the main window to render this menu system at the top
window.config(menu=menubar)

# --- Create the UI Elements (Widgets) ---
label_instructions = tk.Label(window, text="Enter Two numbers:")
label_instructions.pack(pady=10)

# 2. Register the validation helper with Tkinter
v_cmd = window.register(only_allow_integers)

frame_01 = tk.Frame(window)
frame_01.pack(pady=15)
# Input A
label_a = tk.Label(frame_01, text="A: ", font=("Arial", 11, "bold"))
label_a.pack(side="left")
entry_a = tk.Entry(frame_01, width=10, validate="key", validatecommand=(v_cmd, '%P'))
entry_a.pack(side="left",padx=(0, 15))

# Input B
label_b = tk.Label(frame_01, text="B: ", font=("Arial", 11, "bold"))
label_b.pack(side="left")
entry_b = tk.Entry(frame_01, width=10, validate="key", validatecommand=(v_cmd, '%P'))
entry_b.pack(side="left",pady=5)

frame_02 = tk.Frame(window)
frame_02.pack(pady=15)

def click_add():
    my_calc = calculator_add()
    res = my_calc.add(int(entry_a.get()), int(entry_b.get()))
    label_result.config(text=f"Result: = {res}", fg="green")

button_add = tk.Button(
    frame_02, 
    text="(+)", 
    command=click_add, 
    width=5)
button_add.pack(side="left",pady=5)

def click_sub():
    my_calc = calculator_sub()
    res = my_calc.sub(int(entry_a.get()), int(entry_b.get()))
    label_result.config(text=f"Result: = {res}", fg="green")

button_sub = tk.Button(
    frame_02, 
    text="(-)", 
    command=click_sub, 
    width=5)
button_sub.pack(side="left",pady=5)

def click_mul():
    my_calc = calculator_mul()
    res = my_calc.mul(int(entry_a.get()), int(entry_b.get()))
    label_result.config(text=f"Result: = {res}", fg="green")

button_mul = tk.Button(
    frame_02, 
    text="(x)", 
    command=click_mul, 
    width=5)
button_mul.pack(side="left",pady=5)

def click_div():
    val_b = entry_b.get()
    if int(val_b) == 0:
        label_result.config(text=f"Lower can't be Zero", fg="red")
    else:
        my_calc = calculator_div()
        res = my_calc.div(int(entry_a.get()), int(entry_b.get()))
        label_result.config(text=f"Result: = {res}", fg="green")

button_div = tk.Button(
    frame_02, 
    text="(/)", 
    command=click_div, 
    width=5)
button_div.pack(side="left",pady=5)

# Result Label
label_result = tk.Label(window, text="Result will appear here", font=("Arial", 12, "bold"))
label_result.pack(pady=15)

# --- Start the App ---
window.mainloop()
