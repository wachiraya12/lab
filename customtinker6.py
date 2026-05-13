import customtkinter as ctk
def update_progress (value):
    progress_bar . set (float(value))
app = ctk. CTk()
app.title("App 6: Sliders")
slider = ctk.CTkSlider(app, from_= 0, to=1, command=update_progress)
slider.pack(pady=20, padx=20)
progress_bar = ctk. CTkProgressBar(app)
progress_bar.pack(pady=20, padx=20)
progress_bar.set(0)
app.mainloop()