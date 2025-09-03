import tkinter as tk

# Create main window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)

# Entry field
entry = tk.Entry(root, font=("Arial", 18), borderwidth=5, relief="ridge", justify="right")
entry.grid(row=0, column=0, columnspan=4, ipady=10, pady=10)

# Function to handle button clicks
def click(button_text):
    if button_text == "=":
        try:
            result = eval(entry.get())  # evaluate expression
            entry.delete(0, tk.END)
            entry.insert(tk.END, result)
        except:
            entry.delete(0, tk.END)
            entry.insert(tk.END, "Error")
    elif button_text == "C":
        entry.delete(0, tk.END)
    else:
        entry.insert(tk.END, button_text)

# Buttons layout
buttons = [
    ("7", "8", "9", "/"),
    ("4", "5", "6", "*"),
    ("1", "2", "3", "-"),
    ("0", ".", "C", "+"),
    ("=",)
]

# Create buttons dynamically
for r, row in enumerate(buttons, 1):
    for c, char in enumerate(row):
        btn = tk.Button(root, text=char, font=("Arial", 16), width=5, height=2,
                        command=lambda ch=char: click(ch))
        btn.grid(row=r, column=c, padx=5, pady=5)

root.mainloop()