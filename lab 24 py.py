import pandas as pd 
from sklearn. tree import DecisionTreeClassifier 
from sklearn.model_selection import cross_val_score 
url_1 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv" 
url_2 = "https://gist.githubusercontent.com/netj/8836201/raw/iris.csv" 
try:
    df = pd.read_csv(url_1) 
except Exception as e:
    df = pd.read_csv(url_2)
X = df.drop('species', axis=1) 
y = df['species'] 
dt_clf = DecisionTreeClassifier(random_state=42) 
scores = cross_val_score(dt_clf, X, y, cv=5) 
print("Accuracy for each fold:", scores) 
print("Mean CV Accuracy:", scores.mean())