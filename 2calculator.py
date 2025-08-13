import tkinter as tk

def click(symbol):
    entry.insert(tk.END, symbol)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

root = tk.Tk()
root.title("Calculator")

root.geometry("300x400")

entry = tk.Entry(root, font=("Arial", 20), bd=10, justify="right")
entry.pack(fill="both", padx=10, pady=10)

buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+']
]

for row in buttons:
    frame = tk.Frame(root)
    frame.pack(expand=True, fill="both")
    for btn in row:
        if btn == '=':
            b = tk.Button(frame, text=btn, font=("Arial", 18), command=calculate)
        else:
            b = tk.Button(frame, text=btn, font=("Arial", 18), command=lambda x=btn: click(x))
        b.pack(side="left", expand=True, fill="both")

tk.Button(root, text="Clear", font=("Arial", 16), command=clear).pack(fill="both", padx=10, pady=5)

root.mainloop()-