import pandas as pd 
from sklearn.model_selection import train_test_split 
from sklearn. svm import SVC 
url_1 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv" 
url_2 = "https://gist.githubusercontent.com/netj/8836201/raw/iris.csv" 
try:
    df = pd.read_csv(url_1) 
except Exception as e:
    df = pd.read_csv(url_2) 
X_train, X_test, y_train, y_test = train_test_split(df.iloc[ :, :- 1], df.iloc[:, -1], test_size=0.2, random_state=0) 	
svm_clf = SVC(kernel='linear') 
svm_clf.fit(X_train, y_train) 
print("SVM Accuracy:", svm_clf.score(X_test, y_test))