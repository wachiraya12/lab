import numpy as np 
import time, sys 
from sklearn. linear_model import LinearRegression
CYAN, GREEN, GOLD, RESET = "\033[96m", "\033[92m", "\033[93m", "\033[0m"
def ai_console(text, speed=0.02):
    for char in text:
        sys. stdout.write(char); sys.stdout. flush(); time.sleep(speed)
        print()
print(f"{GOLD} --- THEORY: LINEAR REGRESSION --- {RESET}")
ai_console("Concept: Finds the 'Linear Relationship' (y = mx + b).")
ai_console("Used for: Predicting continuous numbers like prices, weather, or revenue.")
print("-" * 35)
print(f"\n{CYAN}[SELECT DATASET (Simulated Combo Box) ]{RESET}")
print("1. Tech Reviewer Data (High Pay/Low Follower)")
print("2. Lifestyle Vlogger Data (Massive Reach/Varying Pay)")
choice = input(f"{GOLD}Choose (1 or 2): {RESET}")
if choice == "1":
    X = np.array([[0.1], [0.5], [1.2], [2.0], [5.0]])
    y = np.array([5, 25, 70, 110, 300])
else:
    X = np.arrav([[1], [5], [10], [20], [50]])
    y = np.array([10, 40, 90, 180, 500])
print(f"\n{GREEN}>>> TRAINING AI MODEL ... {RESET}")
for i in range(21):
    sys.stdout.write(f"\rLearning Correlation: [{'' * i}{'.' * (20-i)}] {i*5}%")
    sys. stdout. flush(); time.sleep(0.05)
model = LinearRegression()
model.fit(X, y)
print(f"\n{GREEN}Model Optimized!{RESET}")
custom_val = float(input(f"\n{GOLD}Enter New Follower Count (Millions): {RESET}")) 
prediction = model.predict([ [custom_val]]) 
print(f"\n{CYAN} --- PREDICTION RESULT --- {RESET}")
print(f"Projected Monthly Earnings: {GREEN}${prediction[0]:,.2f} USD{RESET}")
                                   