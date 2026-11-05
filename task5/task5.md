# FMDV GTP'27

## Task 5- Sensor Report

### Tasks

#### Part 1: Maths and Python

This task is about using languages to solve real problems. You will work through two ideas that sit at the core of autonomous driving: frame transformations and the maths of optimisation. Use your existing knowledge of physics, maths, and Python, and any library you like (NumPy, SciPy, CasADi, etc.).

##### Q1) Frame Transformation

The Formula Manipal DV vehicle is at (x, y, θ) = (10, 5, 30°) in the global frame.

Two pairs of cones are positioned around the car, with global coordinates:

* Blue cones: B1(12,7), B2(8,6)
* Yellow cones: Y1(13,4), Y2(9,3)

The car moves for 0.2 s with initial velocity v = 5 m/s, constant acceleration a = 1 m/s², and constant yaw rate ω = 10°/s.

1. Compute the new pose (x, y, θ) of the car after 0.2 s.
2. Convert the cone positions from the global frame to the car frame, at both the initial and the new pose.

(Hint: translate each cone relative to the car, then rotate by the car’s orientation using a rotation matrix.)

##### Q2) Cost Function and Optimisation

A cost function takes in error terms, meaning quantities that measure deviation from ideal behaviour. A controller tries to minimise it, so the errors tend to 0 and the system behaves ideally.
The car is running autonomously at the instant shown in the picture (Task5.png).

Formulate a cost function using these error terms:

* Heading error: the difference between the angle the car is heading in and the angle it should be heading in (the direction of the ideal path).
* Cross-track error: the perpendicular distance of the car from the line joining the previous and next waypoints of the ideal path.
* Velocity error: the difference between the car’s current velocity and the desired velocity.

The cost must be evaluated over the next 3 timesteps, with Δt = 0.02 s between each, and not just the current one.

Current state and targets:

* Current velocity: 5.5 m/s
* Desired velocity: 10 m/s

Control variables (to be optimised):

* Acceleration a, with initial guess 1.3 m/s²
* Yaw rate ω, with initial guess 0.23 rad/s

1. Use Python to minimise J and report the optimal a\* and ω\*. Report J before and after optimisation.
2. Choose and justify sensible bounds for a and ω (for example, actuator limits). Explain what happens without them and learn how the weights change the result.

(Note: the waypoints and the car’s pose and heading come from the figure. Use the coordinates given in the figure.)

#### Part 2: State estimation and Optimisation Filters

##### Q3) Bayes Filter and Kalman Filter

A car never knows its true state. Its sensors are noisy, and its motion model is imperfect. Filters let it combine the two and get the best possible estimate. This question takes you from the general idea (the Bayes filter) to its most famous special case (the Kalman filter).

Write a report (2-4 pages) covering the following:

1. The Bayes filter. Explain the steps and what every term means: the prior belief, the motion model, the measurement likelihood, the normaliser, etc.
2. State the assumptions under which the Bayes filter reduces to the Kalman filter (linear models, Gaussian noise, Gaussian initial belief). Explain why these assumptions make the maths tractable, and what goes wrong when they don’t hold.
3. Explore the Kalman Filter, its equations, and explain each step in detail. Explain what each equation does, and what the Kalman gain does when the sensor is very noisy versus very accurate.
4. Relevance to our car. Explain where a Kalman filter would fit in the DV pipeline.

### References

* [SciPy documentation](https://docs.scipy.org/doc/scipy/)
* [CasADi documentation](https://web.casadi.org/docs/)
* [The Bayes Filter and Intro to State Estimation](https://johnwlambert.github.io/bayes-filter/)
* [Kalman Filter](https://kalmanfilter.net/)
