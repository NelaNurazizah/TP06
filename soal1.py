import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint

# Parameter
rho = 1000.0   # kg/m3
A = 1.0        # m2
c = 50.0       # kg/s per %
h0 = 0.0       # tinggi awal (m)

# Fungsi bukaan kran
def ui(t):
    return 100.0 if 2.0 <= t <= 7.0 else 0.0

def uo(t):
    return 0.0   # outlet tertutup

# Model diferensial
def dhdt(h, t):
    return (c * (ui(t) - uo(t))) / (rho * A)

# Waktu simulasi
t = np.linspace(0, 10, 1001)

# Penyelesaian ODE
h = odeint(dhdt, h0, t).flatten()

# Buat sinyal input inlet untuk ditampilkan
u_in = [ui(time) for time in t]

# Plot hasil simulasi
plt.figure(figsize=(8,6))

plt.subplot(2,1,1)
plt.plot(t, h, 'b')
plt.title('Simulasi Tangki Bahan Bakar Generator - Outlet Tertutup')
plt.ylabel('Tinggi Bahan Bakar h(t) [m]')
plt.grid(True)

plt.subplot(2,1,2)
plt.plot(t, u_in, 'r')
plt.xlabel('Waktu [s]')
plt.ylabel('Bukaan Inlet (%)')
plt.grid(True)

plt.tight_layout()
plt.show()
