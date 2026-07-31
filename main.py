import os
import pickle
import tkinter as tk

from src.agent import QLearningAgent
from src.train import train_agent, MODEL_PATH
from src.game import TicTacToeGUI


def load_trained_agent():

    # Check if trained model exists

    if not os.path.exists(MODEL_PATH):

        print(
            "Trained model not found."
        )

        print(
            "Starting AI training..."
        )

        # Train the AI
        train_agent(
            episodes=50000
        )


    # Create a new Q-Learning agent

    agent = QLearningAgent()


    # Load saved Q-table

    with open(

        MODEL_PATH,

        "rb"

    ) as file:

        agent.q_table = pickle.load(
            file
        )


    print(
        "Trained Q-table loaded successfully!"
    )

    print(
        "Learned states:",
        len(agent.q_table)
    )


    return agent


def main():

    # Load trained AI

    agent = load_trained_agent()


    # Create Tkinter window

    root = tk.Tk()


    # Create Tic-Tac-Toe GUI

    TicTacToeGUI(

        root,

        agent

    )


    # Start GUI

    root.mainloop()


if __name__ == "__main__":

    main()