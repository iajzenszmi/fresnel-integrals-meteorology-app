import numpy as np
import matplotlib.pyplot as plt
from scipy.special import fresnel

# Physical constants
wavelength = 0.03  # 3 cm radar (X-band)
distance_tx_rx = 10000  # 10 km between transmitter and receiver
obstacle_height = 100   # 100 m obstacle at mid-point
frequency = 10e9  # 10 GHz

# Fresnel parameter v as a function of obstacle height
def fresnel_v(h, d1, d2, wavelength):
    return h * np.sqrt(2 * (d1 + d2) / (wavelength * d1 * d2))

# Compute diffraction loss using Fresnel integrals
def diffraction_loss(v):
    S, C = fresnel(v / np.sqrt(2))
    return 6.9 + 20 * np.log10(np.sqrt((C - 0.5)**2 + (S - 0.5)**2) + 1)

# Setup distances from transmitter to obstacle and from obstacle to receiver
d1 = np.linspace(100, 9900, 200)
d2 = distance_tx_rx - d1

# Calculate v parameter and diffraction loss
v_vals = fresnel_v(obstacle_height, d1, d2, wavelength)
loss_vals = diffraction_loss(v_vals)

# Plot results
plt.figure(figsize=(10, 6))
plt.plot(d1 / 1000, loss_vals, label='Diffraction Loss (dB)', color='blue')
plt.axvline(x=5, color='gray', linestyle='--', label='Obstacle at Midpoint')
plt.title('Fresnel Diffraction Loss Over Obstacle (Radar Path)')
plt.xlabel('Distance from Transmitter to Obstacle (km)')
plt.ylabel('Diffraction Loss (dB)')
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
