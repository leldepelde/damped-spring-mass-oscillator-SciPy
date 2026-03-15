Damped Spring–Mass Oscillator (SciPy)

This project simulates a damped spring–mass oscillator using Python, SciPy, and Matplotlib. 
The system is modeled as a second‑order differential equation and solved numerically.

The simulation visualizes how damping affects the motion over time.

The equation of motion is:

    m d²x/dt² + c dx/dt + kx = 0

where:
- m is the mass
- c is the damping coefficient
- k is the spring constant

![Damped Oscillator](oscillation_sim.png)


What I learned
- How to solve ODEs numerically using SciPy's `solve_ivp`
- How to convert a second‑order ODE into a system of first‑order equations
- How damping affects harmonic motion
- How to visualize physical systems with Matplotlib
