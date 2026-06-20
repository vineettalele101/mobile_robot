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
\frac{2 \pi}{CPR \times G}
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

## Quantization Discussion

Wheel encoders measure motion using discrete counts rather than continuous angular displacement. Because the encoder has a finite number of counts per revolution (CPR), small wheel motions may not immediately produce a change in the measured count value.

The smallest measurable angular increment is :

$$ 
\Delta \theta_{min} =
\frac{2 \pi}{CPR}
$$

and the corresponding wheel travel resolution is :

$$
\Delta s_{min} =
r \Delta \theta_{min}
$$

where :
- CPR : Encoder Counts Per Revolution
- $r$ : Wheel Radius

### Effect on Velocity Estimation

Wheel angular velocity is estimated from the change in encoder counts over a sampling interval:

$$ 
\omega =
\frac{\Delta \theta}{\Delta t}
$$

At low wheel speeds :
- the wheel rotates only a small amount during each sampling period
- count changes occur infrequently
- measured velocity alternates between zero and sudden jumps

This produces a staircase-like velocity estimate.

Higher CPR values reduce the quantization step size and improve low-speed resolution.

Increasing the sampling interval can also reduce quantization effects becuase more counts accumulate before velocity is computed. However, this comes at the cost of temporal responsiveness.

## Noise Model

Noise is a **random error**.

The encoder model includes additive white Gaussian noise applied to the measured encoder counts (or equivalently to the derived wheel displacement).

A noise model is a mathematical description of how sensor measurements differ from reality.

If the true value is :

$$ 
z_{true}
$$

then sensor reports :

$$ 
z_{measured} = z_{true} + errors
$$

These errors may come from :
- random fluctuations,
- manufaturing imperfections,
- electronic interference,
- temperature effects,
- calibration errors.

Type of noise we are going to use is **Additive White Gaussian Noise**

Model :

$$
n
\sim
N (0,\sigma^2)
$$

meaning :
- mean = 0 
- variance = $\sigma^2$
- standard deviation = $\sigma$

Why white ??

Becuase it contains all frequencies equally. 

Why gaussian ??

Because many small disturbances combine to approximately form a normal distribution. The famous bell curve.

### Properties

Mean :

$$ 
E[n] = 0
$$

Variance :

$$
Var(n) = 
\sigma^2
$$

### Encoder Noise Model

True angular velocity :

$$
\omega_{true}
$$

Measured angular velocity :

$$
\omega =
\omega_{true} +
n_{\omega}
$$

where :

$$
n_{\omega}
\sim
N (0,{\sigma_\omega}^2)
$$

The noise is assumed to be :
- zero mean,
- independent between wheels
- independent between sampling intervals

Although simplified, this model is sufficient for studying the effect of measurement uncertainty on wheel odometry.

## Constant Bias Model

This is **systematic error**.

Imagine that every time the encoder reports wheel motion, it consistently adds a little extra amount.

The wheel may rotate by :

$$
\Delta \theta_{true}
$$

but the encoder reports :

$$
\Delta \theta_{measured} =
\Delta \theta_{true} +
b
$$

where :
b = costant bias (rad/sample)

### Encoder Velocity Model

Since, 

$$
\omega =
\frac{\Delta \theta}{\Delta t}
$$

the measured wheel speed becomes, 

$$
\omega_{measured} = 
\omega_{true} +
\frac{b}{\Delta t}
$$

### Effect on Odometry

Suppose both wheels have **equal bias** :

$$
b_l =
b_r
$$

Then, 

Left Wheel : 

$$
\Delta s_l = 
r (\Delta \theta_l + b)
$$

Right Wheel :

$$
\Delta s_r = 
r (\Delta \theta_r + b)
$$

Therefore robot linear displacement becomes :

$$
\Delta s =
\frac{\Delta s_r + \Delta s_l}{2}
$$

Substituting we get,

$$
\Delta s_{measured} =
\Delta s_{true} +
rb
$$

The robot appears to travel more that what we had expected.

If robot has **unequal biases** then, 

$$
b_l
\neq
b_r
$$

then 

$$
\Delta \theta =
\frac{\Delta s_{r} -  \Delta s_{l}}{2d}
$$

where : 

$2d$ = Wheel Separation

The Robot develops a **false rotation**.

Even during perfectly straight motion, the estimated path curves.

### Why moving average cannot remove bias

Suppose measurements are 

$$ 
z_{measured} =
z_{true} +
n +
b
$$

where :

$ z_{true} $ = true value,

$ n $ = zero-mean noise,

$ b $ = constant bias.

A moving average gives, 

$$
\bar{z_{measured}} = 
z_{true} +
b +
\bar{n}
$$

Since :

$$
\bar{n} 
\rightarrow
0
$$

the result becomes :

$$
\bar{z_{measured}} =
z_{true} +
b
$$

Bias survives filtering. It cannot be removed. 

### Practical Interpretation - Why bias generally does not occur ?

For encoders, constant bias is physically realistic than scale mismatch.

Possible causes :
- software offset,
- incorrect count initialization,
- persistent rounding mistake,
- improperly compensated gearbox effect.

## Scale Mismatch Model

This is usually more realistic encoder imperfection.

The encoder correctly senses changes, but the conversion factor is wrong. 

The  wheel rotates by, 

$$
\Delta \theta
$$

but the estimator interprets it as, 

$$
\Delta \theta_{measured} =
(1 + \alpha) \Delta \theta_{true}
$$

where $\alpha$ is scale error.

### Encoder Velocity Model

Since,

$$
\omega =
\frac{\Delta \theta}{\Delta t}
$$

the measured wheel speed becomes :

$$
\omega_{measured} =
\omega_{true}
\times
\frac{(1+ \alpha)}{\Delta t}
$$

### Effect on Odometry

$$
\Delta s =
r \Delta \theta
$$

Suppose both wheels have **equal scale mismatch** then,


$$
\alpha_{l} =
\alpha_{r}
$$

Then,

Left Wheel :

$$
\Delta s_{l,measured} =
(1+ \alpha_{l})
\Delta s_{l,true}
$$

Right Wheel :

$$
\Delta s_{r,measured} =
(1+ \alpha_{r})
\Delta s_{r,true}
$$

Here, the robot is moving in a correct path but the scale is wrong so the output that we receive on our end is slightly incorrect than than the real distance travelled.

If the Robot wheels have **unequal scale mismatch** then,

$$
\alpha_{l}
\neq
\alpha_{r}
$$

Then,

Left Wheel :

$$
\Delta s_{l,measured} =
(1+ \alpha_{l})
\Delta s_{l,true}
$$

Right Wheel :

$$
\Delta s_{r,measured} =
(1+ \alpha_{r})
\Delta s_{r,true}
$$

Angular Change becomes,

$$
\Delta \psi =
\frac{\Delta s_{r} - \Delta s_{l}}{2d}
$$

where :

- $2d$ = Wheel separation

Straight line motion where even if $\Delta s_{r} = \Delta s_{l}$, the robot gradually drifts away.

### Practical Interpretation

Scale mismatch can arise from :
- Incorrect CPR assumption
- Incorrect Wheel radius
- Gear Ratio mismatch
- Wheel wear (wheelbase mismatch)

## General Encoder Imperfection Model 

$$
\Delta \theta_{measured} = 
(1 + \alpha) \Delta \theta_{true} +
b + 
n
$$

where :

- $\alpha$ = scale mismatch,
- $b$ = constant bias,
- $n$ = gaussian white noise.

## Moving Average Filtering Study

To investigate how a moving-average filter affects encoder-derived velocity measurements and the resulting wheel odometry estimate.

### Moving Average Filter

For a windows size N, the filtered velocity is :

$$
\omega_{f}[k] =
\frac{1}{N}
\sum_{i=0}^{N-1}
\omega[k - i] 
$$

where :
- $\omega[k]$ = raw encoder-derived angular velocity
- $\omega_{f}[k]$ = filtered angular velocity
- N = filter window size

The filter averages most recent N samples.

## Expected Failure Modes

Wheel odometry relies entirely on wheel motion measurements and the assumption that the robot model is correct. Any violation of these assumptions produces estimation error that accumulates over time.

---

### 1. Encoder Quantization Error

#### Cause

Finite CPR (Counts Per Revolution) limits encoder measurement resolution.

#### Effect

At low wheel speeds, encoder counts change infrequently, producing discrete jumps in measured velocity instead of a smooth signal.

#### Failure Signature

* Staircase-like velocity estimates.
* Poor low-speed velocity estimation.
* Increased odometry error during slow motion.
* Error severity increases as CPR decreases.

---

### 2. Measurement Noise

#### Cause

Random Gaussian noise added to encoder measurements.

#### Effect

Wheel velocity estimates fluctuate around the true value.

#### Failure Signature

* Noisy velocity plots.
* Small fluctuations in estimated pose.
* Position error grows gradually over time.
* Error growth is generally slower than systematic calibration errors.

---

### 3. Constant Bias

#### Cause

A persistent offset in measured wheel velocity or displacement.

#### Effect

The robot consistently overestimates or underestimates wheel motion.

#### Failure Signature

* Position error increases steadily over time.
* Error accumulates even during straight-line motion.
* The error remains after filtering.
* Drift direction remains consistent.

---

### 4. Wheel Radius Mismatch

#### Cause

The estimator assumes an incorrect wheel radius.

#### Effect

Measured wheel rotation is converted into the wrong travel distance.

#### Failure Signature

* Distance travelled is consistently overestimated or underestimated.
* Position error grows with distance travelled.
* Error accumulates even when no noise is present.
* Trajectory shape may remain similar while scale becomes incorrect.

---

### 5. Wheelbase Mismatch

#### Cause

The estimator assumes an incorrect wheel separation.

#### Effect

Robot angular velocity is reconstructed incorrectly.

#### Failure Signature

* Heading estimation becomes inaccurate.
* Turning trajectories become distorted.
* Curved paths show significant error growth.
* Straight-line motion may appear mostly unaffected.

---

### 6. Unequal Wheel Parameters

#### Cause

Left and right wheels have different effective radii or calibration errors.

#### Effect

The robot generates unintended rotation even when commanded to move straight.

#### Failure Signature

* Straight-line commands produce curved trajectories.
* Continuous heading drift.
* Persistent lateral position error.
* Error increases with travelled distance.

---

### 7. Filter-Induced Lag

#### Cause

Large moving-average filter window sizes.

#### Effect

Velocity estimates respond slowly to actual motion changes.

#### Failure Signature

* Delayed response during acceleration.
* Delayed response during braking.
* Reduced accuracy during stop-and-go motion.
* Smoother signals but worse transient behavior.

---

### 8. Accumulation of Integration Error

#### Cause

Wheel odometry estimates pose by continuously integrating measured wheel motion.

#### Effect

Small measurement errors accumulate and propagate into future state estimates.

#### Failure Signature

* Position error grows with travelled distance.
* Heading error produces increasing lateral deviation.
* Errors are not self-correcting.
* Long trajectories exhibit larger drift than short trajectories.

---

## Summary

Wheel odometry performs well when:

* Encoder resolution is sufficiently high.
* Measurement noise is low.
* Robot parameters are accurately calibrated.
* Motion is smooth and continuous.

Wheel odometry performs poorly when:

* CPR is low.
* Parameter mismatch exists.
* Bias is present.
* Long trajectories are executed without external correction.

The most important limitation of wheel odometry is cumulative drift. Since pose is obtained through integration of wheel measurements, even small errors eventually accumulate into significant position and heading estimation errors.

