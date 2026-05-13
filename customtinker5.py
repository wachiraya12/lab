import customtkinter as ctk
app = ctk.CTk()
app. title("App 5: Grid Layout")
for i in range(3):
    for j in range(6):
        btn = ctk.CTkButton(app, text=f"Row {i}, Col {j}", width=100)
        btn.grid(row=i,column=j, padx=10, pady=10)
app.mainloop()