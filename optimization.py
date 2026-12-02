from mpl_toolkits.mplot3d import Axes3D
import numpy as np
import matplotlib.pyplot as plt
import subfunctions_Phase4 as sf4

# #create dict/ variables to test values with
# rover = {
#     "wheel_assembly": {
#          "wheel": { "radius": 0.3 , "mass": 1 },
#          "speed_reducer": { "type": "reverted", "mass": 1.5, "diam_pinion": 0.04, "diam_gear": 0.07},
#          "motor": { "torque_stall": 170, "torque_noload":0, "speed_noload": 3.8, "mass": 5 }},
#     "chassis": { "mass": 659 },
#     "science_payload": { "mass": 75 },
#     "power_subsys": { "mass": 90 },}

# planet = {"g": 3.72}

# crr = 0.15


# #make meshgrid of Crr and slope values to test
# Crr_array = np.linspace(0.01,0.5,25)

# slope_array_deg = np.linspace(-15,35,25)

# CRR, SLOPE = np.meshgrid(Crr_array, slope_array_deg)

# VMAX = np.zeros(np.shape(CRR), dtype = float)

# N = np.shape(CRR)[0]

# for i in range(N):
#     for j in range(N):

#         Crr_sample = float(CRR[i,j])
#         slope_sample = float(SLOPE[i,j])

# #code to find the max speed at Crr_sample and slope_sample

#         def net_force(omega):
#             return sf.F_net(omega, slope_sample, rover, planet, Crr_sample)

#         f_LOW= net_force(0)
#         f_HIGH= net_force(3.8)
        
#         # if the sign changes betweeen the two bounds then execute the following code
#         if f_LOW * f_HIGH <= 0:
            
#             result = root_scalar(net_force, bracket=[0, 3.8])

#             if result.converged:
#                 omega_max = result.root

#             #change the angular velocity to tangential V m/s
#                 gear_ratio = sf.get_gear_ratio(
#                     rover["wheel_assembly"]["speed_reducer"]
#                 )
#                 wheel_radius = rover["wheel_assembly"]["wheel"]["radius"]

#                 VMAX[i,j] = (omega_max / gear_ratio) * wheel_radius
#             else:
#                 VMAX[i,j] = np.nan    
#         else:
#             VMAX[i,j] = np.nan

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


ax.plot_surface(mass_per_module, Joules_per_module, cost_per_module)
ax.set_xlabel('Mass per Module (kg)')
ax.set_ylabel('Joules per Module (J)')
ax.set_zlabel('Cost per Module ($)')
ax.legend(['Mass per Module', 'Joules per Module', 'Cost per Module'])
ax.view_init(elev = 15, azim = 45)
plt.show()