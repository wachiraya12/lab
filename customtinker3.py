import tkinter as tk
def greet():
    name = entry. get()
    output_label.config(text=f"Welcome, {name}!")
root = tk. Tk()
root. title("App 3: User Input")
tk. Label(root, text="Enter your name:").pack(pady=5)
entry = tk. Entry(root)
entry . pack (pady=5)
tk. Button(root, text="Submit", command=greet).pack(pady=5)
output_label = tk. Label(root, text="")
output_label.pack(pady=10)
root.mainloop()