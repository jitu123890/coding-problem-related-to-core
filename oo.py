import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# -------------------------------
# 1. Distance
# -------------------------------
x = np.linspace(0, 6000, 500)

# -------------------------------
# 2. Gravity anomaly (two bodies)
# -------------------------------
def anomaly(x, x0, depth, amp):
    return amp * np.exp(-((x - x0)**2) / (2 * depth**2))

g1 = anomaly(x, 2000, 400, 3.1)
g2 = anomaly(x, 4200, 600, 2.7)
g_total = g1 + g2

# -------------------------------
# 3. Add 10% noise
# -------------------------------
noise = 0.10 * np.max(g_total) * np.random.randn(len(x))
g_noisy = g_total + noise

# -------------------------------
# 4. Fourier filtering
# -------------------------------
fft_vals = np.fft.fft(g_noisy)
freqs = np.fft.fftfreq(len(x), d=(x[1]-x[0]))

cutoff = 0.001
fft_vals[np.abs(freqs) > cutoff] = 0
g_filtered = np.fft.ifft(fft_vals).real

# -------------------------------
# 5. Plot like classroom diagram
# -------------------------------
fig, ax = plt.subplots(figsize=(10, 6))

# Gravity curves
ax.plot(x, g_total, label="Original")
ax.plot(x, g_noisy, linestyle="--", label="Noisy (10%)")
ax.plot(x, g_filtered, linestyle=":", label="Filtered")

# -------------------------------
# 6. Draw subsurface blocks
# -------------------------------
# Block 1
rect1 = Rectangle((1800, -1.5), 600, 1, fill=False)
ax.add_patch(rect1)
ax.text(1900, -1.3, "ρ = 3.1")

# Block 2
rect2 = Rectangle((3900, -1.8), 800, 1.2, fill=False)
ax.add_patch(rect2)
ax.text(4000, -1.6, "ρ = 2.7")

# -------------------------------
# 7. Labels like board
# -------------------------------
ax.set_title("Gravity Anomaly due to Two Subsurface Bodies")
ax.set_xlabel("Distance (m)")
ax.set_ylabel("Gravity")

# Distance ticks like 0, 1k, 2k...
ax.set_xticks([0,1000,2000,3000,4000,5000,6000])
ax.set_xticklabels(['0','1k','2k','3k','4k','5k','6k'])

# Draw ground line
ax.axhline(0)

# Legend
ax.legend()

plt.tight_layout()
plt.show()