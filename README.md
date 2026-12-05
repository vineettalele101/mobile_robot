# Robot Localization Lab

A beginner robotics project focused on building and understanding a 2-wheel differential drive robot model using Python.
This Lab is built for a very simple reason it asks a simple question 
> "How does a robot figure out where it is, and why does it so often get it wrong?"

Lab executes the core math and then implements it in Python trying to get the gist behind the real conceptual understanding before heading towards more advanced applications like ROS2, LIDAR, etc.

## Project Objective

The objective of this project is to build a localization laboratory for a differential-drive mobile robot and study how robot pose can be estimated from motion models and sensor measurements. The project emphasizes mathematical understanding, reproducible experiments, and analysis of localization failure modes.

## Project Status 

### Implemented:
- Differential-drive robot model
- Forward kinematics
- Inverse kinematics
- Discrete-time pose propagation
- Truth-state simulation
- Wheel encoder model (counts, quantization, noise, bias, scale factors)
- Wheel odometry estimation
- Configuration-driven execution 
- Logging
- Plot generation
- Encoder quantization study (Experiment D)

### Planned:
- IMU model
- IMU dead reckoning
- Sensor noise and bias studies

---

## Repository Structure 

```text
mobile_robot/
├── src/                 # Core simulator implementation
│   └── mobile_robot/
│
├── config/              # Robot and simulation configuration
│   └── robot.yaml
│
├── docs/                # Technical documentation
│   ├── kinematics/
│   ├── encoders/
│   ├── imu/
│   ├── experiments/
│   └── failure_analysis/
│
├── experiments/         # Experiments performed  
├── logs/                # Experiment logs
├── plots/               # Generated plots
├── README.md
├── pyproject.toml
└── uv.lock
```

---

## Setup 

### Prerequisites

- Python 3.14
- Git
- uv

### Install Dependencies

1. #### Install VS-Code or similar source code editor
  - [vscode](https://code.visualstudio.com/download)
2. #### Install uv 
  - [uv](https://docs.astral.sh/uv/getting-started/installation/)
  - After installing follow the guide on the website
  - Use vscode for the above installation
3. #### Install python 
  - Python 3.14.4 is recommended and used throughout development.
  - `uv python install`
4. #### Completing the uv Setup
  - Create a Folder on your Desktop and name it as your project name.
  - Open this in your VSCode
   ##### Initialize the project using uv by the below command.
  - `uv init --package`
   ##### Once initialized you will be viewing 5 different directories or sorts in your vscode project folder.
  - | pyproject.toml | src | .gitignore | .python-version | README.md |
   ##### After initializing the project proceed with installing the other necessary dependencies.
  - `uv add numpy matplotlib pygame scipy pyyaml rich`
  - `uv sync` for getting the uv.lock file

5. #### Creating a Github repository (Remote)
  - Login using your email-id on [Github](https://github.com/login)
  - Create a new Github repository **without README.md file**
  - Once created let that webpage be so becuase you will see few codeblocks 
  - One of those Codeblocks *..or push an existing repository from the command line* is used in Git Setup
6. #### Installing Git
  - You can install git from here [Git](https://git-scm.com/install/)
  - While installing one step you need to remember is when *Adjusting the name of the initial branch in new repositories*
  - On this window you will have 2 options go with the **Override the default branch name for new repositories** - main
  - Once installed run the setup and you are ready to go.
7. #### Git Setup 
   ##### Check the git version 
  - `git --version`
   ##### Configuring Git 
  - `git config --global user.name "My Name"`
  - `git config --global user.email "someone@email.com"`
  - `git config --list` Check your name and email after configuring.
   ##### Initializing the Git *remote --> local*
  - **See to that you are doing this in right directory if not use cd to get in your directory or project folder and then proceed**
  - `git init`
  - `git remote add origin <-link->`
  - `git remote -v` *to verify remote*
  - `git branch` *to check branch*
  - `git add .`
  - `git commit -m "Initial Commit"`
  - `git branch -M main`
  - `git branch` *Now check your branch again*
  - `git push -u origin main` *Setting upstream so later on just go with `git push`
8. #### Creating the Github repository structure 
  - To create the directories within the Folder (*similarly for others*)
  - `mkdir -p config` 
  - `mkdir -p docs/kinematics` 
  - `touch docs/kinematics/README.md` 
9. #### Once the Github repository structure is finished we can proceed

---

## High-Level System Architecture
```
                    Motion Commands
                           │
                           ▼
                ┌──────────────────┐
                │ Truth Simulator  │
                └────────┬─────────┘
                         │
                  Ground Truth Pose
                         │
          ┌──────────────┼──────────────┐
          ▼                             ▼
 ┌────────────────┐           ┌────────────────┐
 │ Encoder Model  │           │   IMU Model    │
 └───────┬────────┘           └───────┬────────┘
         │                            │
         ▼                            ▼
 ┌────────────────┐          ┌─────────────────┐
 │ Wheel Odometry │          │ IMU Estimator   │
 └───────┬────────┘          └───────┬─────────┘
         │                           │
         └─────────────┬─────────────┘
                       ▼
             Logging & Visualization
                       │
                       ▼
                 Plots / Metrics
```

The project separates the robot's true state from estimated states.

- Truth Simulator generates the ideal robot motion.
- Sensor models convert truth into measurements.
- Estimators reconstruct pose from those measurements.
- Logger records all relevant data.
- Plotter visualizes trajectories and state evolution.

This separation allows controlled analysis of localization errors.

---

## Running Experiments
At the current stage of development, the simulator is executed through experiment scripts.

Experiments are configuration-driven 

Current experiments:

| Experiment | Description |
|------------|-------------|
| A | Straight-line motion |
| B | Constant-radius turn |
| C | In-place rotation |
| D | Low-speed encoder quantization study (varies CPR and wheel speed) |

To run the Experiment A :
```bash
uv run experiments/Exp_A_Straight_Line_Motion/exp_A_Straight_Line_Motion.py
```
To run the Experiment B :
```bash
uv run experiments/Exp_B_constant_radius_arc/exp_B_constant_radius_arc.py
```
To run the Experiment C :
```bash
uv run experiments/Exp_C_in_place_rotation/exp_C_in_place_rotation.py
```
To run the Experiment D (the three scripts in its folder):
```bash
uv run experiments/Exp_D_quantization_study/Exp_D_base.py
uv run experiments/Exp_D_quantization_study/Exp_D_var_velocities.py
uv run experiments/Exp_D_quantization_study/exp_D_var_cpr.py
```

Running an experiment will:

- Simulate robot motion
- Generate logs in `logs/`
- Generate plots in `plots/`
- Save results for later analysis

---

## Documentation Structure
### Kinematics
- Detailed Explanations for Kinematics are available in :
``` docs/kinematics ```
- For the summary of derived kinematics used in this project :
```docs/kinematics/README.md```
- For the detailed Derivation for the derived kinematic equations : 
```docs/kinematics/derivations.md```
- For the Notation (any symbols used in derivations) :
```docs/kinematics/notation.md```
- For the References used for derivations of the Kinematic equations
```docs/kinematics/references.md```

### Encoders
Documentation will be added during the wheel encoder implementation phase.

### IMU
Documentation will be added during the IMU implementation phase.

### Failure Analysis
Documentation will be added after estimator and sensor error studies are implemented.

### Experiments 
- All the important key pointers related to the experiments are present in : ```docs/experiments/README.md```
- It is kept in well readable format of

Phase 
- Purpose
- Experimental Methodology

Experiment 
- Objective
- Configuration
- Expected Outcome (Before Running)
- Actual Outcome (After Running)
- Plots produced
- Interpretation

---

## Configuration

Robot and simulation parameters are defined in :

```text
config/robot.yaml
```

Example parameters :
- Wheel radius
- Wheel separation
- Initial pose
- Simulation timestep
- Experiment duration
- Wheel commands

---

## Logging and Outputs

Current logger outputs:

- Timestamp
- x position
- y position
- Heading (ψ)

Future phases will additionally log:

- Encoder measurements
- IMU measurements
- Odometry estimates
- IMU-based estimates

Logs are stored in:

```text
logs/
```
Generated plots are stored in 

```text
plots/
```
Current plots include :
- Robot trajectory
- X position vs time
- Y position vs time
- Heading vs time

---

## Future Work

Planned localization components:

- Moving-average filtering
- IMU sensor model
- Gyroscope integration
- Accelerometer integration
- IMU dead reckoning
- Parameter mismatch studies
- Failure analysis experiments
- Structured 2D world
- Manual teleoperation

---

## References

### Robotics

Books -
- Roland Siegwart - Introduction to Autonomous Mobile Robots 
- Nikolaus Correll - Introduction To Autonomous Robots Mechanisms Sensors Actuators And Algorithms (2022, MIT Press) 
- Gregor Klancar - Wheeled Mobile Robotics From Fundamentals Towards Autonomous Systems

Courses -
- Prof. Santhakumar Mohan - Wheeled Mobile Robots Course by NPTEL-NOC IITM Youtube Channel 
  - [Youtube Playlist Link](https://www.youtube.com/playlist?list=PLyqSpQzTE6M9CXsZljkH_lCxRSiaXF566)
- Aleksandar Haber PhD Youtube Channel
  - [Youtube Channel Link](https://www.youtube.com/@aleksandarhaber)
  - [Website Link](https://aleksandarhaber.com/?s=Differential+Drive+)

### Python Tools
- NumPy
- Matplotlib
- PyYAML
- uv




    



