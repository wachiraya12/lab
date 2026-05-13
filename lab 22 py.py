import pandas as pd
from sklearn. cluster import KMeans 
url_1 = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv" 
url_2 = "https://gist.githubusercontent.com/netj/8836201/raw/iris.csv"
try:
    df = pd.read_csv(url_1) 
except Exception as e:
    df = pd.read_csv(url_2)
X = df.drop('species', axis=1)
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10) 
kmeans. fit(X) 
print("Cluster Centers: \n", kmeans. cluster_centers_)