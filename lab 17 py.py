import pandas as pd 
from sklearn.model_selection import train_test_split 
from sklearn.neighbors import KNeighborsClassifier 
url_1 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv" 
url_2 = "https://gist.githubusercontent.com/netj/8836201/raw/iris.csv" 
try:
    df = pd.read_csv(url_1) 
except Exception as e:
    df = pd.read_csv(url_2) 
X_train, X_test, y_train, y_test = train_test_split(df.drop('species', axis=1), df['species'], test_size=0.2, random_state=42) 
knn = KNeighborsClassifier(n_neighbors=5) 
knn.fit(X_train, y_train)
accuracy = knn. score(X_test, y_test)
print("KNN Model Accuracy:", accuracy)