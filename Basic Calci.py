import tkinter as tk

# Functions
def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

def equalpress():
    try:
        global expression
        total = str(eval(expression))
        equation.set(total)
        expression = total
    except:
        equation.set(" error ")
        expression = ""

def clear():
    global expression
    expression = ""
    equation.set("0")

# Main Window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x400")
root.resizable(False, False)

expression = ""
equation = tk.StringVar()
equation.set("0")

# Entry field
entry_field = tk.Entry(root, textvariable=equation, font=('Arial', 20, 'bold'),
                       bd=10, insertwidth=2, width=15, borderwidth=5,
                       relief="sunken", justify="right", bg="#D6F5F5")
entry_field.grid(row=0, column=0, columnspan=4, ipadx=5, ipady=15, pady=10)

# Button creator
def create_button(text, row, col, cmd):
    button = tk.Button(root, text=text, padx=20, pady=20, bd=5,
                       font=('Arial', 12, 'bold'),
                       command=cmd, relief="raised")
    button.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

# Row 1
create_button("C", 1, 0, clear)
create_button("(", 1, 1, lambda: press("("))
create_button(")", 1, 2, lambda: press(")"))
create_button("/", 1, 3, lambda: press("/"))

# Row 2
create_button("7", 2, 0, lambda: press("7"))
create_button("8", 2, 1, lambda: press("8"))
create_button("9", 2, 2, lambda: press("9"))
create_button("*", 2, 3, lambda: press("*"))

# Row 3
create_button("4", 3, 0, lambda: press("4"))
create_button("5", 3, 1, lambda: press("5"))
create_button("6", 3, 2, lambda: press("6"))
create_button("-", 3, 3, lambda: press("-"))

# Row 4
create_button("1", 4, 0, lambda: press("1"))
create_button("2", 4, 1, lambda: press("2"))
create_button("3", 4, 2, lambda: press("3"))
create_button("+", 4, 3, lambda: press("+"))

# Row 5
create_button("0", 5, 0, lambda: press("0"))
create_button(".", 5, 1, lambda: press("."))
create_button("%", 5, 2, lambda: press("%"))
create_button("=", 5, 3, equalpress)

# Make all rows/columns expand equally
for i in range(6):
    root.grid_rowconfigure(i, weight=1)
for j in range(4):
    root.grid_columnconfigure(j, weight=1)

root.mainloop()
