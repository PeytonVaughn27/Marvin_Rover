
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Nov 15 22:58:03 2021

@author: Marvin Engineering Design Team
"""

import numpy as np
from subfunctions_Phase4 import *
from define_experiment import *
from scipy.optimize import minimize, differential_evolution
from scipy.optimize import Bounds
from scipy.optimize import NonlinearConstraint
import pickle
import sys
import random
import matplotlib.pyplot as plt


def gen_terrain():
    terr = False
    while terr == False:
        experiment = {'time_range' : np.array([0,20000]),
                    'initial_conditions' : np.array([0.3125,0]),
                    'alpha_dist' : np.array([0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000]),
                    'alpha_deg' : np.array([random.randint(-72,72), random.randint(-72,72), random.randint(-72,72), random.randint(-72,72), random.randint(-72,72), random.randint(-72,72), random.randint(-72,72), random.randint(-72,72), random.randint(-72,72), random.randint(-72,72), random.randint(-72,72)]),
                    'Crr' : 0.1}

        alpha_fun = interp1d(experiment['alpha_dist'].ravel(), experiment['alpha_deg'].ravel(), kind = 'cubic', fill_value="extrapolate")
        
        x = np.linspace(start=0, stop = 1000, num= 100)
        terrain_angle = alpha_fun(x)

        if np.max(np.abs(terrain_angle)) > 75:    
            print('Terr Gen Failed - must be between -75 degrees')
        else:
            print("Terrain generated")
            terr = True

    plt.plot(x, alpha_fun(x), marker="*",linestyle="-")
    plt.title("Angle of Inclination vs Distance")
    plt.xlabel("Distance(m)")
    plt.ylabel("Angle(Deg)")
    plt.show()
    # Below are default values for example only:
    end_event = {'max_distance' : 1000,
                 'max_time' : 5000,
                 'min_velocity' : 0.01}
    
    return experiment, end_event   



experiment, end_event = gen_terrain()
   
# the following calls instantiate the needed structs and also make some of
# our design selections (battery type, etc.)
planet = define_planet()
edl_system = define_edl_system()
mission_events = define_mission_events()
tmax = 5000

with open('FA26_Sec501_Team13.pickle', 'rb') as handle:
   edl_system = pickle.load(handle)

time_edl_run,_,edl_system = simulate_edl(edl_system,planet,mission_events,tmax,True)
time_edl = time_edl_run[-1]

edl_system['rover'] = simulate_rover(edl_system['rover'],planet,experiment,end_event)
time_rover = edl_system['rover']['telemetry']['completion_time']

total_time = time_edl + time_rover
 
edl_system_total_cost=get_cost_edl(edl_system)

print('----------------------------------------')
print('----------------------------------------')
print('Time to complete EDL mission   = {:.6f} [s]'.format(time_edl))
print('Time to complete rover mission = {:.6f} [s]'.format(time_rover))
print('Time to complete mission       = {:.6f} [s]'.format(total_time))
print('Average velocity               = {:.6f} [m/s]'.format(edl_system['rover']['telemetry']['average_velocity']))
print('Distance traveled              = {:.6f} [m]'.format(edl_system['rover']['telemetry']['distance_traveled']))
print('----------------------------------------')
print('----------------------------------------')

