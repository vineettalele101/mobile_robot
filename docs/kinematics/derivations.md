# Generalized Wheel Kinematic Model 
**Considering the Left Wheel of the Robot**

Parameters used in following Derivation : 
| Symbol | Meaning |
| ------ | ----------- |
| $W$ | World |
| $B$ | Point Representing Centre of the Robot Body |
| $C_i$ | Point Representing Centre of the Wheel |
| $x_{Ci}$ | Positive $x$ axis towards the forward of the wheel |
| $y_{Ci}$ | Positive $y$ axis through the wheel axis towards the left of the wheel | 
| $a_i$ | Radius of the Wheel | 
| $r$ | Angular Velocity in counterclockwise direction |## Step-by-Step Derivation
![](image.png)
### 1. Isolate the $\rho_i \dot{\beta}_i$ term
The first equation defines the velocity component along the $y$-axis:
$$\dot{y}_{ci} = \rho_i \dot{\beta}_i \cos \phi_i$$

Rearranging this equation to solve for $\rho_i \dot{\beta}_i$:
$$\rho_i \dot{\beta}_i = \frac{\dot{y}_{ci}}{\cos \phi_i}$$

### 2. Substitute into the $x$-axis velocity equation
The velocity component along the $x$-axis is given by:
$$\dot{x}_{ci} = w_i a_i - \rho_i \dot{\beta}_i \sin \phi_i$$

Substituting the expression for $\rho_i \dot{\beta}_i$ from Step 1 into this equation:
$$\dot{x}_{ci} = w_i a_i - \left(\frac{\dot{y}_{ci}}{\cos \phi_i}\right) \sin \phi_i$$

Since $\frac{\sin \phi_i}{\cos \phi_i} = \tan \phi_i$, this simplifies to:
$$\dot{x}_{ci} = w_i a_i - \dot{y}_{ci} \tan \phi_i$$

### 3. Solve for $w_i$
Rearrange the terms to isolate $w_i a_i$:
$$w_i a_i = \dot{x}_{ci} + \dot{y}_{ci} \tan \phi_i$$

Divide both sides by $a_i$:
$$w_i = \frac{1}{a_i} (\dot{x}_{ci} + \dot{y}_{ci} \tan \phi_i)$$

### 4. Express in Matrix Form
Finally, the linear combination is rewritten in a standard state-space or kinematic matrix format:
<a id="eq1"></a>
$$
 \begin{bmatrix} 
 \dot{x}_{ci} \\ 
 \dot{y}_{ci} 
 \end{bmatrix}
 \hspace{1cm} - eq(1)
 $$

 **Equation (1)** 

## Expressing the Velocity of Wheel with Respect to it and the Robot Body.
**Assumptions - Considering Angular Velocity $r = 0$**
### 1. Defining the Velocity Vectors as derivative of the position matrix with respect to itself.
$$
{}^{Ci}V_{Ci}
=
\begin{bmatrix}
\dot{x}_{Ci} \\
\dot{y}_{Ci}
\end{bmatrix}
$$
### 2. Velocities obtained along the $x_B$ and $y_B$ axes 
Along $x_B$    -->     $\dot{x}_{Ci} \cos\theta_{Bi} - \dot{y}_{Ci} \sin\theta_{Bi}$

Along $y_B$    -->     $\dot{x}_{Ci} \sin\theta_{Bi} + \dot{y}_{Ci} \cos\theta_{Bi}$

### 3. Representing the velocity vectors in form of transformation matrix for Velocity vectors with respect to the Body.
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

### 4. Considering the Angular Velocity $r$ in Counterclockwise Direction and then deriving the Velocity Transformation Matrix
![Reference Image for the case when there is angular velocity in the Robot Body and how does it affect the Wheel velocities](image-1.png)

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

Taking transpose of matrix ${}^{B}_{Ci}R$ ,we get, 
<a id="eq4"></a>

$$
 \begin{bmatrix} 
 \dot{x}_{ci} \\ 
 \dot{y}_{ci} 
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
\begin{bmatrix}
\cos\theta_{Bi} & \sin\theta_{Bi} \\
-\sin\theta_{Bi} & \cos\theta_{Bi}
\end{bmatrix}
\hspace{1cm} - eq(4)
$$

**Equation (4)**

Putting [Equation (4)](#eq4) in [Equation (1)](#eq1), we get,

$$ 
w_i

 = 
 \begin{bmatrix} 
 \frac{1}{a_i} & 
 \frac{1}{a_i} 
 \tan \phi_i 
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
 \begin{bmatrix}
 \cos\theta_{Bi} & \sin\theta_{Bi} \\
 -\sin\theta_{Bi} & \cos\theta_{Bi}
 \end{bmatrix}
$$ 
