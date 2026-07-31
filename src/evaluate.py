import pickle
import random

from src.environment import TicTacToeEnvironment
from src.agent import QLearningAgent


MODEL_PATH = "models/q_table.pkl"


def load_agent():

    agent = QLearningAgent()

    with open(
        MODEL_PATH,
        "rb"
    ) as file:

        agent.q_table = pickle.load(
            file
        )

    # Disable exploration
    # The AI uses learned knowledge only

    agent.epsilon = 0

    return agent


def play_game(agent):

    env = TicTacToeEnvironment()

    # Randomly select who starts

    current_player = random.choice(
        ["X", "O"]
    )

    while True:

        state = env.get_state()

        available_actions = (
            env.get_available_actions()
        )

        if not available_actions:

            return "Draw"

        # AI makes a move

        if current_player == "X":

            action = agent.choose_action(

                state,

                available_actions

            )

            env.make_move(

                action,

                "X"

            )

        # Random opponent makes a move

        else:

            action = random.choice(

                available_actions

            )

            env.make_move(

                action,

                "O"

            )

        # Check result

        result = env.check_winner()

        if result is not None:

            return result

        # Switch player

        if current_player == "X":

            current_player = "O"

        else:

            current_player = "X"


def evaluate_agent(
    games=1000
):

    agent = load_agent()

    wins = 0

    losses = 0

    draws = 0


    print(
        "Starting AI evaluation..."
    )

    print(
        "Total evaluation games:",
        games
    )

    print()


    for game in range(games):

        result = play_game(
            agent
        )

        if result == "X":

            wins += 1

        elif result == "O":

            losses += 1

        else:

            draws += 1


    win_rate = (

        wins
        / games
        * 100

    )


    loss_rate = (

        losses
        / games
        * 100

    )


    draw_rate = (

        draws
        / games
        * 100

    )


    print(
        "Evaluation completed!"
    )

    print()

    print(
        "Total Games:",
        games
    )

    print(
        "AI Wins:",
        wins
    )

    print(
        "AI Losses:",
        losses
    )

    print(
        "Draws:",
        draws
    )

    print()

    print(
        f"Win Rate: "
        f"{win_rate:.2f}%"
    )

    print(
        f"Loss Rate: "
        f"{loss_rate:.2f}%"
    )

    print(
        f"Draw Rate: "
        f"{draw_rate:.2f}%"
    )


if __name__ == "__main__":

    evaluate_agent(
        games=1000
    )