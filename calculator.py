import tkinter as tk

def click_button(value):
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, current + str(value))

def clear_entry():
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
root.configure(bg="#1c1c1c")

entry = tk.Entry(root, font=("Arial", 20), bg="#333333", fg="#FFD700", bd=0, justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', '=', '+'],
    ['C']
]

for r, row in enumerate(buttons):
    frame = tk.Frame(root, bg="#1c1c1c")
    frame.pack(expand=True, fill="both")
    for c, char in enumerate(row):
        if char == "=":
            btn = tk.Button(frame, text=char, font=("Arial", 18), bg="#FFD700", fg="#1c1c1c", command=calculate)
        elif char == "C":
            btn = tk.Button(frame, text=char, font=("Arial", 18), bg="#FF4500", fg="#FFFFFF", command=clear_entry)
        else:
            btn = tk.Button(frame, text=char, font=("Arial", 18), bg="#333333", fg="#FFD700", command=lambda ch=char: click_button(ch))
        btn.pack(side="left", expand=True, fill="both", padx=2, pady=2)

root.mainloop()
