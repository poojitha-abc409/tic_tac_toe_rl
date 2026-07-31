# 🎮 Tic-Tac-Toe Using Reinforcement Learning

## 📌 Project Overview

This project implements an intelligent Tic-Tac-Toe game using Reinforcement Learning.

The AI agent uses the Q-Learning algorithm to learn optimal gameplay strategies through repeated interactions with the Tic-Tac-Toe environment.

After training, the AI can play against a human player through a graphical user interface developed using Tkinter.

---

## 🎯 Objectives

The main objectives of this project are:

- To implement a Tic-Tac-Toe game environment.
- To develop a Reinforcement Learning agent.
- To implement the Q-Learning algorithm.
- To train the AI through repeated gameplay.
- To store the learned knowledge using a Q-table.
- To develop a graphical user interface.
- To allow a human player to compete against the trained AI.
- To test the functionality of the project using automated unit tests.

---

## 🧠 Reinforcement Learning Concept

The project follows the basic Reinforcement Learning process:

```text
Environment
     ↓
Observe Current State
     ↓
Choose Action
     ↓
Perform Action
     ↓
Receive Reward
     ↓
Update Q-Table
     ↓
Learn Better Actions
```

The AI learns by interacting with the Tic-Tac-Toe environment repeatedly.

---

## 🧩 Reinforcement Learning Components

### 1. Agent

The Q-Learning agent is the AI player.

It observes the current game state and chooses an action.

---

### 2. Environment

The environment represents the Tic-Tac-Toe game.

It manages:

- Game board
- Player moves
- Available actions
- Winning conditions
- Draw conditions

---

### 3. State

A state represents the current configuration of the Tic-Tac-Toe board.

For example:

```text
X | O | X
---------
  | O |
---------
  |   |
```

The board is represented internally as a string.

---

### 4. Action

An action represents selecting an empty position on the board.

The positions are:

```text
0 | 1 | 2
---------
3 | 4 | 5
---------
6 | 7 | 8
```

---

### 5. Reward

The AI receives rewards based on the game result.

| Result | Reward |
|---|---:|
| Win | +1 |
| Draw | +0.5 |
| Loss | -1 |

The AI uses these rewards to improve its future decisions.

---

## 🤖 Q-Learning

Q-Learning is a model-free Reinforcement Learning algorithm.

The Q-value represents how useful an action is for a particular state.

The Q-Learning update formula is:

```text
Q(s,a) ← Q(s,a) + α[
R + γ max Q(s',a') - Q(s,a)
]
```

Where:

- `Q(s,a)` = Current Q-value
- `α` = Learning rate
- `R` = Reward
- `γ` = Discount factor
- `s'` = Next state
- `a'` = Next action

The project uses:

```text
Learning Rate (α) = 0.1
Discount Factor (γ) = 0.9
Exploration Rate (ε) = 0.1
```

---

## 📁 Project Structure

```text
tic_tac_toe_rl/
│
├── src/
│   ├── __init__.py
│   ├── environment.py
│   ├── agent.py
│   ├── train.py
│   └── game.py
│
├── models/
│   └── q_table.pkl
│
├── tests/
│   └── test_rl.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

## 📄 File Descriptions

### `environment.py`

Contains the Tic-Tac-Toe environment.

It handles:

- Board initialization
- Player moves
- Available actions
- Winner detection
- Draw detection

---

### `agent.py`

Contains the Q-Learning agent.

It handles:

- Q-table creation
- Action selection
- Exploration
- Exploitation
- Q-value updates

---

### `train.py`

Trains the Q-Learning agent.

The AI plays 50,000 training episodes and learns from the rewards received during gameplay.

---

### `game.py`

Contains the Tkinter graphical user interface.

It allows the human player to play Tic-Tac-Toe against the trained AI.

---

### `main.py`

The main entry point of the application.

It loads the trained Q-table and starts the GUI.

---

### `test_rl.py`

Contains automated tests for:

- Board initialization
- Available actions
- Valid moves
- Invalid moves
- Winner detection
- Draw detection
- Q-Learning agent
- Action selection
- Q-table updates

---

### `q_table.pkl`

Stores the learned Q-values generated during AI training.

---

## ⚙️ Installation

Clone or download the project and open the project directory.

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

---

## 🧠 Train the AI

To train the Reinforcement Learning agent, run:

```bash
python -m src.train
```

The AI will train for 50,000 episodes.

After training, the Q-table is saved as:

```text
models/q_table.pkl
```

---

## 🧪 Run Tests

To run all automated tests:

```bash
python -m pytest
```

Expected result:

```text
9 passed
```

---

## 🎮 Run the Game

After training the AI, run:

```bash
python main.py
```

The Tic-Tac-Toe GUI will open.

The human player plays as:

```text
X
```

The AI plays as:

```text
O
```

The AI uses the learned Q-table to select its moves.

---

## 🔄 Complete Execution Flow

```text
Start Project
      ↓
Create Tic-Tac-Toe Environment
      ↓
Initialize Q-Learning Agent
      ↓
Train for 50,000 Episodes
      ↓
Update Q-Table
      ↓
Save q_table.pkl
      ↓
Load Trained Q-Table
      ↓
Launch Tkinter GUI
      ↓
Human Player vs AI
      ↓
Display Game Result
```

---

## 📊 Project Results

The AI was trained using:

```text
Training Episodes: 50,000
Learned States: 4,537
```

The trained Q-table was successfully saved to:

```text
models/q_table.pkl
```

The project successfully passed all automated tests:

```text
9 tests passed
```

---

## 🚀 Future Enhancements

The project can be improved by adding:

- Deep Q-Network (DQN)
- Minimax algorithm comparison
- Multiple difficulty levels
- AI vs AI gameplay
- Performance visualization
- Training reward graphs
- Win-rate analysis
- Web-based interface
- Human vs Human mode
- Self-play reinforcement learning

---

## 🛠️ Technologies Used

- Python
- Reinforcement Learning
- Q-Learning
- Tkinter
- Pytest
- Pickle

---

## 👩‍💻 Author

Developed as a Reinforcement Learning project demonstrating the application of Q-Learning in game-based AI.
---

## 📊 Results and Discussion

The Q-Learning agent was trained for 50,000 episodes.

During training, the agent was evaluated at regular checkpoints against a random-action opponent.

Each checkpoint used 1,000 evaluation games to measure the performance of the trained agent.

The evaluation metrics include:

- Win Rate
- Loss Rate
- Draw Rate

The final performance of the trained Q-Learning agent is represented using the following metrics:

| Metric | Result |
|---|---:|
| Training Episodes | 50,000 |
| Evaluation Games | 1,000 |
| AI Wins | Update with final result |
| AI Losses | Update with final result |
| Draws | Update with final result |
| Win Rate | Update with final result |
| Loss Rate | Update with final result |
| Draw Rate | Update with final result |

The learning curve demonstrates how the AI's performance changes as the number of training episodes increases.

The final evaluation results are visualized in:

```text
evaluation_results.png