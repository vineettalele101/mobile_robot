from mobile_robot.models.truth_simulator import TruthSimulator
from mobile_robot.utils.logger import Logger
from mobile_robot.utils.plotter import Plotter
from mobile_robot.config.config_loader import load_config

from mobile_robot.sensors.encoder import WheelEncoder
from mobile_robot.estimation.odometry import WheelOdometry

import os
import math

# Experiment D Low Speed Encoder Quantization Study

config = load_config("config/robot.yaml")

truth    = TruthSimulator(config)
encoder = WheelEncoder(config)
odometry = WheelOdometry(config)

logger = Logger()
plotter = Plotter(logger)

dt = config["simulation"]["dt"]

truth_states = []
est_states = []
errors = []

omega_l = 0.2
omega_r = 0.2 

for i in range(1000) :
    # ======================================================
    # 1. TRUTH SIMULATION (REAL WORLD)
    # ======================================================

    truth.step(omega_l,omega_r)

    x_true, y_true, psi_true = truth.x, truth.y, truth.psi

    # ======================================================
    # 2. SENSOR MODEL (ENCODER WITH QUANTIZATION ONLY)
    # ======================================================

    left_counts = encoder.get_encoder_measurement(truth.left_angle)
    right_counts = encoder.get_encoder_measurement(truth.right_angle)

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

    odometry.step(left_counts, right_counts)

    x_est = odometry.x
    y_est = odometry.y
    psi_est = odometry.psi

    position_error = math.sqrt(
    (x_true - x_est) ** 2 +
    (y_true - y_est) ** 2
    )

    heading_error = abs(psi_true - psi_est)

    truth_states.append((x_true, y_true, psi_true))
    est_states.append((x_est, y_est, psi_est))

    errors.append((position_error, heading_error))

    logger.log(
    step = i,
    
    #truth_x=x_true,
    #truth_y=y_true,
    #truth_psi=psi_true,

    #est_x=x_est,
    #est_y=y_est,
    #est_psi=psi_est,
    
    left_counts=left_counts,
    right_counts=right_counts,

    omega_l_true = omega_l,
    omega_r_true = omega_r,

    omega_l_est = omega_l_est,
    omega_r_est = omega_r_est,

    #position_error=position_error,
    #heading_error=heading_error,

    time=truth.time,
    )


path = os.path.join("logs", "D_log.csv")
logger.save_csv(path)


plotter.plot_velocity_comparison(
    save_path = "plots/Exp_D_velocity_comparison.png" ,
    title = "Experiment D : Low Speed Quantization"
)