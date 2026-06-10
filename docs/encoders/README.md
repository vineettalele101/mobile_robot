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

Encoders tell us **how much wheel motion actually occurred**.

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
- Encoder mounted on wheel shaft 
- Counts accumulated over time 



