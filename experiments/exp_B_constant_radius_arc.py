from mobile_robot.truth_simulator import TruthSimulator
from mobile_robot.logger import Logger
from mobile_robot.plotter import Plotter
from mobile_robot.config_loader import load_config
# Experiment A Straight Line Motion

config = load_config("config/robot.yaml")
sim = TruthSimulator(config)
logger = Logger()
plotter = Plotter(logger)

for _ in range(1000):
    sim.step(5.0, 10.0)
    logger.log(
        sim.time,
        sim.x,
        sim.y,
        sim.psi
    )

# SAVE LOGS
import os

path = os.path.join("logs", "B_log.csv")
logger.save_csv(path)

# SAVE PLOTS

plotter.plot_trajectory(
    save_path="plots/B_trajectory.png",
    title="Experiment B Trajectory"
)

plotter.plot_time_series(
    save_path = "plots/B_time_series.png",
    title ="Experiment B State vs Time"
)

plotter.plot_heading(
    save_path = "plots/B_heading.png",
    title = "Experiment B Heading Visualization"
)
