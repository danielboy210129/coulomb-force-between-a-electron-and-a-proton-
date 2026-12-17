from ursina import *
import numpy as np
import math

app = Ursina()


e_charge = -1.602e-19
p_charge = 1.602e-19
epsilon_0 = 8.854e-12
p_mass = 1.6726e-27
e_mass = 9.109e-31

electron = Entity(model="sphere", color=rgb(.1, .1, .9), position=(10, 1, 0), scale=(1, 1, 1))
proton = Entity(model="sphere", color=rgb(.9, .1, .1), position=(0, 3, 0), scale=(1, 1, 1))
p_vel = Vec3(0,0,0)
e_vel = Vec3(0,0,0)

def calculate_force(q1,q2,r):
    F_electric = (q1 * q2) / (4 * 3.14 * epsilon_0 * (r ** 2))
    return F_electric
def calculate_velocity(force, m1, m2, dt):
    a1 = abs(force) / m1
    a2 = abs(force) / m2
    return a1 * dt, a2 * dt
def update():
    global p_vel, e_vel

    delta = electron.position - proton.position
    distance = (proton.position - electron.position).length()
    
    force = calculate_force(e_charge, p_charge, distance)
    direction = delta.normalized()
    dv1, dv2 = calculate_velocity(force, p_mass, e_mass, time.dt)

    p_vel += direction * dv1
    e_vel -= direction * dv2

    proton.position += p_vel * time.dt
    electron.position += e_vel * time.dt
EditorCamera()
app.run()