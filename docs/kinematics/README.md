# Differential Drive Kinematics 

**Wheeled Mobile Robot** - One of the most popular locomotion mechanisms. As the name says it is an autonomous robot which can move and navigate on ground.

**Differential Wheel Drive** - 2 Independently controlled wheels which share a common axis.

**Differential Drive Kinematics** - Analysis of Motion (without considering Forces or efforts) of a Differential Drive Wheeled Robot.

---

## Reference Frame - 

Have you ever thought about why do we need a Reference ? Won't it be fine without one ?<br>
Yeah a Robot can move without a reference, surely it can rotate about itself, and can do lots of stuff. But *something is missing* <br>
If our Robot moves from a point A to point B (let's say in a straight line motion), How will we know how much distance it moved ? <br>
Towards the end of this we conclude that for a Robot to know its position, orientation and other factors (like Velocity,etc.) it needs to have a Reference. <br>
Without a reference frame, the robot may still move physically, but its motion cannot be described, measured, or interpreted meaningfully..<br>
For stating a reference frame we need to state a Co-ordinate System, and here we are going with Cartesian Co-ordinate System. <br>
In Cartesian Co-ordinate System, we have 3 mutually perpendicular axes $(x,y,z)$, but as our motion is in plane we can go for only 2 axes $(x,y)$.<br>
When we get to the frames, we define two different reference frames one for the world (that will be fixed) and other for the mobile robot (can translate and change orientation ). <br>

---
### World Frame $\{W\}$  - 
---
The world frame is the fixed global reference frame in which the robot position is observed.
Convention used :
- Positive X-axis is right
- Positive Y-axis is upward
- Positive Rotation is counterclockwise

The World Frame does not move with the robot.

          +Y
          ^
          |
          |
          O-------> +X

---
### Robot Base Frame $\{B\}$ - 
---

The Robot Frame is attached to the center of the body.
Convention used :
- Positive X-axis points forward
- Positive Y-axis points toward the left side of the robot
- Positive Z-axis points upward

The Robot Frame moves together with the robot.

        +y_B
          ^
          |
          |
          O-------> +x_B

---
## Robot Pose Representation - 

The Robot pose is represented as :

$$
X = 
\begin{bmatrix}
x	    \\
y     \\
\psi
\end{bmatrix}
$$

- $x$ - Robot position measured along the world-frame X-axis
- $y$ - Robot position measured along the world-frame Y-axis
- $\psi$ - Heading angle of the Robot Frame with respect to the world frame

The heading angle $\psi$ is measured counterclockwise from the world-frame $x$ axis to the robot-frame $x_B$ axis.

- Positive heading rotation is defined as counterclockwise.
- Heading angles are represented in radians.
- The robot heading angle $\psi$ is wrapped to the interval ${(-\pi,\pi]}$ to maintain a bounded and numerically stable orientation representation.


The robot state in planar motion therefore has three degrees of freedom (DOF):
- translation along X
- translation along Y
- rotation about Z

---
## Velocity Representation in Different Frames 
The Robot motion can be described from two different perspectives: 
- The motion of Robot with respect to the World Frame 
- The motion of Robot with respect to the Robot Body Frame 

In the world frame, the robot position changes as:

$$
\begin{bmatrix}
\dot{x} \\
\dot{y} \\
\dot{\psi}
\end{bmatrix}
$$

These quantities describe how the robot pose changes with respect to the fixed world reference frame.<br>

However, the robot itself experiences motion in its own body frame in terms of: <br>

$$
\begin{bmatrix}
u	\\
v \\
\omega
\end{bmatrix}
$$

where : <br>
$u$ -> Linear velocity along $x_B$ <br>
$v$ -> Lateral velocity along $y_B$ <br>
$\omega$ -> Angular Velocity about robot body $z$ axis

For differential Drive Robot: 
$v=0$, because conventional wheels have infinite lateral resistance (no slip allowed) under ideal conditions.

---
## Velocity Transformation Matrix 

The Robot Velocities expressed (transformed) in terms of world frame to describe the global motion. 

The Transformation matrix generally represented as:
 
$$
\begin{aligned}
\begin{bmatrix}
\dot{x} \\
\dot{y} \\
\dot{\psi}
\end{bmatrix}
&=
\begin{bmatrix}
\cos\psi & -\sin\psi & 0 \\
\sin\psi & \cos\psi & 0 \\
0 & 0 & 1
\end{bmatrix}
\begin{bmatrix}
u \\
v \\
\omega
\end{bmatrix}
\end{aligned}
$$

This Matrix maps the Robot Frame Motion to Global (World Frame) Motion.

In General Kinematics represented as, 

$$ 
\dot{\eta} = J(\psi)\zeta
$$

where: 

$$
\dot{\eta} =
\begin{bmatrix}
\dot{x} \\
\dot{y} \\
\dot{\psi}
\end{bmatrix}
\hspace{2mm}
and 
\hspace{3mm}
\zeta = 
\begin{bmatrix}
u \\
v \\
\omega
\end{bmatrix}
$$

---

## Differential Drive Robot

A Differential Drive Robot uses two independently driven Conventional Wheels which share a common axis. 

The Robot motion is completely defined by :
- Left Wheel Angular Velocity 
- Right Wheel Angular Velocity

The main robot parameters are:
| Symbol | Meaning |
| --- | --- |
| $r$ | Wheel Radius |
| $2d$ | Wheel Separation |
| $\omega_{l}$ | Angular Velocity of Left Wheel |
| $\omega_{r}$ | Angular Velocity of Right Wheel |

---
<a id="idk"></a>
## Inverse Differential Kinematics 

Robot has to move this way --> Wheels will move that way 

Equations of Angular Velocities obtained for a Differential Drive Robot :
For the Left Wheel, we get, 

$$
\omega_{l} = 
\frac{1}{r} 
(u -\omega d)
$$

For the Right Wheel, we get,

$$
\omega_{r} = 
\frac{1}{r} 
(u + \omega d)
$$

Representing these Angular Velocity Equations into a Matrix Form

$$
\begin{aligned}
\begin{bmatrix}
\omega_{l} \\
\omega_{r}
\end{bmatrix}
&=
\begin{bmatrix}
\frac{1}{r} & -\frac{d}{r} \\
\frac{1}{r} & \frac{d}{r}
\end{bmatrix}
\begin{bmatrix}
u \\
\omega
\end{bmatrix}
\end{aligned}
$$

This form is useful for :
- teleoperation
- trajectory tracking
- motion control
---
<a id="fdk"></a>
## Forward Differential Kinematics 

Wheels move this way --> Robot will move that way 

Equations for the Linear Velocity $u$ and Angular Velocity $r$ are obtained as: <br>

$$
u = \frac{r}{2}(\omega_{l}+\omega_{r})
$$

$$
\omega = \frac{r}{2d}(-\omega_{l}+\omega_{r})
$$


## Discrete Time-Pose Propagation 

Continuous-time kinematic equations describe instantaneous robot motion.
However, a real simulator updates robot state at finite time intervals
$\Delta t$.

Therefore, the continuous model must be converted into a discrete-time
state update law suitable for numerical simulation. 

### Continous Time Equations 

$$
\begin{bmatrix}
\dot{x} \\
\dot{y} \\
\dot{\psi}
\end{bmatrix} =
\begin{bmatrix}
u\cos\psi  \\
u\sin\psi  \\
\omega
\end{bmatrix}
$$

These equations define the instantaneous robot motion in the world frame.

<a id="efd"></a>
### Euler Forward Discretization 

Using Euler Forward discretization,

$$
x_{k+1} = x_k + \dot{x}_k \Delta t
$$

the continuous-time model becomes:

$$
x_{k+1}= 
x_{k}+
u_k\cos\psi_k\Delta t
$$

$$
y_{k+1}= 
y_{k}+
u_k\sin\psi_k\Delta t
$$

$$
\psi_{k+1}= 
\psi_{k}+
\omega_{k}\Delta t
$$



**Key Assumption :**

Over sufficiently small timestep $\Delta t$ , linear and angular velocities remain approximately constant.

Substituting the Discrete time-pose propagation equations in Wheeled Forward Differential Kinematics Equations , we get 

$$
u_k = \frac{r}{2}(\omega_{l,k}+\omega_{r,k})
$$

$$
\omega_{k} = \frac{r}{2d}(-\omega_{l,k}+\omega_{r,k})
$$

Final Discrete Time-pose Propagation equations become :

$$
x_{k+1}= 
x_{k}+
\frac{r}{2}(\omega_{l,k}+\omega_{r,k})
\cos\psi_k\Delta t
$$

$$
y_{k+1}= 
y_{k}+
\frac{r}{2}(\omega_{l,k}+\omega_{r,k})
\sin\psi_k\Delta t
$$

$$
\psi_{k+1}= 
\psi_{k}+
\frac{r}{2d}(-\omega_{l,k}+\omega_{r,k})
\Delta t
$$

## 5. Assumptions and Limitations 

### Assumptions

- Wheel velocities remain approximately constant during a timestep.
- The timestep $\Delta t$ is sufficiently small.
- No lateral slip is assumed.

### Numerical Limitation

Euler Forward integration is a first-order approximation.
Larger timesteps increase numerical integration error.


## 6. Equation to Code Traceability 

| Equations | File | Function |
| --- | --- | --- |
| [Forward Kinematics](#fdk) | kinematics.py | forward_kinematics() |
| [Inverse Kinematics](#idk) | kinematics.py | inverse_kinematics() |
| [Euler Forward Discretization](#efd) | kinematics.py | propagate_pose() |




