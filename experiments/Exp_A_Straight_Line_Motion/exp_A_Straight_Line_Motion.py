from mobile_robot.models.truth_simulator import TruthSimulator
from mobile_robot.utils.logger import Logger
from mobile_robot.utils.plotter import Plotter
from mobile_robot.config.config_loader import load_config

# Experiment A Straight Line Motion

config = load_config("config/robot.yaml")
sim = TruthSimulator(config)
logger = Logger()
plotter = Plotter(logger)

for _ in range(1000):
    sim.step(10.0, 10.0)
    logger.log(
        time=sim.time,
        x=sim.x,
        y=sim.y,
        psi=sim.psi
    )

# SAVE LOGS
import os

path = os.path.join("logs", "Exp_A_Straight_Line_Motion", "A_log.csv")
logger.save_csv(path)

# SAVE PLOTS

plotter.plot_trajectory(
    save_path="plots/Exp_A_Straight_Line_Motion/A_trajectory.png",
    title="Experiment A Trajectory"
)

plotter.plot_time_series(
    save_path = "plots/Exp_A_Straight_Line_Motion/A_time_series.png",
    title ="Experiment A State vs Time"
)

plotter.plot_heading(
    save_path = "plots/Exp_A_Straight_Line_Motion/A_heading.png",
    title = "Experiment A Heading Visualization"
)
