import numpy as np
from subfunctions_Phase4 import *
from define_experiment import *

edl_system = define_edl_system()
motor_sys = define_motor(edl_system, 'speed')
battery_sys = define_batt_pack(edl_system, 'NiMH', 1)
rover = motor_sys['rover']
planet = define_planet()
experiment, end_event = experiment1()

simulate_rover(rover,planet,experiment, end_event)
