import pandas as pd
from sklearn.model_selection import train_test_split 
from sklearn. ensemble import RandomForestClassifier 
url_1 = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv" 
url_2 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/titanic.csv" 
try:
    df = pd.read_csv(url_1) 
except Exception as e: 
    df = pd.read_csv(url_2)
df = df[['Survived', 'Pclass', 'Age', 'SibSp', 'Parch']].dropna() 
X = df.drop('Survived', axis=1) 
y = df['Survived' ] 
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) 
rf_clf = RandomForestClassifier(n_estimators=100, random_state=42) 
rf_clf.fit(X_train, y_train) 
print("Random Forest Accuracy:", rf_clf. score(X_test, y_test))