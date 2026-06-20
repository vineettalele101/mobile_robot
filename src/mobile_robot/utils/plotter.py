import numpy as np
import matplotlib.pyplot as plt
import os


class Plotter:

    def __init__(self, logger):
        self.logger = logger

    # Save Path
    def _prepare_save_path(self, save_path, default):
        # fallback path if none given
        if save_path is None:
            save_path = default

        # ONLY create folder if folder exists in path
        folder = os.path.dirname(save_path)

        # prevents '' error
        if folder:
            os.makedirs(folder, exist_ok=True)

        return save_path

    # 1. Trajectory Plot (x vs y)

    def plot_trajectory(self, save_path=None, title="Trajectory"):

        logger = self.logger
        records = logger.records

        if not records:
            raise ValueError("Logger contains no records.")
        
        plt.figure()

        x = [r["x"] for r in records]
        y = [r["y"] for r in records]

        plt.plot(x, y)
        plt.xlabel("X")
        plt.ylabel("Y")
        plt.title(title)
        plt.axis("equal")
        plt.grid(True)

        save_path = self._prepare_save_path(
            save_path,
            "plots/trajectory.png"
        )

        plt.savefig(save_path)
        plt.close()

 
    # 2. Time-series plots
    def plot_time_series(self,save_path=None,title="Time Series"):

        logger = self.logger
        records = logger.records

        if not records:
            raise ValueError("Logger contains no records.")
        
        plt.figure(figsize=(10,8))

        time = [r["time"] for r in records]
        x = [r["x"] for r in records]
        y = [r["y"] for r in records]
        psi = [r["psi"] for r in records]

        plt.subplot(3, 1, 1)
        plt.plot(time,x)
        plt.ylabel("X")
        plt.grid()

        plt.subplot(3, 1, 2)
        plt.plot(time,y)
        plt.ylabel("Y")
        plt.grid()

        plt.subplot(3, 1, 3)
        plt.plot(time,psi)
        plt.ylabel("Psi")
        plt.xlabel("Time")
        plt.grid()
        
        plt.suptitle(title)
        plt.tight_layout(rect=[0, 0, 1, 0.96])

        save_path = self._prepare_save_path(
            save_path,
            "plots/time_series.png"
        )

        plt.savefig(save_path)
        plt.close()

    # 3. Heading Visualization
    def plot_heading(self,save_path=None,title="Heading"):

        logger = self.logger
        records = logger.records

        if not records:
            raise ValueError("Logger contains no records.")

        plt.figure()

        x = np.array([r["x"] for r in records])
        y = np.array([r["y"] for r in records])
        psi = np.array([r["psi"] for r in records])

        step = max(1, len(records) // 20) # shows 20 heading arrows 

        plt.quiver(
            x[::step],
            y[::step],
            np.cos(psi[::step]),
            np.sin(psi[::step]),
            scale=20
            )

        plt.xlabel("X")
        plt.ylabel("Y")
        plt.title(title)
        plt.axis("equal")
        plt.grid()

        save_path = self._prepare_save_path(
            save_path,
            "plots/heading.png"
        )

        plt.savefig(save_path)
        plt.close()

    # 4. True vs Encoder derived Wheel Velocity
    
    # Base Code

    def plot_velocity_comparison(self,save_path=None,title="Wheel Velocity Comparison"):

        logger = self.logger
        records = logger.records

        if not records:
            raise ValueError("Logger contains no records.")
    

        time = [r["time"] for r in records]

        omega_l_true = [r["omega_l_true"] for r in records]
        omega_r_true = [r["omega_r_true"] for r in records]

        omega_l_est = [r["omega_l_est"] for r in records]
        omega_r_est = [r["omega_r_est"] for r in records]
        
        plt.figure(figsize=(10,8))

        # Left Wheel
        plt.subplot(2,1,1)

        N = 100

        plt.plot(time[:N], omega_l_true[:N], label="True")

        plt.step(
            time[:N],
            omega_l_est[:N],
            where="post",
            label="Estimated"
        )

        plt.ylabel("Angular Velocity (rad/s)")
        plt.xlabel("Time (s)")
        plt.title("Left Wheel")
        plt.grid(True)
        plt.legend()

        # Right Wheel
        plt.subplot(2,1,2)

        N = 100

        plt.plot(time[:N], omega_r_true[:N], label="True")

        plt.step(
            time[:N],
            omega_r_est[:N],
            where="post",
            label="Estimated"
        )

        plt.ylabel("Angular Velocity (rad/s)")
        plt.xlabel("Time (s)")
        plt.title("Right Wheel")
        plt.grid(True)
        plt.legend()

        plt.suptitle(title)

        plt.tight_layout(rect = [0,0,1,0.96])

        save_path = self._prepare_save_path(
            save_path,
            "plots/wheel_velocity_comparison.png"
        )

        plt.savefig(save_path)

        plt.close()
    

    # Code for Comparison of varying speeds wrt time.

    def plot_parameter_sweep(
        self,
        results,
        parameter_name,
        save_path=None,
        title="Parameter Sweep"
    ):

        fig, axes = plt.subplots(
            2,
            2,
            figsize=(12, 8),
            sharex=True,
            sharey=True
        )

        axes = axes.flatten()

        for ax, (value, records) in zip(axes, results.items()):

            time = [r["time"] for r in records]

            omega_true = [
                r["omega_l_true"]
                for r in records
            ]

            omega_est = [
                r["omega_l_est"]
                for r in records
            ]

            N = 100

            ax.plot(time[:N], omega_true[:N], label="True")

            ax.step(
                time[:N],
                omega_est[:N],
                where="post",
                label="Estimated"
            )

            ax.set_title(
                f"{parameter_name} = {value}"
            )

            ax.set_xlabel("Time (s)")
            ax.set_ylabel(
                "Angular Velocity (rad/s)"
            )

            ax.grid(True)
            ax.legend()

        fig.suptitle(title)

        plt.tight_layout(
            rect=[0, 0, 1, 0.96]
        )

        save_path = self._prepare_save_path(
            save_path,
            "plots/parameter_sweep.png"
        )

        plt.savefig(save_path)

        plt.close()


    # Code for varying CPR values and observing encoder quantization

    def plot_quantization_metrics(
        self,
        results,
        parameter_name,
        save_path=None,
        title="Quantization Metrics"
    ):

        cpr_values = sorted(results.keys())

        mean_velocity_errors = []
        final_position_errors = []

        for cpr in cpr_values:

            mean_velocity_errors.append(
                results[cpr]["mean_velocity_error"]
            )

            final_position_errors.append(
                results[cpr]["final_position_error"]
            )

        fig, axes = plt.subplots(
            1,
            2,
            figsize=(12, 5)
        )

        axes[0].plot(
            cpr_values,
            mean_velocity_errors,
            marker="o"
        )

        axes[0].set_title(
            "Mean Velocity Error"
        )

        axes[0].set_xlabel(
            parameter_name
        )

        axes[0].set_ylabel(
            "Mean |ω error| (rad/s)"
        )

        axes[0].grid(True)


        axes[1].plot(
            cpr_values,
            final_position_errors,
            marker="o"
        )

        axes[1].set_title(
            "Final Position Error"
        )

        axes[1].set_xlabel(
            parameter_name
        )

        axes[1].set_ylabel(
            "Position Error (m)"
        )

        axes[1].grid(True)


        fig.suptitle(title)

        plt.tight_layout(
            rect=[0, 0, 1, 0.95]
        )

        save_path = self._prepare_save_path(
            save_path,
            "plots/quantization_metrics.png"
        )

        plt.savefig(save_path)

        plt.close()
        
    

