import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# Parameter
rho = 1000.0
A = 1.0
c = 50.0
h0 = 0.0

# Fungsi bukaan kran inlet dan outlet
def ui(t):
    return 50.0 if 2.0 <= t <= 7.0 else 0.0

def uo(t):
    return 100.0 if 3.0 <= t <= 6.0 else 0.0

# Model ODE
def dhdt(h, t):
    return (c * (ui(t) - uo(t))) / (rho * A)

# Waktu simulasi
t = np.linspace(0, 10, 1001)

# Penyelesaian ODE
h = odeint(dhdt, h0, t).flatten()

# Buat sinyal input
u_in = [ui(time) for time in t]
u_out = [uo(time) for time in t]

# Plot hasil simulasi
plt.figure(figsize=(8,7))

plt.subplot(3,1,1)
plt.plot(t, h, 'b')
plt.title('Simulasi Tangki Bahan Bakar Generator - Inlet & Outlet Aktif')
plt.ylabel('Tinggi Bahan Bakar h(t) [m]')
plt.grid(True)

plt.subplot(3,1,2)
plt.plot(t, u_in, 'r')
plt.ylabel('Bukaan Inlet (%)')
plt.grid(True)

plt.subplot(3,1,3)
plt.plot(t, u_out, 'g')
plt.xlabel('Waktu [s]')
plt.ylabel('Bukaan Outlet (%)')
plt.grid(True)

plt.tight_layout()
plt.show()
