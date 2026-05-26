# Differential Drive Kinematics 

**Wheeled Mobile Robot** - One of the most popular locomotion mechanism. As the name says it is a autonomous robot which can move and navigate on ground.

**Differential Wheel Drive** - 2 Independetly controlled wheels which share a common axis.

**Differential Drive Kinematics** - Analysis of Motion (without considering Forces or efforts) of a Differential Drive Wheeled Robot.

---

## Reference Frame - 

Have you ever thought about why do we need a Reference ? Won't it be fine without one ?
Yeah a Robot can move without a reference, surely it can rotate about itself, and can do lots of stuff. But *something is missing*,
If our Robot moves from a point A to point B (let's say in a straight line motion) How will we know how much distance it moved ? 
Towards the end of this we conclude that for a Robot to know its position, orientation and other factors (like Velocity,etc.) it needs to have a Reference. 
Without a Reference Frame, Robot can move (motion) but it won't be able to have (interpretable motion).
For stating a reference frame we need to state a Co-ordinate System, and here we are going with Cartesian Co-ordinate System.
In Cartesian Co-ordinate System, we have 3 mutually perpendicular axes (x,y,z), but as our motion is in plane we can go for only 2 axes (x,y).

When we get to the frames, we define two different reference frames one for the world (that will be fixed) and other for the mobile robot (can translate and orientate around ).

---

### World Frame - 
The world frame is the fixed global reference frame in which the robot position is observed.
Covention used :
- Positive X-axis is right
- Positive Y-axis is upward
- Positive Rotation is counterclockwise

The World Frame does not move with the robot.

---

### Robot Base Frame - 
The Robot Frame is attached to the center of the body.
Convention used :
- Positive X-axis points forward
- Positive Y-axis points toward the left side of the robot
- Positive Z-axis points upward

The Robot Frame moves together with the robot.

---

## Pose Representation - 
The Robot pose is represented as :
$$
X = 
\begin{bmatrix}
x_w	    \\
y_w       \\
\phi
\end{bmatrix}
$$

- $x_B$ - Position of Robot wrt the World Frame X-axis
- $y_B$ - Position of Robot wrt the World Frame Y-axis
- $\phi$ - Heading angle 














