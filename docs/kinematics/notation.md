# Notation

This document defines the notation, coordinate frames, and symbols used
throughout the kinematic derivations for wheeled mobile robots and
differential drive robots.

---

# 1. Reference Frames

| Symbol | Description |
|---|---|
| \{W\} | World / inertial reference frame |
| \{B\} | Robot body reference frame |
|\{C_i\}| Reference frame attached to wheel $i$ |

---

# 2. Orientation Parameters 
| Symbol | Description |
|---|---|
| $\psi$| Orientation of robot body frame ${B}$ relative to world frame ${W}$ |
| $\theta_{Bi}$ | Orientation of wheel frame ${C_i}$ relative to robot body frame ${B}$ |
|$\dot{\psi}$| Angular velocity of robot orientation |
|$\omega$ | Angular velocity of robot body about the $z$-axis |

For Planar Mobile Robots, <br>
$$
\omega =\dot{\psi}
$$

---
# 3. Coordinate Axes

## World Frame

| Symbol | Description |
|---|---|
| $x$ | Global horizontal axis |
| $y$ | Global vertical axis |

## Body Frame

| Symbol | Description |
|---|---|
| $x_B$ | Forward direction of robot body |
| $y_B$ | Leftward direction of robot body |

## Wheel Frame

| Symbol | Description |
|---|---|
| $x_{Ci}$ | Forward rolling direction of wheel $i$ |
| $y_{Ci}$ | Axis perpendicular to wheel rolling direction |

---

# 4. Robot Body Variables

| Symbol | Description |
|---|---|
| $u$ | Linear velocity along $x_B$ |
| $v$ | Linear velocity along $y_B$ |
| $\omega$ | Angular velocity of robot body about $z$ axis |
| $\psi$ | Orientation of robot body in world frame |

---

# 5. Position and Velocity Variables

| Symbol | Description |
|---|---|
| $x$ | Global $x$ position of robot |
| $y$ | Global $y$ position of robot |
| $\dot{x}$ | Global velocity along $x_W$ |
| $\dot{y}$ | Global velocity along $y_W$ |
| $\dot{\psi}$ | Angular velocity in world frame |

---

# 6. Wheel Parameters

| Symbol | Description |
|---|---|
| $r_i$ | Radius of wheel $i$ |
| $\omega_i$ | Angular velocity of wheel $i$ |
| $\phi_i$ | Angle between the robot frame $\{B\}$ to the Wheel frame $\{C_i\}$  |
| $\beta_i$ | Rotational velocity of passive roller |
| $\rho_i$ | Radius of Passive Roller |

---

# 7. Wheel Position Parameters

| Symbol | Description |
|---|---|
| $d_{xi}$ | Wheel offset along $x_B$ |
| $d_{yi}$ | Wheel offset along $y_B$ |

---

# 8. Differential Drive Parameters

| Symbol | Description |
|---|---|
| $r$ | Radius of differential drive wheel |
| $2d$ | Distance between left and right wheels |
| $\omega_1$ | Angular velocity of left wheel |
| $\omega_2$ | Angular velocity of right wheel |

---

# 9. Transformation Matrices

| Symbol | Description |
|---|---|
| $J(\psi)$ | World-to-body velocity transformation matrix |
| ${}^{B}_{Ci}R$ | Rotation matrix from wheel frame to body frame |
| $W$ | Wheel velocity transformation matrix |

---

# 10. Velocity Vectors

## Global Velocity Vector

$$
\dot{\eta}=
\begin{bmatrix}
\dot{x} \\
\dot{y} \\
\dot{\psi}
\end{bmatrix}
$$

## Body Velocity Vector

$$
\zeta=
\begin{bmatrix}
u \\
v \\
\omega
\end{bmatrix}
$$

## Wheel Velocity Vector

$$
{}^{Ci}V_{Ci}=
\begin{bmatrix}
\dot{x}_{Ci} \\
\dot{y}_{Ci}
\end{bmatrix}
$$

---

# 11. Kinematic Relationships

## Forward Differential Kinematics

$$
\dot{\eta} = J(\psi)\zeta
$$

## Inverse Differential Kinematics

$$
\zeta = J^{-1}(\psi)\dot{\eta}
$$

## Wheeled Robot Forward Kinematics

$$
\zeta = W\omega
$$

## Wheeled Robot Inverse Kinematics

$$
\omega = W^{-1}\zeta
$$

---

# Discrete-Time Pose Propagation 

| Symbol         | Meaning                                               |
| -------------- | ----------------------------------------------------- |
| $t$            | Continuous time variable                              |
| $t_k$          | Current discrete timestep                             |
| $t_{k+1}$      | Next discrete timestep                                |
| $\Delta t$     | Sampling interval / timestep duration                 |
| $x_k$          | Robot position along global x-axis at timestep $k$    |
| $y_k$          | Robot position along global y-axis at timestep $k$    |
| $\psi_k$       | Robot heading/orientation at timestep $k$             |
| $x_{k+1}$      | Updated x-position after propagation                  |
| $y_{k+1}$      | Updated y-position after propagation                  |
| $\psi_{k+1}$   | Updated heading after propagation                     |
| $u_k$          | Linear velocity during timestep $k$                   |
| $\omega_{k}$          | Angular velocity during timestep $k$                  |
| $\omega_{1,k}$ | Left wheel angular velocity at timestep $k$           |
| $\omega_{2,k}$ | Right wheel angular velocity at timestep $k$          |
| $\cos\psi_k$   | Projection of robot forward motion onto global x-axis |
| $\sin\psi_k$   | Projection of robot forward motion onto global y-axis |


# 13. Assumptions Used in Derivations

## General Wheel Model

- Wheels satisfy pure rolling constraints.
- Wheel slip is neglected unless stated otherwise.

## Differential Drive Robot

- Conventional wheels are used.
- Lateral body velocity is constrained:
  
$$
v = 0
$$

- Left and right wheels are symmetrically placed about the robot center.

## Discrete-Time Assumption

During a sufficiently small timestep $\Delta t$:

$$
u(t) \approx u_k
$$

$$
\omega(t) \approx \omega_{k}
$$

This assumes that linear and angular velocities remain approximately constant during one timestep.

---



