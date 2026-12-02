from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import matplotlib.pyplot as plt
import subfunctions_Phase4 as sf4

mass_per_module = [3.486,2.163,0.669,30,60,45]
Joules_per_module = [0.9072e5,0.6480e5,0.0906e5,4.38e5,8.76e5,6.57e5]
cost_per_module = [2.25e5,125000,25000,150000,21000,170000]

dictionary_battery = {
    'mass_per_module': mass_per_module,
    'Joules_per_module': Joules_per_module,
    'cost_per_module': cost_per_module  
}

figure = plt.figure()
ax = figure.add_subplot(111, projection='3d')


# ax.plot_surface(mass_per_module, Joules_per_module, cost_per_module)
# ax.set_xlabel('Mass per Module (kg)')
# ax.set_ylabel('Joules per Module (J)')
# ax.set_zlabel('Cost per Module ($)')
# ax.legend(['Mass per Module', 'Joules per Module', 'Cost per Module'])
# ax.view_init(elev = 15, azim = 45)
# plt.show()

import matplotlib.pyplot as plt
import numpy as np

plt.style.use('_mpl-gallery')

# Make data
X = np.arange(-5, 5, 0.25)
Y = np.arange(-5, 5, 0.25)
X, Y = np.meshgrid(X, Y)
R = np.sqrt(X**2 + Y**2)
Z = np.sin(R)

# Plot the surface
fig, ax = plt.subplots(subplot_kw={"projection": "3d"})
ax.plot_surface(X, Y, Z, vmin=Z.min() * 2, cmap="Blues")

ax.set(xticklabels=[],
       yticklabels=[],
       zticklabels=[])

plt.show()