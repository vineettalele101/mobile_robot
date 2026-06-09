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

To determine how much angular displacement corresponds to a single count, divide both side by CPR, we get:

$$
1 count =
\frac{2\pi}{CPR}
$$

Now suppose the encoder reports (N) counts. 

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
C = 2 \pi a
$$

where $a$ : Wheel radius 

A full revolution corresponds to: 

$$
2 \pi
\hspace{1mm}
\text{radians}
$$

and moves the wheel forward by :

$$
2 \pi a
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
d = 
\frac{\theta}{2\pi}
\times
2 \pi a
$$

Cancel $2 \pi$ :

$$
s = 
a \theta
$$

This is the standard arc-length equation.

## Velocity Estimation

Wheel encoders do not directly measure velocity.

Instead, velocity must be estimated from successive measurements of wheel angle or wheel displacement.

Standard Formula of Velocity is :

$$
Velocity =
\frac{Displacement}{Time}
$$

Assuming that 
At time $t_1$, the wheel angle is $\theta_1$, the position is $s_1$,

At time $t_2$, the wheel angle is $\theta_2$, the position is $s_2$,

The angular displacement during the time interval is :

$$
\Delta \theta =
\theta_2 - \theta_1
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

and the linear velocity is defined as :

$$
u =
\frac{\Delta s}{\Delta t}
$$

here $u$ = Wheel linear velocity (m/s)

## Wheel Odometry Model 