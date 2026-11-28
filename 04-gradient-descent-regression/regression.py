import pandas as pd
import matplotlib.pyplot as plt

#1. Load data
data = pd.read_csv("data.csv")

#2. Define calculus (Gradient Descent)
def gradient_desent(m_now, b_now, points, L):
    m_gradient = 0
    b_gradient = 0
    n = len(points)

    for i in range(n):
        x = points.iloc[i].Hours
        y = points.iloc[i].Score

        #calculus derivation of MSE
        m_gradient += -(2/n) * x * (y - (m_now * x + b_now))
        b_gradient += -(2/n) * (y - (m_now * x + b_now))

    #Taking a tiny step
    m = m_now - (m_gradient * L)
    b = b_now - (b_gradient * L)
    return m, b

m = 0
b = 0
L = 0.0005
epochs = 10000

print("--- TRAINING PROCESS STARTED ---")


for i in range(epochs):
    m, b = gradient_desent(m, b, data, L)
    
    if i % 500 == 0:
        print(f"Epoch {i:03d}: Current Line is y = {round(m, 4)}x + {round(b, 4)}")

print("--- TRAINING COMPLETE ---")
print(f"Final Optimized Line: y = {round(m, 2)}x + {round(b, 2)}")

#Final graph
plt.scatter(data.Hours, data.Score, color="black")
plt.plot(list(range(20)), [m*x + b for x in range(20)], color="red")
plt.title("Study Hours vs. Exam Score Model")
plt.xlabel("Hours Studied")
plt.ylabel("Score")
plt.grid(True, linestyle=":", alpha=0.6)
plt.show()
