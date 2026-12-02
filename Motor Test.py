import numpy as np
from subfunctions_Phase4 import *
from define_experiment import *

edl_system = define_edl_system()
motor_sys = define_motor(edl_system, 'speed_he')
battery_sys = define_batt_pack(motor_sys, 'NiMH', 9)
rover = battery_sys['rover']
planet = define_planet()
experiment, end_event = experiment1()
mission_events = define_mission_events()
tmax = 5000

simulate_rover(rover,planet,experiment, end_event)
# [time_edl_run,_,edl_system] = simulate_edl(edl_system, planet, mission_events, tmax, True)
# print([time_edl_run,_,edl_system])