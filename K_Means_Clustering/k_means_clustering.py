import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.metrics import confusion_matrix, classification_report

df = pd.read_csv('College_Data', index_col=0)

df.info()

df.describe()


sns.set_style('whitegrid')

sns.lmplot(
    data=df,
    x='Room.Board',
    y='Grad.Rate',
    hue='Private',
    palette='coolwarm',
    aspect=1,
    fit_reg=False
)
plt.show()


sns.set_style('whitegrid')

sns.lmplot(
    x='Outstate',
    y='F.Undergrad',
    data=df,
    hue='Private',
    palette='coolwarm',
    aspect=1,
    fit_reg=False
)
plt.show()


sns.set_style('darkgrid')

g = sns.FacetGrid(
    df,
    hue="Private",
    palette='coolwarm',
    aspect=2
)

g = g.map(plt.hist, 'Outstate', bins=20, alpha=0.7)

plt.show()


sns.set_style('darkgrid')

g = sns.FacetGrid(
    df,
    hue="Private",
    palette='coolwarm',
    aspect=2
)

g = g.map(plt.hist, 'Grad.Rate', bins=20, alpha=0.7)

plt.show()

kmeans = KMeans(n_clusters=2)
kmeans.fit(df.drop('Private', axis=1))

print("Центральні вектори кластерів:")
print(kmeans.cluster_centers_)

def converter(cluster):
    if cluster == 'Yes':
        return 1
    else:
        return 0

df['Cluster'] = df['Private'].apply(converter)

print(df.head())

print(confusion_matrix(df['Cluster'], kmeans.labels_))
print(classification_report(df['Cluster'], kmeans.labels_))

predicted = np.where(kmeans.labels_ == 0, 1, 0)

print("Матриця помилок:")
print(confusion_matrix(df['Cluster'], predicted))

print("\nЗвіт класифікації:")
print(classification_report(df['Cluster'], predicted))