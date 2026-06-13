# Encoders

## Why do we need Encoders?

Is there really any need for us to use encoders? We have already derived the robot pose using kinematics, so why do we need another component to tell us where the robot is?

Whatever we derived earlier in the kinematics section and later implemented through the Truth Simulator definitely works. In fact, that is what gives us the **Ground Truth State** of the robot.

However, in real robots, we never know with complete certainty what is actually happening. In the Truth Simulator, we assume that both wheels are operating at specific speed values, and those values are directly available to us. But in reality, do we truly know that the wheels are rotating at exactly those speeds?

**No.**

The robot does not automatically know what its wheels are actually doing. It only knows the commands that were sent to the motors. Whether the wheels followed those commands correctly is an entirely different question.

As we move from an ideal mathematical model towards a real robotic system, we begin giving the robot the ability to observe and estimate what is happening in reality. This allows us to compare the theoretical output predicted by kinematics with the actual motion of the robot.

There can be many reasons why the real robot behaves differently from the ideal model:

* Battery voltage drops
* Wheel slip occurs
* External load changes
* Motor heating affects performance
* Manufacturing imperfections exist
* Sensor inaccuracies are present

But how can the robot know that any of these effects have occurred?

This is where the **Wheel Encoder (Rotary Encoder)** becomes important.

The encoder essentially tells the robot:

> "I cannot tell you the theoretical motion, but I can tell you how much wheel rotation has actually been measured."

It does this using **counts**.

For every encoder, we define a parameter called **CPR (Counts Per Revolution)**. CPR represents the number of counts generated during one complete revolution of the wheel or motor shaft. This is a fixed mechanical property of the encoder and cannot be changed through software.

Using these counts, we can estimate:

**Counts → Wheel Rotation → Wheel Travel → Robot Motion → Robot Pose**

This introduces an important realization:

The Ground Truth Pose obtained from kinematics is not something that a real robot has direct access to. It exists only because the simulator knows the exact wheel motions. In the real world, the robot must estimate its pose using imperfect sensor measurements.

This leads us to a second state representation:

## Truth State vs Estimated State

### Truth State

**Theoretical wheel rotation → Kinematics → True robot motion**

This is the ideal state known internally by the simulator.

### Estimated State

**Real wheel rotation → Encoder counts → Estimated wheel rotation → Kinematics → Estimated robot motion**

This is the state reconstructed from sensor measurements.

Therefore:

* **Truth State** represents what is theoretically happening.
* **Estimated State** represents what the robot believes is happening based on its measurements.

The purpose of encoders is not to replace kinematics.

Kinematics tells us **how wheel motion produces robot motion**.

Encoders tell us **how much wheel rotation was measured**.

Both are required together to estimate the robot's pose in the real world.

## Encoder Count Model 

```text
Real Wheel Rotation
        │
        ▼
Encoder Counts
        │
        ▼
Estimated Wheel Rotation
        │
        ▼
Kinematics
        │
        ▼
Estimated Robot Motion
```

### Notation

| Symbol | Meaning |
| --- | --- |
| CPR | Counts Per Revolution |
| $\Delta$count | Change in encoder count |
| $\theta$ | Wheel angle |
| $r$ | Wheel radius |

### Assumptions

- CPR = 360 
- Encoder mounted on motor shaft 
- Counts accumulated over time 

## Encoder Count Interpretation

Wheel encoders measure wheel rotation in the form of counts. Each count corresponds to a small amount of wheel rotation determined by the encoder's Counts Per Revolution (CPR).

Encoder readings can generally be interpreted in two ways: 
- **Incremental counts**: the number of counts generated during a single sampling interval.
- **Cumulative counts**: the total number of counts accumulated since the encoder was initialized.

In this project, encoder readings are modeled as cumulative counts. Therefore, the wheel motion during a sampling interval is obtained by computing the difference between two successive encoder readings: 

$$ 
\Delta N =
N_k - N_{k-1}
$$

where :
- $N_k$ : current Encoder count
- $N_{k-1}$ : previous Encoder count
- $\Delta {N}$ : counts generated during the interval

The count difference is then converted into angular displacement, wheel travel, and ultimately used for wheel odometry estimation.

## Gearbox 

In this project Gearbox Ratio is defined as :

$$ 
G =
\frac{motor \:revolutions}{wheel \: revolutions}
$$

As the encoder is on motor shaft :

$$ 
CPR_{wheel} = CPR_{motor} \times G
$$

where $G$ is Gearbox ratio, 

## Counts --> Angular Displacement 

For one complete wheel revolution : 

$$
CPR
\hspace{1mm}
=
2 \pi
\hspace{1mm}
radians
$$

Therefore, 

$$
1 count =
\frac{2\pi}{CPR}
$$

Thus, 

$$ 
\Delta \theta =
\Delta {N} 
\times
\frac{2\pi}{CPR * G}
$$

where :

| Symbol | Meaning | Units |
| --- | --- | --- |
| $\Delta \theta$ | Wheel angular Displacement | rad |
| $\Delta N$ | Count Difference | counts |
| CPR | Counts per revolution | counts / rev |
| G | Gearbox Ratio | - |


## Angular Displacement --> Linear Distance

Once you know the wheel rotation :

For rolling without slip,

$$
\Delta s = 
r \Delta \theta
$$

Substituting $\Delta \theta$ :

$$ 
\Delta s = 
\Delta {N} 
\times
\frac{2\pi r}{CPR * G}
$$

where: 

$\Delta s$ is total linear displacement travelled by the wheel (in m).

## Wheel Velocity Estimation 

Defining Angular Velocity $\omega$ :

$$
\omega =
\frac{\Delta \theta}{\Delta t}
$$

Substituting $\Delta \theta$ :

$$
\omega = 
\frac{2 \pi}{CPR * G}
\times
\frac{\Delta N}{\Delta t}
$$

Defining Linear Velocity $u$ :

$$
u = 
r \omega
$$

or

$$
u =
\frac{\Delta s}{\Delta t}
$$

where :

| Symbol | Meaning | Units | 
| --- | --- | --- | 
| $u$ | Linear Velocity of the wheel | m/s |
| $\omega$ | Angular Velocity of the wheel | rad/s |
| $\Delta t$ | Time interval measured | seconds |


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
