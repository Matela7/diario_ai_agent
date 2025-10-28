import numpy as np
import matplotlib.pyplot as plt

# --- 1️⃣ Matrix definition ---
A = np.array([[2, 1],
              [1, 3]])

# --- 2️⃣ Calculate eigenvalues and eigenvectors ---
values, vectors = np.linalg.eig(A)

print("Eigenvalues:", values)
print("Eigenvectors:\n", vectors)

# --- 3️⃣ Create a grid of points ---
x = np.linspace(-2, 2, 15)
y = np.linspace(-2, 2, 15)
X, Y = np.meshgrid(x, y)
points = np.vstack([X.ravel(), Y.ravel()])

# --- 4️⃣ Apply matrix to points (transformation) ---
transformed = A @ points

# --- 5️⃣ Plotting ---
fig, ax = plt.subplots(1, 2, figsize=(10, 5))

# Original grid
ax[0].scatter(points[0], points[1], color="gray", alpha=0.5)
ax[0].set_title("Original Grid")
ax[0].set_xlim(-6, 6)
ax[0].set_ylim(-6, 6)
ax[0].grid(True)

# After transformation
ax[1].scatter(transformed[0], transformed[1], color="skyblue", alpha=0.5)
ax[1].set_title("After Applying Matrix A")
ax[1].set_xlim(-6, 6)
ax[1].set_ylim(-6, 6)
ax[1].grid(True)

# --- 6️⃣ Draw eigenvectors ---
for i in range(len(values)):
    vec = vectors[:, i]
    val = values[i]
    ax[1].arrow(0, 0, vec[0]*val, vec[1]*val, color='red', width=0.05, head_width=0.3)
    ax[1].text(vec[0]*val*1.1, vec[1]*val*1.1, f"λ={val:.2f}", color='red')

plt.tight_layout()
plt.show()
