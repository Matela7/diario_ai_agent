import numpy as np
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

# Generujemy dane po skosie
np.random.seed(0)
X = np.random.multivariate_normal([0, 0], [[3, 2.5], [2.5, 3]], size=200)

# PCA z sklearn
pca = PCA()
pca.fit(X)

# Wektory i wariancje
print("Komponenty PCA (kierunki):\n", pca.components_)
print("Wariancje (wartości własne):\n", pca.explained_variance_)

# Wizualizacja
plt.scatter(X[:,0], X[:,1], alpha=0.3)
for i, (vec, val) in enumerate(zip(pca.components_, pca.explained_variance_)):
    plt.arrow(0, 0, vec[0]*val, vec[1]*val, color='red', width=0.05)
    plt.text(vec[0]*val*1.2, vec[1]*val*1.2, f"PC{i+1}", color='red')
plt.axis('equal')
plt.title("PCA – główne kierunki danych")
plt.show()
