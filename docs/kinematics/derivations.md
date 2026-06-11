# Differential Drive Derivations

## Table of Contents
[1. Velocity Transformation Matrix](#velocity-transformation-matrix) <br>
[2. General Wheel Kinematic Model](#general-wheel-model) <br>
[3. Differential Drive Robot](#diff-drive-robot)

<a id="velocity-transformation-matrix"></a>
--- 

## 1. Velocity Transformation Matrix 
### 1.1 General Mobile Robot Kinematics
---

![General Mobile Robot Velocity Transformation](images/General%20Mobile%20Robot%20Velocity%20Transformation.png)

<p align="center">
<b>Figure 1.1:</b> General Mobile Robot Velocity Transformation
</p>

$$
\begin{aligned}
\begin{bmatrix}
\dot{x} \\
\dot{y} \\
\dot{\psi}
\end{bmatrix}
&=
\begin{bmatrix}
u\cos\psi - v\sin\psi \\
u\sin\psi + v\cos\psi \\
\omega
\end{bmatrix}
\end{aligned}
$$

Representing above matrix in more simplified way, 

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

This Matrix is represented in more simplified way, 

$$ 
\dot{\eta} = J(\psi) \zeta
$$

---
### 1.2 Forward Differential Kinematics
---

Input (Velocity Commands)  ---> Output (Derivatives of Co-ordinates) <br>
It maps body-frame velocity commands into robot motion in the world frame and is used for motion propagation and analysis.

$$
\dot{\eta} = J(\psi) \zeta
$$

---
### 1.3 Inverse Differential Kinematics
---

Input (Derivatives of Co-ordinates or otherwise Position Trajectory) ---> Output (Velocity Commands) <br>
It maps desired robot motion into required wheel or body velocity commands and is primarily used for control.

$$
\zeta = J^{-1}(\psi)\dot{\eta}
$$

---
### 1.4 Wheeled Mobile Robot Kinematics
---

The above general matrix is represented in a little different way for wheeled robots. 

**Forward Differential Kinematics** -

Wheels move this way --> Robot will move that way

<a id="fdk"></a>

$$
\zeta = W\omega
$$

**Inverse Differential Kinematics**

Robot has to move this way --> Wheels will move that way

<a id="idk"></a>

$$
\omega = W^{-1}\zeta   
$$

<a id="general-wheel-model"></a>

This derivation begins from a general wheel velocity constraint model
and progressively relates wheel angular velocity to robot body velocity
through coordinate transformations and rigid-body kinematics.

---
## 2. General Wheel Kinematic Model

**Assumption - Considering the Left Wheel of the Robot**
<!--
Parameters used in following Derivation : 
| Symbol | Meaning |
| ------ | ----------- |
| $W$ | World |
| $B$ | Point Representing Centre of the Robot Body |
| $C_i$ | Point Representing Centre of the Wheel |
| $x_{Ci}$ | Positive $x$ axis towards the forward of the wheel |
| $y_{Ci}$ | Positive $y$ axis through the wheel axis towards the left of the wheel | 
| $a_i$ | Radius of the Wheel | 
| $r$ | Angular Velocity in counterclockwise direction |
-->
---
### 2.1 Wheel Velocity Constraint
---

![Wheel Velocity Constraint Geometry](images/Wheel%20Velocity%20Constraint%20Geometry.png)<br>

<p align="center">
<b>Figure 2.1:</b> Wheel Velocity Constraint Geometry
</p> 

Isolate the $\rho_i \dot{\beta}_i$ term

The first equation defines the velocity component along the $y$-axis:

$$\dot{y}_{ci} = \rho_i \dot{\beta}_i \cos \phi_i$$

Rearranging this equation to solve for $\rho_i \dot{\beta}_i$:

$$\rho_i \dot{\beta}_i = \frac{\dot{y}_{ci}}{\cos \phi_i}$$

Substitute into the $x$-axis velocity equation
The velocity component along the $x$-axis is given by:

$$\dot{x}_{ci} = \omega_i r_i - \rho_i \dot{\beta}_i \sin \phi_i$$

Substituting the expression for $\rho_i \dot{\beta}_i$ from Step 1 into this equation:

$$\dot{x}_{ci} = \omega_i r_i - \left(\frac{\dot{y}_{ci}}{\cos \phi_i}\right) \sin \phi_i$$

Since $\frac{\sin \phi_i}{\cos \phi_i} = \tan \phi_i$, this simplifies to:

$$\dot{x}_{ci} = \omega_i r_i - \dot{y}_{ci} \tan \phi_i$$

Solve for $\omega_i$
Rearrange the terms to isolate $w_i a_i$:

$$\omega_i r_i = \dot{x}_{ci} + \dot{y}_{ci} \tan \phi_i$$

Divide both sides by $a_i$:

$$\omega_i = \frac{1}{r_i} (\dot{x}_{ci} + \dot{y}_{ci} \tan \phi_i)$$

Finally, the linear combination is rewritten in a standard state-space or kinematic matrix format:

<a id="eq1"></a>

$$
\begin{aligned}
\omega_i
&=
\begin{bmatrix} 
\frac{1}{r_i} & 
\frac{1}{r_i}\tan \phi_i
\end{bmatrix}
\begin{bmatrix} 
\dot{x}_{ci} \\ 
\dot{y}_{ci}
\end{bmatrix}
\end{aligned}
\qquad \text{- eq(1)}
$$

**Equation (1)** <br>
[Jump to Equation (5)](#eq5)

---
### 2.2 Velocity Representation in Wheel and Body Frames <br>
---
**Assumptions - Considering Angular Velocity $\omega = 0$**

The wheel-frame velocity vector is defined as:

$$
\begin{aligned}
{}^{Ci}V_{Ci}
&=
\begin{bmatrix}
\dot{x}_{Ci} \\
\dot{y}_{Ci}
\end{bmatrix}
\end{aligned}
$$

Velocities obtained along the $x_B$ and $y_B$ axes

Along $x_B$:

$$
\dot{x}_{Ci}\cos(\theta_{Bi}) - \dot{y}_{Ci}\sin(\theta_{Bi})
$$

Along $y_B$:

$$
\dot{x}_{Ci}\sin(\theta_{Bi})
+
\dot{y}_{Ci}\cos(\theta_{Bi})
$$

Representing the velocity vectors in the form of a transformation matrix with respect to the body frame:

$$
\begin{aligned}
{}^{B}_{Ci}R 
&= 
\begin{bmatrix}
\cos\theta_{Bi} & -\sin\theta_{Bi} \\
\sin\theta_{Bi} & \cos\theta_{Bi}
\end{bmatrix}
\end{aligned}
$$

<a id="eq2"></a>    

$$
\begin{aligned}
{}^{B}V_{Ci}
&=
{}^{B}_{Ci}R
\begin{bmatrix}
\dot{x}_{Ci} \\
\dot{y}_{Ci}
\end{bmatrix}
&=
\begin{bmatrix}
\cos\theta_{Bi} & -\sin\theta_{Bi} \\
\sin\theta_{Bi} & \cos\theta_{Bi}
\end{bmatrix}
\begin{bmatrix}
\dot{x}_{Ci} \\
\dot{y}_{Ci}
\end{bmatrix}
\end{aligned}
\qquad \text{- eq(2)}
$$ 

**Equation (2)**  
[Jump to Equation (3)](#eq3)

---
### 2.3 Including Robot Angular Velocity
---
![Effect of Robot Angular Velocity on Wheel Velocities](images/Effect%20of%20Robot%20Angular%20Velocity%20on%20Wheel%20Velocities.png)

<p align="center">
<b>Figure 2.2:</b> Effect of Robot Angular Velocity on Wheel Velocities
</p> 

Velocity equation along $x_B$ axis :

$$
\begin{aligned}
u - \omega d_{yi}
&=
\dot{x}_{Ci}\cos(\theta_{Bi}) -
\dot{y}_{Ci}\sin(\theta_{Bi})
\end{aligned}
$$

Velocity equation along $y_B$ axis :

$$
\begin{aligned}
v + \omega d_{xi}
&=
\dot{x}_{Ci}\sin(\theta_{Bi})
+
\dot{y}_{Ci}\cos(\theta_{Bi})
\end{aligned}
$$

Experessing the Velocity vectors in terms of Velocity Matrix    

<a id="eq3"></a>

$$
\begin{aligned}
{}^{B}V_{Ci}
&=
\begin{bmatrix}
1 & 0 & -d_{yi} \\
0 & 1 & d_{xi}
\end{bmatrix}
\begin{bmatrix}
u \\
v \\
\omega
\end{bmatrix}
\end{aligned}
\qquad \text{- eq(3)}
$$

**Equation (3)**  
[Back to Equation (2)](#eq2)

---
### 2.4 Final General Wheel Equation
---
From [Equation (2)](#eq2) and [Equation (3)](#eq3), we can say that:

$$
\begin{aligned}
\begin{bmatrix}
\cos\theta_{Bi} & -\sin\theta_{Bi} \\
\sin\theta_{Bi} & \cos\theta_{Bi}
\end{bmatrix}
\begin{bmatrix}
\dot{x}_{Ci} \\
\dot{y}_{Ci}
\end{bmatrix}
&=
\begin{bmatrix}
1 & 0 & -d_{yi} \\
0 & 1 & d_{xi}
\end{bmatrix}
\begin{bmatrix}
u \\
v \\
\omega
\end{bmatrix}
\end{aligned}
$$  

Multiplying both sides by $({{}^{B}_{Ci}R})^{T}$ ,we get, 
<a id="eq4"></a>

$$
\begin{aligned}
\begin{bmatrix} 
\dot{x}_{ci} \\ 
\dot{y}_{ci} 
\end{bmatrix}
&= 
\begin{bmatrix}
\cos\theta_{Bi} & \sin\theta_{Bi} \\
-\sin\theta_{Bi} & \cos\theta_{Bi}
\end{bmatrix}
\begin{bmatrix}
1 & 0 & -d_{yi} \\
0 & 1 & d_{xi}
\end{bmatrix}
\begin{bmatrix}
u \\
v \\
\omega
\end{bmatrix}
\end{aligned}
\qquad \text{- eq(4)}
$$

**Equation (4)**

Substituting the wheel-frame velocity expression from [Equation (4)](#eq4)
into the wheel velocity constraint equation from [Equation (1)](#eq1),
we obtain the general wheel kinematic model:

<a id="eq5"></a>

$$
\begin{aligned} 
w_i
&= 
\begin{bmatrix} 
\frac{1}{r_i} & 
\frac{1}{r_i} 
\tan \phi_i 
\end{bmatrix} 
\begin{bmatrix}
\cos\theta_{Bi} & \sin\theta_{Bi} \\
-\sin\theta_{Bi} & \cos\theta_{Bi}
\end{bmatrix}
\begin{bmatrix}
1 & 0 & -d_{yi} \\
0 & 1 & d_{xi}
\end{bmatrix}
\begin{bmatrix}
u \\
v \\
\omega
\end{bmatrix}
\end{aligned}
\qquad \text{- eq(5)}
$$

**Equation (5)**

<!-- 
<details>
<summary>Wheel Velocity Transformation</summary>

...derivation...

</details>
-->

<a id="diff-drive-robot"></a>
---

## 3. Differential Drive Robot

Robot Parameters used in derivation :
| Symbol | Meaning |
| ------ | ----------- |
| $r$ | Wheel Radius |
| $2d$ | Wheel Seperation |
| $\omega_{l}$ | Angular Velocity of Left Wheel |
| $\omega_{r}$ | Angular Velocity of Right Wheel |

---
### 3.1 Differential Drive Parameters
---

Defining the parameters to be put into [Equation (5)](#eq5) for a Differential Drive Robot -

For the Left Wheel - 
 
$$
\begin{aligned}
d_{yl} = d \\
d_{xl} = 0 \\
r_l = r \\
\theta_{Bl} = 0 
\end{aligned}
$$

For the Right Wheel -

$$
\begin{aligned}
d_{yr} = -d \\
d_{xr} = 0 \\
r_r = r \\
\theta_{Br} = 0
\end{aligned}
$$

**As there are no passive rollers** $\phi_1 = \phi_2 = 0$

---
### 3.2 Applying Parameters to General Wheel Model
---
Therefore, from [Equation (5)](#eq5)

$$ 
\omega_i = 
\begin{bmatrix} 
\frac{1}{r_i} & 
\frac{1}{r_i} 
\tan \phi_i 
\end{bmatrix} 
\begin{bmatrix}
\cos\theta_{Bi} &
\sin\theta_{Bi} \\
-\sin\theta_{Bi} &
\cos\theta_{Bi}
\end{bmatrix}
\begin{bmatrix}
1 & 0 & -d_{yi} \\
0 & 1 & d_{xi}
\end{bmatrix}
\begin{bmatrix}
u \\
v \\
\omega
\end{bmatrix}
\hspace{1cm} - eq(5)
$$

---
### 3.3 Inverse Differential Kinematics
---

**Assumption:** $v = 0$, since conventional fixed wheels have infinite lateral motion resistance (no sideways slip).

By using [equation(5)](#eq5), We put the variables obtained for the left and right wheel to obtain the angular velocities. 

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

---
### 3.4 Forward Differential Kinematics
---

[Inverse Differential Kinematics](#idk)

Following the above derived Velocity Transformation Matrix, 
Comparing the above equation with the inverse differential kinematic form,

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


is in the form of,

$$
\omega = W^{-1}\zeta   
$$

To get this in form of Forward Differential Kinematics, 
We have already derived the matrix .

[Forward Differential Kinemtics](#fdk)

$$
\zeta = W\omega
$$

$$
\begin{aligned}
\begin{bmatrix} 
u \\ 
\omega
\end{bmatrix} 
&= 
\begin{bmatrix} 
\frac{r}{2} & \frac{r}{2} \\ 
-\frac{r}{2d} & \frac{r}{2d} 
\end{bmatrix} 
\begin{bmatrix} 
\omega_{l} \\ 
\omega_{r}
\end{bmatrix}
\end{aligned}
$$ 

<a id="wfdk"></a>

From the above the Velocity Transformation Matrix,  we get 

$$
u = \frac{r}{2}(\omega_{l}+\omega_{r})
$$

$$
r = \frac{r}{2d}(-\omega_{l}+\omega_{r})
$$

[Jump back to Discrete Time-pose Propogation eqautions](#dtpp)

## 4. Discrete Time-Pose Propogation
So What we derived earlier, is completely based on continous time-pose propogation :

$$
\begin{aligned}
\begin{bmatrix}
\dot{x} \\
\dot{y} \\
\dot{\psi}
\end{bmatrix}
&=
\begin{bmatrix}
u\cos\psi - v\sin\psi \\
u\sin\psi + v\cos\psi \\
\omega
\end{bmatrix}
\end{aligned}
$$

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

As for Differential Drive Robot, $v=0$

The continous time-pose equations become, 

$$
\begin{aligned}
\begin{bmatrix}
\dot{x} \\
\dot{y} \\
\dot{\psi}
\end{bmatrix} 
&=
\begin{bmatrix}
u\cos\psi \\
u\sin\psi \\
\omega
\end{bmatrix}
\end{aligned}
$$

### 4.1 Why do we need Discrete Time-Pose Propogation 

Continous time pose equations mean --> instataneous updates -->  $dt \rightarrow 0$ --> at infinitely small intervals

What they are expressing is that ok at this point of time, exactly at that point of time 

Let's say,

$$
t= 10 sec
\hspace{1cm}
\dot{x} = 2 m/s
$$

From this what do you understand, we try to understand that exactly at that point of time, the linear velocity of mobile robot was $2 m/s$ or we can say that the position of mobile robot along the global x axis $x_W$ was changing at the rate of $2m/s$. 

It only tells us about the instantaneous speed of the mobile robot. It does not tell us about the position or distance travelled by it.

To get the actual position, we need to accumulate position over time, 

$$ 
\dot{x} = u\cos\psi
$$

means :

$$
x(t) = \int u(t)\cos(\psi(t))dt
$$

$$ 
\psi(t) = \int \omega dt
$$

What integration means add tiny motion continously, 

Let's say every instant robot moves $0.0001 m$ , then

`0.0001 + 0.0001 + 0.0001 + ....`

accumulates complete motion. That infinite accumulation is what the integration represents here.

Analytically this integration seems possible but, it becomes too complicated as soon as we start working on it so we tried to find another way to make sure we can find replicate the final results. 

In the above two equation where integration is represented for $x(t)$ and $\psi(t)$, we can see that a lot of complications are present because

$x$ changes over time <br>
$u$ changes over time <br>
$\psi$ changes over time <br>

Concluding that a lot of variables get interconnected and tangled in some sorts of complicated integration mess. And we also have got few more variables like controls,sensors,noise, which again makes this more ugly. 

Here come the alternative to what we were trying to achieve above but in much more simple manner, 

rather than solving $x(t)$ for all the time analytically, 

We will assume, over a very small timestep $\Delta(t)$, we consider that there is no or very small change in motion.

$$
u(t) = u_k
$$

$$ 
\omega(t) = \omega_{k}
$$

during a very small time-frame (time-step), This above approximation is valid. 


The continous time-pose propogation does is it calculates everything at infinitesmally small time-step, which **computationally is impossible**.

That is the main reason we go for Discrete time-pose propogation that is becuase it is computationally possible, obviously smaller the timestep bettter the apprximation. **But it is not infinetesmally small**

### 4.2 Derivation of Discrete time-pose Propogation Law

**Euler Forward Discretization**

Suppose you have a differential equation:

$$
\dot{x}(t) = f(x,t)
$$

The dot notation means derivative:

$$
\dot{x}(t) = \frac{dx}{dt}
$$

Euler method approximates:

$$
\frac{dx}{dt}
\approx
\frac{x_{k+1} - x_k}{\Delta t}
$$

This is called a **forward finite difference approximation**.

Then rearranging, we get :

$$
\begin{aligned}
x_{k+1} 
&=
x_k + \dot{x}_k \Delta t
\end{aligned}
$$

In continous time equation, 

$$
\dot{x} = u\cos\psi
$$

Using Euler Forward Discretization,

$$
\dot{x}\approx
\frac{x_{k+1} -x_k}{\Delta t}
$$

Substituting, we get :

$$ 
\frac{x_{k+1} -x_k}{\Delta t} =
u_k\cos\psi_k
$$

Rearranging, we get: 

$$
x_{k+1}= 
x_{k}+
u_k\cos\psi_k\Delta t
$$

Similarly :

$$
y_{k+1}= 
y_{k}+
u_k\sin\psi_k\Delta t
$$

$$
\psi_{k+1} = 
\psi_{k} +
\omega_{k}\Delta t
$$

**Key Assumption :**

Over sufficiently small timestep $\Delta t$ , linear and angular velocities remain approximately constant.

Substituting the Discrete time-pose propogation equations in our [Wheeled Forward Differential Kinematics](#wfdk) Equations , we get 

<a id="dtpp"></a>

$$
u_k = \frac{r}{2}(\omega_{l,k}+\omega_{r,k})
$$

$$
\omega_{k} = \frac{r}{2d}(-\omega_{l,k}+\omega_{r,k})
$$

Final Discrete Time-pose Propogation equations become :

$$
x_{k+1}= 
x_{k} +
\frac{r}{2}(\omega_{l,k}+\omega_{r,k})
\cos\psi_k\Delta t
$$

$$
y_{k+1}= 
y_{k} +
\frac{r}{2}(\omega_{l,k}+\omega_{r,k})
\sin\psi_k\Delta t
$$

$$
\psi_{k+1}= 
\psi_{k}+
\frac{r}{2d}(-\omega_{l,k}+\omega_{r,k})
\Delta t
$$

## 5. Motion Interpretation 
By Assumming the following cases in the [Wheeled Forward Differential Kinematics](#wfdk) Equations, 

$$
u = \frac{r}{2}(\omega_{l}+\omega_{r})
$$

$$
\omega = \frac{r}{2d}(-\omega_{l}+\omega_{r})
$$


### 5.1 Straight Line Motion

$$
 \omega_{l} = \omega_{r}
$$

then : 

$$ 
\omega = 0 
$$

Which means there was no change in initial orientation, and so only $x$ and $y$ were the parameters which were changing. 

### 5.2 Rotational Motion about itself

$$
\omega_{l} = - \omega_{r}
$$

then : 

$$
u = 0 
$$

Which means that there is no linear velocity, while only the orientation of the mobile robot is changing, concluding $x$ and $y$ are not changing for the mobile robot frame, while only $\psi$ is changing. 

### 5.3 Circular Arc Motion 

$$
\omega_{l} \neq  \omega_{r}
$$

then : 

$$
u \neq 0
\qquad
and
\qquad
\omega \neq 0
$$

While for Circular Arc Motion (with Constant Radius) :

$$
u = constant
$$

$$
\omega = constant
$$

Which means that for getting a constant radius Circular Arc Motion,  Angular Velocities of both Wheels must be not equal to zero, resulting in both Linear Velocity about $x$ axis $u$ and Angular Velocity about $z$ axis $\omega$ of the robot are not equal to zero. 

For producing a constant radius Circular Arc Motion, Linear Velocity $u$ and Angular Velocity $\omega$ of the robot must be constant. 

### 5.4 Elliptical or Arbitrary Curved Motion 

$$
\omega_{l} \neq  \omega_{r}
$$

then : 

$$
u\neq 0
\qquad
and
\qquad
\omega \neq 0
$$

For Elliptical or Arbitrary Curved Motion :

$$
u\neq constant 
$$

$$
\omega \neq constant
$$

The key difference for this arbitrary curved motion is that the linear velocity $u$ and Angular Velocity $\omega$ of the Robot are constantly changing with respect to time, resulting in the following motion.




