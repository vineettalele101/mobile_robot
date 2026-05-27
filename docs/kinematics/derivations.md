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
![General Mobile Robot Velocity Transformation](<General Mobile Robot Velocity Transformation.png>)

<p align="center">
<b>Figure 1.1:</b> General Mobile Robot Velocity Transformation
</p>

$$
\begin{bmatrix}
\dot{x} \\[6pt]
\dot{y} \\[6pt]
\dot{\psi}
\end{bmatrix}
=
\begin{bmatrix}
u\cos\psi - v\sin\psi \\[6pt]
u\sin\psi + v\cos\psi \\[6pt]
r
\end{bmatrix}
$$

Representing above matrix in more simplified way, 
$$
\begin{bmatrix}
\dot{x} \\[6pt]
\dot{y} \\[6pt]
\dot{\psi}
\end{bmatrix}
=
\begin{bmatrix}
\cos\psi & -\sin\psi & 0 \\[6pt]
\sin\psi & \cos\psi & 0 \\[6pt]
0 & 0 & 1
\end{bmatrix}
\begin{bmatrix}
u \\[6pt]
v \\[6pt]
r
\end{bmatrix}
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
\zeta = J^{-1}(\psi) \dot{\eta}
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
![Wheel Velocity Constraint Geometry](<Wheel Velocity Constraint Geometry.png>)<br>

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
$$\dot{x}_{ci} = \omega_i a_i - \rho_i \dot{\beta}_i \sin \phi_i$$

Substituting the expression for $\rho_i \dot{\beta}_i$ from Step 1 into this equation:
$$\dot{x}_{ci} = \omega_i a_i - \left(\frac{\dot{y}_{ci}}{\cos \phi_i}\right) \sin \phi_i$$

Since $\frac{\sin \phi_i}{\cos \phi_i} = \tan \phi_i$, this simplifies to:
$$\dot{x}_{ci} = \omega_i a_i - \dot{y}_{ci} \tan \phi_i$$

Solve for $\omega_i$
Rearrange the terms to isolate $w_i a_i$:
$$\omega_i a_i = \dot{x}_{ci} + \dot{y}_{ci} \tan \phi_i$$

Divide both sides by $a_i$:
$$\omega_i = \frac{1}{a_i} (\dot{x}_{ci} + \dot{y}_{ci} \tan \phi_i)$$

Finally, the linear combination is rewritten in a standard state-space or kinematic matrix format:
<a id="eq1"></a>
$$
\omega_i
 =
 \begin{bmatrix} 
 \frac{1}{a_i} & 
 \frac{1}{a_i} 
 \tan \phi_i 
 \end{bmatrix}
 \begin{bmatrix} 
 \dot{x}_{ci} \\ 
 \dot{y}_{ci} 
 \end{bmatrix}
 \hspace{1cm} - eq(1)
 $$

**Equation (1)** <br>
[Jump to Equation (5)](#eq5)

---
### 2.2 Velocity Representation in Wheel and Body Frames <br>
---
**Assumptions - Considering Angular Velocity $r = 0$**

The wheel-frame velocity vector is defined as:
$$
{}^{Ci}V_{Ci}
=
\begin{bmatrix}
\dot{x}_{Ci} \\
\dot{y}_{Ci}
\end{bmatrix}
$$

Velocities obtained along the $x_B$ and $y_B$ axes <br>
Along $x_B$    -->     $\dot{x}_{Ci} \cos\theta_{Bi} - \dot{y}_{Ci} \sin\theta_{Bi}$ <br>

Along $y_B$    -->     $\dot{x}_{Ci} \sin\theta_{Bi} + \dot{y}_{Ci} \cos\theta_{Bi}$

Representing the velocity vectors in form of transformation matrix for Velocity vectors with respect to the Body.
$$
{}^{B}_{Ci}R 
= 
\begin{bmatrix}
\cos\theta_{Bi} & -\sin\theta_{Bi} \\
\sin\theta_{Bi} & \cos\theta_{Bi}
\end{bmatrix}
$$
<a id="eq2"></a>    
$$
{}^{B}V_{Ci}
=
{}^{B}_{Ci}R
\begin{bmatrix}
\dot{x}_{Ci} \\
\dot{y}_{Ci}
\end{bmatrix}
=
\begin{bmatrix}
\cos\theta_{Bi} & -\sin\theta_{Bi} \\
\sin\theta_{Bi} & \cos\theta_{Bi}
\end{bmatrix}
\begin{bmatrix}
\dot{x}_{Ci} \\
\dot{y}_{Ci}
\end{bmatrix}
\hspace{1cm} - eq(2)
$$      

**Equation (2)**  
[Jump to Equation (3)](#eq3)

---
### 2.3 Including Robot Angular Velocity
---
![Effect of Robot Angular Velocity on Wheel Velocities](image-1.png)

<p align="center">
<b>Figure 2.2:</b> Effect of Robot Angular Velocity on Wheel Velocities
</p> 

Velocity equation along $x_B$ axis
$$
u - r d_{yi}
=
\dot{x}_{Ci}\cos\theta_{Bi}
-
\dot{y}_{Ci}\sin\theta_{Bi}
$$

Velocity equation along $y_B$ axis
$$
v + r d_{xi}
=
\dot{x}_{Ci}\sin\theta_{Bi}
+
\dot{y}_{Ci}\cos\theta_{Bi}
$$

Experessing the Velocity vectors in terms of Velocity Matrix    
<a id="eq3"></a>
$$
{}^{B}V_{Ci}
=
\begin{bmatrix}
1 & 0 & -d_{yi} \\
0 & 1 & d_{xi}
\end{bmatrix}
\begin{bmatrix}
u \\
v \\
r
\end{bmatrix}
\hspace{1cm} - eq(3)
$$

**Equation (3)**  
[Back to Equation (2)](#eq2)

---
### 2.4 Final General Wheel Equation
---
From [Equation (2)](#eq2) and [Equation (3)](#eq3), we can say that:

$$
\begin{bmatrix}
\cos\theta_{Bi} & -\sin\theta_{Bi} \\
\sin\theta_{Bi} & \cos\theta_{Bi}
\end{bmatrix}
\begin{bmatrix}
\dot{x}_{Ci} \\
\dot{y}_{Ci}
\end{bmatrix}
=
\begin{bmatrix}
1 & 0 & -d_{yi} \\
0 & 1 & d_{xi}
\end{bmatrix}
\begin{bmatrix}
u \\
v \\
r
\end{bmatrix}
$$  

Multiplying both sides by $({{}^{B}_{Ci}R})^{T}$ ,we get, 
<a id="eq4"></a>

$$
 \begin{bmatrix} 
 \dot{x}_{ci} \\ 
 \dot{y}_{ci} 
 \end{bmatrix}

 = 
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
r
\end{bmatrix}
\hspace{1cm} - eq(4)
$$

**Equation (4)**

Substituting the wheel-frame velocity expression from [Equation (4)](#eq4)
into the wheel velocity constraint equation from [Equation (1)](#eq1),
we obtain the general wheel kinematic model:
<a id="eq5"></a>

$$ 
w_i

 = 
 \begin{bmatrix} 
 \frac{1}{a_i} & 
 \frac{1}{a_i} 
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
 r
 \end{bmatrix}
 \hspace{1cm} - eq(5)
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
| $a$ | Wheel Radius |
| $2d$ | Wheel Seperation |
| $\omega_1$ | Angular Velocity of Left Wheel |
| $\omega_2$ | Angular Velocity of Right Wheel |
---
### 3.1 Differential Drive Parameters
---
Defining the parameters to be put into [Equation (5)](#eq5) for a Differential Drive Robot -

For the Left Wheel - 
 
$$
\begin{aligned}
d_{y1} = d \\
d_{x1} = 0 \\
a_1 = a \\
\theta_{B1} = 0 
\end{aligned}
$$

For the Right Wheel - 
$$
\begin{aligned}
d_{y2} = -d \\
d_{x2} = 0 \\
a_2 = a \\
\theta_{B2} = 0
\end{aligned}
$$

**As there are no passive rollers** $\phi_1 = \phi_2 = 0$

---
### 3.2 Applying Parameters to General Wheel Model
---
Therefore, from [Equation (5)](#eq5)

$$ 
\omega_i

 = 
 \begin{bmatrix} 
 \frac{1}{a_i} & 
 \frac{1}{a_i} 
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
 r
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
\omega_1 = 
\frac{1}{a} 
(u -rd)
$$

For the Right Wheel, we get,

$$
\omega_2 = 
\frac{1}{a} 
(u +rd)
$$

Representing these Angular Velocity Equations into a Matrix Form

$$
\begin{bmatrix}
\omega_1 \\[6pt]
\omega_2
\end{bmatrix}
=
\begin{bmatrix}
\frac{1}{a} & -\frac{d}{a} \\[6pt]
\frac{1}{a} & \frac{d}{a}
\end{bmatrix}
\begin{bmatrix}
u \\[6pt]
r
\end{bmatrix}
$$

---
### 3.4 Forward Differential Kinematics
---

[Inverse Differential Kinematics](#idk)

Following the above derived Velocity Transformation Matrix, 
Comparing the above equation with the inverse differential kinematic form,

$$
\begin{bmatrix}
\omega_1 \\[6pt]
\omega_2
\end{bmatrix}
=
\begin{bmatrix}
\frac{1}{a} & -\frac{d}{a} \\[6pt]
\frac{1}{a} & \frac{d}{a}
\end{bmatrix}
\begin{bmatrix}
u \\[6pt]
r
\end{bmatrix}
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
\begin{bmatrix} 
u \\ 
r 
\end{bmatrix} 
= 
\begin{bmatrix} 
\frac{a}{2} & \frac{a}{2} \\ 
-\frac{a}{2d} & \frac{a}{2d} 
\end{bmatrix} 
\begin{bmatrix} 
\omega_1 \\ 
\omega_2 
\end{bmatrix}
$$ 

From the above the Velocity Transformation Matrix,  we get 

$$
u = \frac{a}{2}(\omega_1+\omega_2)
$$

$$
r = \frac{a}{2d}(-\omega_1+\omega_2)








