# Code with Comparison for varying cpr and constant omega and dt value.

from mobile_robot.models.truth_simulator import TruthSimulator
from mobile_robot.utils.logger import Logger
from mobile_robot.utils.plotter import Plotter
from mobile_robot.config.config_loader import load_config

from mobile_robot.sensors.encoder import WheelEncoder
from mobile_robot.estimation.odometry import WheelOdometry

import os
import math
import copy

# ======================================================
# Experiment D : Effect of CPR on Quantization
# ======================================================


base_config = load_config("config/robot.yaml")


# CPR values to investigate
cpr_values = [90.0, 180.0, 360.0, 720.0, 1440.0]

# Store results for plotting
results = {}

for cpr in cpr_values :

    print(f"Running experiment for CPR = {cpr}")

    config = copy.deepcopy(base_config)
    config["encoders"]["cpr"] = cpr

    dt = config["simulation"]["dt"]

    truth = TruthSimulator(config)
    encoder = WheelEncoder(config)
    odometry = WheelOdometry(config)

    logger = Logger()

    omega_l = 0.2
    omega_r = 0.2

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

        omega_l_error = omega_l_est - omega_l
        omega_r_error = omega_r_est - omega_r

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

            omega_l_error = omega_l_error,
            omega_r_error = omega_r_error,

            position_error=position_error,
            heading_error=heading_error,

            time=truth.time,
        )

    final_position_error = logger.records[-1]["position_error"]

    mean_velocity_error = (
        sum(
            abs(record["omega_l_error"])
            for record in logger.records
        )
        / len(logger.records)
    )

    path = os.path.join(
        "logs",
        f"D_log_cpr_{cpr:.2f}.csv"
    )

    logger.save_csv(path)


    results[cpr] = {
    "records": logger.records,
    "final_position_error": final_position_error,
    "mean_velocity_error": mean_velocity_error,
    }


plotter = Plotter(None)

plotter.plot_quantization_metrics(
    results=results,
    parameter_name="CPR",
    save_path=(
        "plots/"
        "Exp_D_cpr_metrics.png"
    ),
    title=(
        "Experiment D:\n"
        "Effect of CPR on "
        "Quantization Metrics"
    )
)