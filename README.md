# Flappy Bird AI Agent using Deep Q-Learning (DQN)

An AI-powered Flappy Bird agent developed using **Deep Reinforcement Learning** and **Deep Q-Networks (DQN)**. The agent learns to play Flappy Bird through repeated interactions with the game environment, using rewards and experience replay to improve its decision-making.

## Project Overview

This project implements a Deep Q-Network (DQN) agent that learns to play Flappy Bird autonomously.

The agent interacts with the Flappy Bird environment, observes the game state, selects actions (flap or do nothing), and receives rewards based on its performance. Over multiple training episodes, it learns a policy to maximize cumulative rewards and survive longer.

The project also includes a manual gameplay mode that allows users to control the bird using keyboard inputs.

## Features

- **Deep Q-Learning:** Implements a DQN-based reinforcement learning agent.
- **Experience Replay:** Stores and samples past experiences to improve training stability.
- **Target Network:** Uses a separate target network for more stable Q-value estimation.
- **Epsilon-Greedy Strategy:** Balances exploration and exploitation during training.
- **Configurable Hyperparameters:** Manages training settings through a YAML configuration file.
- **Manual Gameplay:** Allows users to play using the SPACE key.
- **GPU Support:** Automatically detects available CUDA, Apple MPS, or CPU devices.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| PyTorch | Deep learning and neural networks |
| Gymnasium | Reinforcement learning environment interface |
| Flappy Bird Gymnasium | Flappy Bird simulation environment |
| Pygame | Game rendering and keyboard controls |
| NumPy | Numerical operations |
| PyYAML | Hyperparameter configuration |

## Project Structure

```text
Flappy_Bird_RL/
│
├── agent.py               # DQN agent and training/testing logic
├── dqn.py                 # Deep Q-Network architecture
├── experience_replay.py   # Experience replay memory
├── game_flappy_bird.py    # Manual Flappy Bird gameplay
├── parameters.yaml        # Hyperparameter configuration
├── requirements.txt       # Python dependencies
├── .gitignore             # Files excluded from Git
└── README.md              # Project documentation
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Aayushi131005/Flappy_Bird_RL.git
cd Flappy_Bird_RL
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## How to Run

### 1. Manual Gameplay

Run the following command to play Flappy Bird manually:

```bash
python game_flappy_bird.py
```

**Controls:**

- `SPACE` – Make the bird flap.
- `ESC` – Exit the game.
- Close the game window to quit.

### 2. Train the AI Agent

Start training the DQN agent:

```bash
python agent.py flappybirdv0 --train
```

During training, the agent:

1. Observes the current game state.
2. Selects an action using the epsilon-greedy strategy.
3. Receives a reward from the environment.
4. Stores the experience in replay memory.
5. Samples batches of experiences to train the neural network.
6. Updates the target network periodically.

Training continues across episodes until manually stopped.

The best-performing model is saved in the `runs/` directory.

### 3. Test the Trained Agent

After training, run:

```bash
python agent.py flappybirdv0
```

The trained model is loaded and the agent plays automatically in the rendered game environment.

## DQN Architecture

The Deep Q-Network uses a fully connected neural network to estimate Q-values for available actions.

**Network architecture:**

```text
       Input Layer
    (Game State Features)
             |
             v
      Fully Connected
       Hidden Layer
       (256 Neurons)
             |
             v
          ReLU
        Activation
             |
             v
      Output Layer
       (2 Neurons)
             |
             v
       Q-Values for
     Available Actions
```

The two output values represent the estimated Q-values for:

- Action 0: Do nothing.
- Action 1: Flap.

The agent selects the action with the highest estimated Q-value during exploitation.

## Hyperparameters

Training parameters are configured in `parameters.yaml`.

| Hyperparameter | Value | Description |
|---|---:|---|
| Learning Rate (alpha) | 0.001 | Controls the model's learning rate |
| Discount Factor (gamma) | 0.99 | Determines the importance of future rewards |
| Initial Epsilon | 1.0 | Initial exploration probability |
| Minimum Epsilon | 0.05 | Minimum exploration probability |
| Epsilon Decay | 0.9995 | Exploration decay rate |
| Replay Memory Size | 100000 | Maximum stored experiences |
| Batch Size | 32 | Experiences sampled per update |
| Network Sync Rate | 10 | Steps between target network updates |

## Future Improvements

- Implement Double DQN to reduce Q-value overestimation.
- Introduce Dueling DQN architecture.
- Improve training performance through hyperparameter tuning.
- Add reward and training performance visualizations.
- Record gameplay demonstrations of the trained agent.

## Learning Outcomes

Through this project, I explored and implemented:

- Reinforcement Learning fundamentals.
- Deep Q-Networks and Q-value estimation.
- Experience Replay and Target Networks.
- Exploration vs. Exploitation.
- Neural network implementation using PyTorch.
- Interaction with Gymnasium environments.

## Author

**Aayushi Gupta**

GitHub: [@Aayushi131005](https://github.com/Aayushi131005)

---

⭐ If you find this project interesting, consider giving the repository a star!