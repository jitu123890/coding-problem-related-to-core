import numpy as np
import matplotlib.pyplot as plt

# Define x range
x = np.linspace(-np.pi, np.pi, 2000)

# Square wave function (true function)
f = np.sign(x)

# Fourier series approximation
def fourier_square_wave(x, N):
    s = np.zeros_like(x)
    for n in range(1, N + 1):
        k = 2 * n - 1
        s += (4 / np.pi) * np.sin(k * x) / k
    return s

# Number of Fourier terms
N_values = [1, 5, 10, 50]

plt.figure()
plt.plot(x, f, label="Square Wave", linewidth=2)

for N in N_values:
    plt.plot(x, fourier_square_wave(x, N), label=f"N = {N}")

plt.title("Gibbs Phenomenon")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.legend()
plt.grid(True)
plt.show()
