from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import math
import matplotlib.pyplot as plt
import subfunctions_Phase4 as sf4

LiFePO4 = (3.4860, 0.9072e5, 2.25e5)
NiMH = (2.163,0.6480e5, 125000)
NiCD = ( 0.669,  0.0906e5, 25000)
PbAcid_1 = (30, 4.38e5, 150000)
PbAcid_2 = (60, 8.76e5, 21000)
PbAcid_3 = (45, 6.57e5, 170000)

figure = plt.figure()
ax = figure.add_subplot(projection='3d')

ax.scatter(LiFePO4[0], LiFePO4[1], LiFePO4[2], c='r', marker='o')
ax.scatter(NiMH[0], NiMH[1], NiMH[2], c='g', marker='s')
ax.scatter(NiCD[0], NiCD[1], NiCD[2], c='b', marker='^')
ax.scatter(PbAcid_1[0], PbAcid_1[1], PbAcid_1[2], c='c', marker='d')
ax.scatter(PbAcid_2[0], PbAcid_2[1], PbAcid_2[2], c='m', marker='o')
ax.scatter(PbAcid_3[0], PbAcid_3[1], PbAcid_3[2], c='y', marker='v')

ax.set_xlabel('Mass per module (kg)')
ax.set_ylabel('Joules per module (J)')
ax.set_zlabel('Cost per module ($)')
ax.legend(['LiFePO4', 'NiMH', 'NiCD', 'PbAcid_1', 'PbAcid_2', 'PbAcid_3'])
ax.autoscale(enable=True, axis='both', tight=True)
plt.show()