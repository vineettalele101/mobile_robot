# Robot Localization Lab

A beginner robotics project focused on building and understanding a 2-wheel differential drive robot model using Python.
This Lab is built for a very simple reason it asks a simple question 
> "How does a robot figure out where it is, and why does it so often get it wrong?"
Lab executes the core math and then implements it in Python trying to get the gist behind the real conceptual understanding before heading towards more advanced applications like ROS2, LIDAR, etc.

## Current Progress 

* Repository structure and `uv` environment setup completed
* Differential drive kinematics derived and documented
* Forward and inverse kinematics implemented
* Discrete-time pose propagation implemented
* Straight, circular arc, and in-place rotation motion validated
* Kinematics documentation added and GitHub markdown formatting cleaned
* Currently working on truth-state simulation and encoder modeling


## Project Structure 

```text
mobile_robot/
├── README.md
├── pyproject.toml
├── .gitignore
├── .python-version
├── uv.lock
├── src/
│   └── mobile_robot/
│       └── __init__.py
├── config/
│   └── robot.yaml
docs/
├── kinematics/
│   ├── README.md
│   ├── derivations.md
│   ├── notation.md
│   ├── references.md
│   └── images/
├── encoders/
│   └── README.md
├── imu/
│   └── README.md
├── experiments/
│   └── README.md
└── failure_analysis/
    └── README.md
├── experiments/
├── logs/
└── plots/
```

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

## High-Level System Architecture

## Running the Project

## Running Experiments

## Documentation Strcuture

## Configuration

## Logging and Outputs

## Future Work

## References

### Robotics

### Python Tools

## Project Status



    



