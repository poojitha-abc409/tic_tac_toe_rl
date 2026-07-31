import tkinter as tk

from src.environment import TicTacToeEnvironment
from src.agent import QLearningAgent


class TicTacToeGUI:

    def __init__(self, root, agent):

        self.root = root
        self.agent = agent

        # Create game environment
        self.env = TicTacToeEnvironment()

        # Window title
        self.root.title(
            "Tic-Tac-Toe - Reinforcement Learning"
        )

        # Set window size
        self.root.geometry(
            "450x550"
        )

        # Prevent resizing
        self.root.resizable(
            False,
            False
        )

        # Title
        self.title_label = tk.Label(

            root,

            text="Tic-Tac-Toe",

            font=(
                "Arial",
                24,
                "bold"
            )

        )

        self.title_label.pack(
            pady=15
        )

        # Status label
        self.status = tk.Label(

            root,

            text="Your Turn (X)",

            font=(
                "Arial",
                16
            )

        )

        self.status.pack(
            pady=10
        )

        # Game board frame
        self.frame = tk.Frame(
            root
        )

        self.frame.pack()

        # Store buttons
        self.board_buttons = []

        # Create 9 buttons
        for i in range(9):

            button = tk.Button(

                self.frame,

                text=" ",

                font=(
                    "Arial",
                    24,
                    "bold"
                ),

                width=5,

                height=2,

                command=lambda i=i:
                self.human_move(i)

            )

            button.grid(

                row=i // 3,

                column=i % 3,

                padx=2,

                pady=2

            )

            self.board_buttons.append(
                button
            )

        # Restart button
        self.restart_button = tk.Button(

            root,

            text="Restart Game",

            font=(
                "Arial",
                14
            ),

            command=self.restart

        )

        self.restart_button.pack(
            pady=20
        )


    def human_move(self, position):

        # Ignore move if position is occupied
        if self.env.board[position] != " ":

            return

        # Make human move
        self.env.make_move(
            position,
            "X"
        )

        # Display X
        self.board_buttons[
            position
        ].config(
            text="X"
        )

        # Check game result
        result = self.env.check_winner()

        if result is not None:

            self.end_game(
                result
            )

            return

        # Update status
        self.status.config(
            text="AI is thinking..."
        )

        # Wait 500 milliseconds
        self.root.after(
            500,
            self.ai_move
        )


    def ai_move(self):

        # Get current state
        state = self.env.get_state()

        # Get available actions
        available_actions = (
            self.env.get_available_actions()
        )

        # If no actions remain
        if not available_actions:

            return

        # Disable exploration
        # AI uses learned knowledge
        self.agent.epsilon = 0

        # Choose best action
        action = self.agent.choose_action(

            state,

            available_actions

        )

        # Make AI move
        self.env.make_move(

            action,

            "O"

        )

        # Display O
        self.board_buttons[
            action
        ].config(
            text="O"
        )

        # Check result
        result = self.env.check_winner()

        if result is not None:

            self.end_game(
                result
            )

        else:

            self.status.config(
                text="Your Turn (X)"
            )


    def end_game(self, result):

        if result == "X":

            message = "You Win! 🎉"

        elif result == "O":

            message = "AI Wins! 🤖"

        else:

            message = "It's a Draw! 🤝"

        # Display result
        self.status.config(
            text=message
        )

        # Disable board
        for button in self.board_buttons:

            button.config(
                state=tk.DISABLED
            )


    def restart(self):

        # Reset environment
        self.env.reset()

        # Clear board
        for button in self.board_buttons:

            button.config(

                text=" ",

                state=tk.NORMAL

            )

        # Reset status
        self.status.config(

            text="Your Turn (X)"

        )