# Wheel Encoder Model Derivations

## Counts --> Angular Displacement 

The encoder does not directly measure wheel angle. Instead, it measures the number of counts generated as the wheel rotates.

For one complete wheel revolution:

$$
CPR
\hspace{1mm}
=
2 \pi
\hspace{1mm}
radians
$$

where: 
- CPR : Counts Per Revolution 
- $ 2 \pi \hspace{1mm} radians $ = One complete Revolution

To determine how much angular displacement corresponds to a single count, divide both sides by CPR, we get:

$$
1 count =
\frac{2\pi}{CPR}
$$

Now suppose the encoder reports **(N) cumulative counts measured since encoder initialization** 

Since each count represents  $\frac{2\pi}{CPR}$ radians, the total angular displacement $\theta$ becomes 

$$ 
\theta =
N 
\times
\frac{2\pi}{CPR}
$$

This equation converts encoder counts into wheel rotation.

## Angular Displacement --> Linear Distance

Once the wheel angular displacement is known, the linear distance travelled by the wheel can be determined.

The circumference of the wheel, 

$$
C = 2 \pi r
$$

where $r$ : Wheel radius 

A full revolution corresponds to: 

$$
2 \pi
\hspace{1mm}
\text{radians}
$$

and moves the wheel forward by :

$$
2 \pi r
\hspace{1mm}
\text{meters}
$$

If the wheel rotates by only $\theta$ radians, then it completes a fraction :

$$
\frac{\theta}{2\pi}
$$

of a full revolution.

Therefore, the distance travelled is: 

$$
s = 
\frac{\theta}{2\pi}
\times
2 \pi r
$$

Cancel $2 \pi$ :

$$
s = 
r \theta
$$

This is the standard arc-length equation. This relationship assumes pure rolling motion, meaning the wheel rolls without slipping relative to the ground.


## Velocity Estimation

Wheel encoders do not directly measure velocity.

Instead, velocity must be estimated from successive measurements of wheel angle or wheel displacement.

From basic kinematics, velocity is defined as:

$$
Velocity =
\frac{Displacement}{Time}
$$

Since wheel angles are reconstructed from encoder counts, successive encoder measurements can be used to estimate wheel angular velocities.

Assuming that 

- At time $t_1$, wheel encoder reading is $N_1$ cumulative counts

- At time $t_2$, wheel encoder reading is $N_2$ cumulative counts

The change in encoder counts during this interval is therefore :
$$
\Delta N = N_2 - N_1 
$$

Since each encoder count corresponds to an angular displacement of 2π/CPR radians, the angular displacement during this interval becomes:

$$
\Delta \theta = 
\Delta N 
\times
\frac{2 \pi}{CPR}
$$

The linear displacement travelled by the wheel during this interval becomes:

$$
\Delta s =
r \Delta \theta
$$

Time Interval :

$$
\Delta t =
t_2 - t_1
$$

Therefore, the angular velocity is defined as : 

$$
\omega =
\frac{\Delta \theta}{\Delta t}
$$

Substituting for $\Delta \theta$ :

$$
\omega = 
\frac{\Delta N }{\Delta t}
\times
\frac{2 \pi}{CPR}
$$

and the linear velocity is defined as :

$$
u =
\frac{\Delta s}{\Delta t}
$$

here $u$ = Wheel linear velocity (m/s)

## Wheel Odometry Model
The encoder-derived wheel angular velocities are then interpreted using differential-drive kinematics to estimate the robot motion.

### Wheel Angular Velocity Estimation 

From angular velocity :

$$
\omega_{l} =
\frac{\Delta \theta_{l}}{\Delta t}
$$

$$
\omega_{r} =
\frac{\Delta \theta_{r}}{\Delta t}
$$

where :
- $\omega_{l}$ : Left Wheel angular velocity
- $\omega_{r}$ : Right Wheel angular velocity

### Robot Velocity Estimation

For Detailed Derivation : ```docs/kinematics/derivations.md```

Using Differential Drive Kinematics : 

$$
u = 
\frac{r}{2}
(\omega_{r} + \omega_{l})
$$

$$
\omega =
\frac{r}{2d}
(-\omega_{l} + \omega_{r})
$$

where :
- $r$ : Radius of Wheel
- $u$ : Robot Linear Velocity
- $\omega$ : Robot Angular Velocity
- $ 2d $ : Wheel separation (distance between two wheels)

### Pose Propagation

The robot velocities estimated from encoder measurements are treated as constant over the sampling interval Δt.

Updating pose using Discrete time-pose propagation equations :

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