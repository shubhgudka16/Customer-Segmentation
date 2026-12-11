# Importing Dependencies
import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 
from sklearn.cluster import KMeans 

# Data Collection & Analysis
customer_data = pd.read_csv("Mall_Customers.csv")

# First 5 rows 
print(customer_data.head())

# Finding number of rows and columns
print(customer_data.shape)

# Getiing Information about the dataset
print(customer_data.info())

# Checking for missing values
print(customer_data.isnull().sum())

# Choosing annual income column and Sending score columns
X = customer_data.iloc[:,[3,4]].values
print(X)

# Choosing the number of clusters

wcss = []
for i in range(1,11):
    kmeans = KMeans(n_clusters=i, init='k-means++',random_state=42)
    kmeans.fit(X)

    wcss.append(kmeans.inertia_)

# plot an elbow graph
sns.set()
plt.plot(range(1,11),wcss)
plt.title('The Elbow Point Graph')
plt.xlabel('Number Of Clusters')
plt.ylabel('WCSS')
plt.show()

# Training the model
kmeans = KMeans(n_clusters=5,init='k-means++',random_state=42)

Y = kmeans.fit_predict(X)
print(Y)

#visualising all the clusters
plt.figure(figsize=(8,8))
plt.scatter(X[Y==0,0],X[Y==0,1], s=50, c='green', label='Cluster1')
plt.scatter(X[Y==1,0],X[Y==1,1], s=50, c='red', label='Cluster2')
plt.scatter(X[Y==2,0],X[Y==2,1], s=50, c='yellow', label='Cluster3')
plt.scatter(X[Y==3,0],X[Y==3,1], s=50, c='violet', label='Cluster4')
plt.scatter(X[Y==4,0],X[Y==4,1], s=50, c='blue', label='Cluster5')

plt.scatter(kmeans.cluster_centers_[:,0], kmeans.cluster_centers_[:,1], s=100, c='cyan', label='Cenroids')
plt.title('Customer Groups')
plt.xlabel('Annual Income')
plt.ylabel('Spending Score')
plt.show()



    



