import numpy as np
import matplotlib.pyplot as plt

# aleatorio
x = np.random.rand(3)
print(x)


# distribución gaussiana
a = np.random.normal(0, 0.2)
print(a)


# sigmoid
def sigmoid(f):
    return 1 / (1 + np.exp(-f))

z = np.array([-10, 0, 10])
sigmoid(z)

# softmax
def softmax(z):
    return np.exp(z) / sum(np.exp(z))

v = np.array([1, 3, 2])
plt.bar(list(range(1,4)), v)
plt.show()

sum(z), sum(v)
print(z, v)