# Experiments 

# Phase 1 : Truth State Validation 

## Purpose

The purpose of these experiments is to validate the mathematical correctness of the differential-drive kinematic model and truth-state simulator before introducing sensor imperfections. Establishing a correct baseline is essential because any errors present in the ideal simulator would invalidate later studies involving encoder noise, IMU noise, bias, quantization, and model mismatch.

---
## Experimental Methdology 
Configuration:
```
    Simulation Time: 10 s
    Time Step (dt): 0.01 s

    Robot Parameters:
    - Wheel Radius (a): 0.05 m
    - Wheel Separation (2d): 0.20 m

    Initial Pose :
    - x : 0.0 m
    - y : 0.0 m
    - psi : 0.0 rad
```
Notation: 
```
Linear Velocity of Robot (u)
Angular Velocity of Robot (r)

```
Assumptions:
```
    - Perfect kinematics
    - No encoder model
    - No IMU model
    - No measurement noise
    - No parameter mismatch
    - Ground truth propagation only
```
---
## Experiment A : Straight Line Motion 

### Objective 
Validate that equal left and right wheel speeds produce straight-line motion. 

### Configuration 
    omega_1 = 10.0 rad/s  (Angular Velocity of the Left Wheel)
    omega_2 = 10.0 rad/s  (Angular Velocity of the Right Wheel)

### Expected Outcome (Before Running)

When both wheels rotate at identical angular velocities in same direction, the robot should generate zero angular velocity and move along a straight line.

Expected observations:

- Constant heading
- Linear increase in position
- No lateral motion
- No drift

### Actual Outcome (After Running)

Robot moved in Straight line with constant heading and no other deviation.

### Plots produced 

![Trajectory plot](../../plots/Exp_A_Straight_Line_Motion/A_trajectory.png)

![Time-Series plot](../../plots/Exp_A_Straight_Line_Motion/A_time_series.png)

![Heading plot](../../plots/Exp_A_Straight_Line_Motion/A_heading.png)

### Interpretation 

By using the Wheeled Forward Differential Kinematics Equations, 

$$
u = \frac{a}{2}(\omega_1+\omega_2)
$$

$$
r = \frac{a}{2d}(-\omega_1+\omega_2)
$$

We assume identical angular velcoties for left and right wheels.

$$
 \omega_1 = \omega_2 
$$

then : 

$$ 
r = 0 
$$

Which means there was no change in initial orientation, and so only $x_W$ and $y_W$ were the parameters which were changing.

## Experiment B : Constant radius Arc

### Objective
Validate turning behavior and heading propagation.

### Configuration 
    omega_1 = 5.0 rad/s   (Angular Velocity of the Left Wheel)
    omega_2 = 10.0 rad/s  (Angular Velocity of the Right Wheel)

### Expected Outcome (Before Running)

The robot should follow a circular arc because the wheel speeds are unequal.

Expected observations:

- Continuous heading change
- Curved trajectory
- Constant turning radius

### Actual Outcome (After Running)

Robot moved in a Circular Trajectory showing constant change in x,y and heading.

### Plots produced 

![Trajectory plot](../../plots/Exp_B_constant_radius_arc/B_trajectory.png)

![Time-Series plot](../../plots/Exp_B_constant_radius_arc/B_time_series.png)

![Heading plot](../../plots/Exp_B_constant_radius_arc/B_trajectory.png)

### Interpretation 
By using the Wheeled Forward Differential Kinematics Equations, 

$$
u = \frac{a}{2}(\omega_1+\omega_2)
$$

$$
r = \frac{a}{2d}(-\omega_1+\omega_2)
$$

$$
\omega_1 \neq  \omega_2 
$$

then : 

$$
u \neq 0
\qquad
and
\qquad
r \neq 0
$$

While for Circular Arc Motion (with Constant Radius) :

$$
u = constant
$$

$$
r = constant
$$

Which means that for getting a constant radius Circular Arc Motion,  Angular Velocities of both Wheels must be not equal to zero, resulting in both Linear Velocity about $x$ axis $u$ and Angular Velocity about $z$ axis of the robot are not equal to zero. 

For producing a constant radius Circular Arc Motion, Linear Velocity $u$ and Angular Velocity $r$ of the robot must be constant. 

## Experiment C : In Place Rotation

### Objective
Validate pure rotational motion.

### Configuration 
    omega_1 = 10.0 rad/s   (Angular Velocity of the Left Wheel)
    omega_2 = -10.0 rad/s  (Angular Velocity of the Right Wheel)

### Expected Outcome (Before Running)
Equal and opposite wheel speeds should generate rotation without translation.

- Position remains constant.
- Heading changes continuously

### Actual Outcome (After Running)

Robot did not move from its position it just rotated around itself.

### Plots produced

![Trajectory plot](../../plots/Exp_C_in_place_rotation/C_trajectory.png)

![Time-Series plot](../../plots/Exp_C_in_place_rotation/C_time_series.png)

![Heading plot](../../plots/Exp_C_in_place_rotation/C_heading.png)

### Interpratation 

By using the Wheeled Forward Differential Kinematics Equations, 

$$
u = \frac{a}{2}(\omega_1+\omega_2)
$$

$$
r = \frac{a}{2d}(-\omega_1+\omega_2)
$$

$$
\omega_1 = - \omega_2 
$$

then : 

$$
u = 0 
$$

Which means that there is no linear velocity, while only the orientation of the mobile robot is changing, concluding $x_W$ and $y_W$ are not changing for the mobile robot frame, while only $\psi_W$ is changing.

---
# Phase 2 : Wheel Encoder Localization

## Purpose

The purpose of these experiments is to see how well can a Wheel Encoder estimate the correct pose and trajectory as compared to the truth state pose. There will be a lot of factors like quantization, gaussian noise, bias, scale mismatch, wheel assymetry through parameter mismatch and even a filtering study will be done.

---

## Experiment Methodology 

Configuration :
```text


```

Notation :
```text


```

Assumptions :
```text


```

---

## Experiment D Low-speed encoder quantization study

### Objective 

To investigate how finite encoder resolution affects wheel velocity estimation at low wheel speeds and to study how the choice of sampling interval influences this behavior.

This experiment aims to expose the limitations introduced by encoder quantization, even when no measurement noise or bias is present.

### Configuration

### Expected Outcome (Before Running)

1. Wheel velocity estimates will become staircase-like at low speeds.
2. Lower wheel speeds will produce larger relative errors.
3. Short sampling intervals will worsen the problem.
4. Increasing the sampling interval will smooth velocity estimates, but responsiveness will decrease.
5. The robot's true motion remains smooth, while encoder-derived velocity appears discontinuous.


### Actual Outcome (After Running)



### Interpretation


## Experiment E: Encoder Noise and Filtering Study
To be completed.

## Experiment F: Wheel Radius Mismatch Study
To be completed.

## Experiment G: Wheelbase Mismatch Study
To be completed.

---

# Phase 3: IMU Localization

## Experiment H: Gyro Bias Study
To be completed.

## Experiment I: Accelerometer Bias Study
To be completed.

---

# Phase 4: Integrated Evaluation

### Experiment J: Manual Teleoperation Study
To be completed.