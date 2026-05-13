import pandas as pd 
from sklearn. decomposition import PCA 
url_1 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv" 
url_2 = "https://gist.githubusercontent.com/netj/8836201/raw/iris.csv"
try:
    df = pd.read_csv(url_1) 
except Exception as e:
    df = pd.read_csv(url_2) 
X = df.drop('species', axis=1) 
pca = PCA(n_components=2) 
X_reduced = pca. fit_transform(X) 
print("Original dimensions:", X. shape) 
print("Reduced dimensions:", X_reduced. shape)