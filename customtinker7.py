"""
PURPOSE: Create a professional AI model loading screen with real-time progress.
THEORY: GUI loops are 'blocking'. We use the .after() method to simulate background tasks.
HINT: Use 'determinate' mode for progress bars when the total duration is known.
"""
import customtkinter as ctk # Import the modern toolkit

class Lab1(ctk.CTk):
    def __init__(self):
        super().__init__() # Initialize the main window
        
        # --- WINDOW CONFIGURATION (75% Centered) ---
        screen_w = self.winfo_screenwidth() # Get monitor width
        screen_h = self.winfo_screenheight() # Get monitor height
        w, h = int(screen_w * 0.75), int(screen_h * 0.75) # Calculate 75% size
        x, y = (screen_w // 2) - (w // 2), (screen_h // 2) - (h // 2) # Find center
        self.geometry(f"{w}x{h}+{x}+{y}") # Set window geometry
        self.title("Lab 1: AI System Initializer") # Set professional title
        ctk.set_appearance_mode("dark") # Enable modern dark theme
        
        # --- THEORY & HINT PANEL ---
        self.info_frame = ctk.CTkFrame(self, fg_color="#1e1e1e") # Create info container
        self.info_frame.pack(fill="x", padx=20, pady=10) # Position at top
        self.theory_lbl = ctk.CTkLabel(self.info_frame, text="THEORY: .after() allows non-blocking updates.", text_color="cyan")
        self.theory_lbl.pack() # Display theory
        self.hint_lbl = ctk.CTkLabel(self.info_frame, text="HINT: Always update UI variables via .configure().", text_color="gray")
        self.hint_lbl.pack() # Display hint

        # --- INPUT SECTION ---
        self.start_btn = ctk.CTkButton(self, text="LOAD NEURAL WEIGHTS", command=self.start_process, fg_color="#1f6aa5")
        self.start_btn.pack(pady=40) # Create and pack action button

        # --- PROCESS SECTION (Progress Bar) ---
        self.prog_bar = ctk.CTkProgressBar(self, width=600, height=20, progress_color="magenta")
        self.prog_bar.set(0) # Initialize progress at 0%
        self.prog_bar.pack(pady=20) # Position progress bar

        # --- OUTPUT SECTION ---
        self.status_lbl = ctk.CTkLabel(self, text="SYSTEM IDLE", font=("Roboto", 24, "bold"))
        self.status_lbl.pack(pady=20) # Create large status display

    def start_process(self):
        self.start_btn.configure(state="disabled") # Disable button to prevent double-click
        self.update_progress(0) # Start the recursive update loop

    def update_progress(self, val):
        if val <= 1.0: # Check if process is incomplete
            self.prog_bar.set(val) # Update visual bar
            self.status_lbl.configure(text=f"ANALYZING: {int(val*100)}%", text_color="magenta") # Update text
            self.after(30, lambda: self.update_progress(val + 0.01)) # Wait 30ms then loop
        else:
            self.status_lbl.configure(text="AI READY", text_color="#2eb82e") # Final success state
            self.start_btn.configure(state="normal") # Re-enable button

if __name__ == "__main__":
    app = Lab1() # Create instance
    app.mainloop() # Run the application