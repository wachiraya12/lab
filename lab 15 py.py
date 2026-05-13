import pandas as pd 
from sklearn.model_selection import train_test_split 
from sklearn. linear_model import LinearRegression 
from sklearn.metrics import mean_absolute_error, r2_score 
url_1 = "https://raw.githubusercontent.com/justmarkham/scikit-learn-videos/master/data/Advertising.csv" 
url_2 = "https://raw.githubusercontent.com/bforoura/AML/master/Advertising.csv" 
try:
    df = pd.read_csv(url_1) 
except Exception as e: 
    df = pd.read_csv(url_2) 
X_train, X_test, y_train, y_test = train_test_split(df[['TV']], df[ 'Sales'], test_size=0.2, random_state=42) 
model = LinearRegression() 
model.fit(X_train, y_train) 
y_pred = model.predict(X_test) 
print("Mean Absolute Error:", mean_absolute_error(y_test, y_pred)) 
print("R-Squared Score:", r2_score(y_test, y_pred))