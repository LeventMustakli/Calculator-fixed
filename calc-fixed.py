import tkinter as tk
import math


button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"], 
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]


def on_click(value):
    current = display.get()

    if value == "AC":
        display.delete(0, tk.END)

    elif value == "+/-":
        if current.startswith("-"):
            display.delete(0)
        else:
            display.insert(0, "-")

    elif value == "=":
        try:
            expression = current.replace("×", "*").replace("÷", "/")
            result = eval(expression)
            display.delete(0, tk.END)
            display.insert(tk.END, str(result))
        except:
            display.delete(0, tk.END)
            display.insert(tk.END, "Грешка")

    elif value == "√":
        try:
            number = float(current)
            result = math.sqrt(number)
            display.delete(0, tk.END)
            display.insert(tk.END, str(result))
        except:
            display.delete(0, tk.END)
            display.insert(tk.END, "Грешка")

    elif value == "%":
        try:
            number = float(current)
            result = number / 100
            display.delete(0, tk.END)
            display.insert(tk.END, str(result))
        except:
            display.delete(0, tk.END)
            display.insert(tk.END, "Грешка")

    else:
        display.insert(tk.END, value)


root = tk.Tk()
root.title("Моят Калкулатор")


display = tk.Entry(root, font=("Arial", 20), borderwidth=5, relief="ridge", justify="right")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)


for r, row in enumerate(button_values):
    for c, val in enumerate(row):
        
        if val in right_symbols:
            bg_color = "#f39c12" 
        elif val in top_symbols:
            bg_color = "#95a5a6" 
        else:
            bg_color = "#ecf0f1" 

        button = tk.Button(root, text=val, width=6, height=2, font=("Arial", 18),
                           bg=bg_color, command=lambda v=val: on_click(v))
        button.grid(row=r+1, column=c, padx=5, pady=5)


root.mainloop()
