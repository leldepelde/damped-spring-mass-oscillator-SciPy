import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt

#physical parameters
m = 1.0
k = 1.0
c = 0.2      # damping coefficient (kg/s)

omega = np.sqrt(k/m) #natural angular frequency

#
t_start=0.0
t_end=20.0
t_eval = np.linspace(t_start, t_end, 1000)
#t_eval is list of times when we need solution

#
def spring_mass_system(t, y):
    x, v = y  

    dxdt = v
    dvdt = - (c / m) * v - (k / m) * x

    return [dxdt, dvdt]

# initial conditions: x(0) = 1, v(0) = 0
y0 = [1.0, 0.0]

solution = solve_ivp(
    spring_mass_system,
    t_span=(t_start, t_end),
    y0=y0,
    t_eval=t_eval,
    method="RK45" #runge-kutta solver
)

x = solution.y[0]
v = solution.y[1]
t = solution.t

plt.figure(facecolor="pink")
plt.plot(t, x, label="position x(t)")
plt.plot(t, v, label="velocity v(t)", linestyle="--")
plt.xlabel("time, s")
plt.ylabel("value")
plt.title("Spring–mass oscillator (SciPy solve_ivp)")
plt.grid(True)
plt.legend()
plt.show()