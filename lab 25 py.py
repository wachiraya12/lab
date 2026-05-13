import pandas as pd
from sklearn. neighbors import KNeighborsClassifier 
from sklearn.model_selection import GridSearchCV 
url_1 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
url_2 = "https://gist.githubusercontent.com/netj/8836201/raw/iris.csv"  
try:
    df = pd.read_csv(url_1) 
except Exception as e:
    df = pd.read_csv(url_2) 
X = df.drop('species', axis=1) 
y = df['species' ] 
param_grid = {'n_neighbors': [3, 5, 7, 9], 'weights': ['uniform', 'distance']} 
grid_search = GridSearchCV(KNeighborsClassifier(), param_grid, cv=5) 
grid_search.fit(X, y) 
print("Optimal Parameters:", grid_search.best_params_) 
print("Best Grid Score:", grid_search.best_score_)