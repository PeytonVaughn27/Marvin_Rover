from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import math
import matplotlib.pyplot as plt
import subfunctions_Phase4 as sf4

LiFePO4 = (0.9072e5/3.4860, 2.25e5/0.9072e5)
NiMH = (0.6480e5/2.163, 125000/0.6480e5)
NiCD = (0.0906e5/0.669, 25000/0.0906e5)
PbAcid_1 = (4.38e5/30, 150000/4.38e5)
PbAcid_2 = (8.76e5/60, 21000/8.76e5)
PbAcid_3 = (6.57e5/45, 170000/6.57e5)

fig = plt.figure()
ax = fig.add_subplot()

ax.scatter(LiFePO4[0], LiFePO4[1], c='r', marker='o')
ax.scatter(NiMH[0], NiMH[1], c='g', marker='s')
ax.scatter(NiCD[0], NiCD[1], c='b', marker='^')
ax.scatter(PbAcid_1[0], PbAcid_1[1], c='c', marker='d')
ax.scatter(PbAcid_2[0], PbAcid_2[1], c='m', marker='o')
ax.scatter(PbAcid_3[0], PbAcid_3[1], c='y', marker='v')

ax.set_xlabel('Joules per Kilogram (J/kg)')
ax.set_ylabel('Cost per Joule ($/J)')
ax.legend(['LiFePO4', 'NiMH', 'NiCD', 'PbAcid_1', 'PbAcid_2', 'PbAcid_3'])
ax.autoscale(enable=True, axis='both', tight=True)
plt.show()