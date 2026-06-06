"""
Differential-drive robot kinematics.

Contains:
- Forward kinematics
- Inverse kinematics
- Pose propagation
- Angle wrapping
"""

import math

def forward_kinematics(a, d, omega_1, omega_2):
    """
    Calculate the linear and angular velocity of a differential drive robot.

    Parameters:
    wheel_radius (a) (float): Th    te radius of the wheels (in meters).
    half_wheel_separation (d) (float): The distance between from center to (in meters).
    left_wheel_angular_velocity (omega_1) (float): The angular velocity of the left wheel (in radians per second).
    right_wheel_angular_velocity (omega_2) (float): The angular velocity of the right wheel (in radians per second).

    Returns:
    tuple: A tuple containing the linear velocity (u) (in meters per second) and angular velocity (r) (in radians per second).
    """
    # Calculate linear velocity
    u = a * (omega_1 + omega_2) / 2.0
    
    # Calculate angular velocity
    r = a * (- omega_1 + omega_2) / (2.0 * d)
    
    return u, r

def inverse_kinematics(a, d , u, r):
    """
    Calculate the angular velocities of the left and right wheels of a differential drive robot.

    Parameters:
    wheel_radius (a) (float): The radius of the wheels (in meters).
    half_wheel_separation (d) (float): The distance between the two wheels (in meters).
    linear_velocity (u) (float): The linear velocity of the robot (in meters per second).
    angular_velocity (r) (float): The angular velocity of the robot (in radians per second).

    Returns:
    tuple: A tuple containing the angular velocity of the left wheel and the right wheel (in radians per second).
    """
    # Calculate angular velocity of left and right wheels
    omega_1 = (u - d * r) / a
    omega_2 = (u + d * r) / a

    return omega_1, omega_2

def wrap_angle(angle):
    """
    Wrap an angle to the range [-pi, pi].

    Parameters:
    angle (float): The angle to be wrapped (in radians).

    Returns:
    float: The wrapped angle (in radians).
    """
    while angle > math.pi:
        angle -= 2.0 * math.pi
    while angle < -math.pi:
        angle += 2.0 * math.pi
    return angle

def propagate_pose(x, y, psi, u, r, dt):
    """
    Propagate the pose of a differential drive robot given its current pose and velocities.

    Parameters:
    x (float): The current x-coordinate of the robot (in meters).
    y (float): The current y-coordinate of the robot (in meters).
    psi (float): The current orientation of the robot (in radians).
    linear_velocity (u) (float): The linear velocity of the robot (in meters per second).
    angular_velocity (r) (float): The angular velocity of the robot (in radians per second).
    dt (float): The time step for propagation (in seconds).

    Returns:
    tuple: A tuple containing the new x-coordinate, y-coordinate, and orientation of the robot.
    """

    # Update position
    new_x = x + u * math.cos(psi) * dt
    new_y = y + u * math.sin(psi) * dt

    # Update orientation
    new_psi = wrap_angle(psi + r * dt)
    
    return new_x, new_y, new_psi







