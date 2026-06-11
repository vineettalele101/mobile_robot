"""
Differential-drive robot kinematics.

Contains:
- Forward kinematics
- Inverse kinematics
- Pose propagation
- Angle wrapping
"""

import math

def forward_kinematics(r, d, omega_l, omega_r):
    """
    Calculate the linear and angular velocity of a differential drive robot.

    Parameters:
    wheel_radius (a) (float): The radius of the wheels (in meters).
    half_wheel_separation (d) (float): The distance between from center to (in meters).
    left_wheel_angular_velocity (omega_l) (float): The angular velocity of the left wheel (in radians per second).
    right_wheel_angular_velocity (omega_r) (float): The angular velocity of the right wheel (in radians per second).

    Returns:
    tuple: A tuple containing the linear velocity (u) (in meters per second) and angular velocity (r) (in radians per second).
    """
    # Calculate linear velocity
    u = r * (omega_l + omega_r) / 2.0
    
    # Calculate angular velocity
    omega = r * (- omega_l + omega_r) / (2.0 * d)
    
    return u, omega

def inverse_kinematics(r, d , u, omega):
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
    omega_l = (u - d * omega) / r
    omega_r = (u + d * omega) / r

    return omega_l, omega_r

def wrap_angle(angle):
    """
    Wrap an angle to the range [-pi, pi].

    Why are we wrapping angles?

    Angles are periodic, meaning that multiple numerical values can
    represent the same physical orientation. For example:

        0 rad      = 2π rad = 4π rad
        π/2 rad    = 5π/2 rad
        -π/3 rad   = 17π/3 rad

    Although these values are mathematically different, they correspond
    to the same robot heading.

    During repeated pose propagation, heading is continuously updated by

        ψ_new = ψ_old + ωΔt

    which can cause the heading value to grow without bound
    (0, 2π, 4π, 6π, ...).

    Wrapping keeps the heading within the standard interval [-π, π].
    This provides a unique and consistent representation of orientation,
    making angle comparisons, error calculations, plotting, and control
    algorithms easier and less error-prone.

    For example:

        17π/3 → -π/3

    because both represent the same physical orientation, but -π/3 lies
    inside the chosen range.

    Parameters:
        angle (float): Angle in radians.

    Returns:
        float: Equivalent angle wrapped to [-π, π].
    """
    
    while angle > math.pi:
        angle -= 2.0 * math.pi
    while angle < -math.pi:
        angle += 2.0 * math.pi

    return angle

def propagate_pose(x, y, psi, u, omega, dt):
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
    new_psi = wrap_angle(psi + omega * dt)
    
    return new_x, new_y, new_psi







