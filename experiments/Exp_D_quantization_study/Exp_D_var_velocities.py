# Code with Comparison for varying speeds and constant CPR and dt value.

from mobile_robot.models.truth_simulator import TruthSimulator
from mobile_robot.utils.logger import Logger
from mobile_robot.utils.plotter import Plotter
from mobile_robot.config.config_loader import load_config

from mobile_robot.sensors.encoder import WheelEncoder
from mobile_robot.estimation.odometry import WheelOdometry

import os
import math

# ======================================================
# Experiment D : Effect of Wheel Speed on Quantization
# ======================================================


config = load_config("config/robot.yaml")

dt = config["simulation"]["dt"]

# Speeds to investigate
speeds = [0.2, 0.5, 1.0, 2.0]

# Store results for plotting
results = {}

for omega in speeds:

    print(f"Running experiment for ω = {omega} rad/s")

    truth = TruthSimulator(config)
    encoder = WheelEncoder(config)
    odometry = WheelOdometry(config)

    logger = Logger()

    omega_l = omega
    omega_r = omega

    for i in range(1000):

        truth.step(omega_l, omega_r)

        x_true, y_true, psi_true = (
            truth.x,
            truth.y,
            truth.psi
        )


        left_counts = encoder.get_encoder_measurement(
            truth.left_angle
        )

        right_counts = encoder.get_encoder_measurement(
            truth.right_angle
        )

        omega_l_est = encoder.estimate_angular_velocity(
            left_counts,
            odometry.previous_left_counts,
            dt
        )

        omega_r_est = encoder.estimate_angular_velocity(
            right_counts,
            odometry.previous_right_counts,
            dt
        )

        odometry.step(
            left_counts,
            right_counts
        )

        x_est = odometry.x
        y_est = odometry.y
        psi_est = odometry.psi

        position_error = math.sqrt(
            (x_true - x_est) ** 2 +
            (y_true - y_est) ** 2
        )

        heading_error = abs(
            psi_true - psi_est
        )

        logger.log(
            step=i,

            left_counts=left_counts,
            right_counts=right_counts,

            omega_l_true=omega_l,
            omega_r_true=omega_r,

            omega_l_est=omega_l_est,
            omega_r_est=omega_r_est,

            position_error=position_error,
            heading_error=heading_error,

            time=truth.time,
        )

    path = os.path.join(
        "logs",
        f"D_log_speed_{omega:.2f}.csv"
    )

    logger.save_csv(path)


    results[omega] = logger.records


plotter = Plotter(None)

plotter.plot_parameter_sweep(
    results=results,
    parameter_name="ω (rad/s)",
    save_path=(
        "plots/"
        "Exp_D_speed_comparison.png"
    ),
    title=(
        "Experiment D:\n"
        "Effect of Wheel Speed "
        "on Encoder Quantization"
    )
)