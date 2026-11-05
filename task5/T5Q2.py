import numpy as np
from scipy.optimize import minimize

x0, y0 = 0.1, 3.1
v0 = 5.5

past_wp = np.array([0.9, 2.0])
prev_wp = np.array([0.9, 3.0])
next_wp = np.array([1.0, 4.1])

head_des = np.arctan2(next_wp[1] - prev_wp[1],next_wp[0] - prev_wp[0])

head_0 = np.arctan2(prev_wp[1] - past_wp[1],prev_wp[0] - past_wp[0])

v_des = 10.0
dt = 0.02
N = 3

init_guess = [1.3, 0.23]  # [a, omega]

w_head = 130
w_track = 4
w_vel = 0.5

def dynamics(state, a, omega):
    x, y, head, v = state
    return np.array([
        v * np.cos(head),  # dx/dt
        v * np.sin(head),  # dy/dt
        omega,             # dheading/dt
        a                  # dv/dt
    ])


def rk4_step(state, a, omega, dt):
    k1 = dynamics(state, a, omega)
    k2 = dynamics(state + (dt / 2) * k1,a, omega)
    k3 = dynamics(state + (dt / 2) * k2,a, omega)
    k4 = dynamics(state + dt * k3,a, omega)
    next_state = state + (dt / 6) * (k1 + 2*k2 + 2*k3 + k4)
    return next_state

def wrap_angle(angle):
    return (angle + np.pi) % (2 * np.pi) - np.pi

def calculate_cost(controls):
    a, omega = controls

    state = np.array([
        x0, y0, head_0, v0
    ], dtype=float)

    J = 0.0

    line = next_wp - prev_wp
    line_len = np.linalg.norm(line)

    for _ in range(N):
        state = rk4_step(state, a, omega, dt)
        x, y, head, v = state
        head_err = wrap_angle(head - head_des)

        position = np.array([x, y])
        relative = position - prev_wp

        track_err = (line[0] * relative[1]- line[1] * relative[0]) / line_len

        vel_err = v - v_des

        J += (
            w_head * head_err**2
            + w_track * track_err**2
            + w_vel * vel_err**2
        )
    return J

J_before = calculate_cost(init_guess)

bounds = [
    (0.0, 13.0),          # acceleration (m/s^2)
    (-np.pi/2, np.pi/2)  # yaw rate (rad/s)
]

result = minimize(calculate_cost,init_guess,method="L-BFGS-B",bounds=bounds)

if result.success:
    a_opt, omega_opt = result.x

    print(f"Reference heading: {np.degrees(head_des):.3f} deg")
    print(f"Initial heading: {np.degrees(head_0):.3f} deg")
    print(f"Initial cost: {J_before:.6f}")
    print(f"Optimal acceleration: {a_opt:.6f} m/s^2")
    print(f"Optimal yaw rate: {omega_opt:.6f} rad/s")
    print(f"Final cost: {result.fun:.6f}")
    print(f"Cost reduction: {J_before - result.fun:.6f}")
else:
    print("Optimization failed:", result.message)