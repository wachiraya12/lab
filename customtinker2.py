import tkinter as tk
def change_text():
    label.config(text="Button Clicked!", fg="blue")
root = tk.Tk()
root.title("App 2: Interactions")
label = tk. Label(root, text="Click the button below", font=("Arial", 12))
label.pack(pady=10)
button = tk.Button(root, text="Click Me", command=change_text)
button.pack(pady=10)
root.mainloop()