import os
import pickle
import random
import json

from src.environment import TicTacToeEnvironment
from src.agent import QLearningAgent


MODEL_PATH = "models/q_table.pkl"
RESULTS_PATH = "models/training_results.json"


def evaluate_agent(agent, games=100):

    wins = 0
    losses = 0
    draws = 0

    # Disable exploration during evaluation

    old_epsilon = agent.epsilon

    agent.epsilon = 0

    for _ in range(games):

        env = TicTacToeEnvironment()

        while True:

            # =========================
            # AI TURN
            # =========================

            state = env.get_state()

            available_actions = (
                env.get_available_actions()
            )

            if not available_actions:

                draws += 1

                break

            action = agent.choose_action(

                state,

                available_actions

            )

            env.make_move(

                action,

                "X"

            )

            result = env.check_winner()

            if result is not None:

                if result == "X":

                    wins += 1

                elif result == "Draw":

                    draws += 1

                else:

                    losses += 1

                break


            # =========================
            # RANDOM OPPONENT
            # =========================

            opponent_actions = (
                env.get_available_actions()
            )

            if not opponent_actions:

                draws += 1

                break

            opponent_action = random.choice(

                opponent_actions

            )

            env.make_move(

                opponent_action,

                "O"

            )

            result = env.check_winner()

            if result is not None:

                if result == "O":

                    losses += 1

                elif result == "Draw":

                    draws += 1

                break


    # Restore epsilon

    agent.epsilon = old_epsilon

    win_rate = (

        wins
        / games
        * 100

    )

    return {

        "wins": wins,

        "losses": losses,

        "draws": draws,

        "win_rate": win_rate

    }


def train_agent(

    episodes=50000,

    checkpoint=5000

):

    print(

        "Starting AI training..."

    )

    print(

        "Total episodes:",

        episodes

    )

    print()


    agent = QLearningAgent(

        alpha=0.1,

        gamma=0.9,

        epsilon=0.1

    )


    training_results = []


    for episode in range(

        episodes

    ):

        env = TicTacToeEnvironment()


        while True:

            # =========================
            # AI TURN
            # =========================

            state = env.get_state()

            available_actions = (

                env.get_available_actions()

            )

            if not available_actions:

                break


            action = agent.choose_action(

                state,

                available_actions

            )


            env.make_move(

                action,

                "X"

            )


            result = env.check_winner()

            next_state = env.get_state()


            if result is not None:

                if result == "X":

                    reward = 1

                elif result == "Draw":

                    reward = 0.5

                else:

                    reward = -1


                agent.update(

                    state,

                    action,

                    reward,

                    next_state,

                    []

                )

                break


            # =========================
            # OPPONENT TURN
            # =========================

            opponent_actions = (

                env.get_available_actions()

            )


            if not opponent_actions:

                break


            opponent_action = random.choice(

                opponent_actions

            )


            env.make_move(

                opponent_action,

                "O"

            )


            result = env.check_winner()


            if result is not None:

                if result == "O":

                    reward = -1

                elif result == "Draw":

                    reward = 0.5

                else:

                    reward = 1


                agent.update(

                    state,

                    action,

                    reward,

                    env.get_state(),

                    []

                )

                break


            # Continue learning

            next_state = env.get_state()

            next_actions = (

                env.get_available_actions()

            )


            agent.update(

                state,

                action,

                0,

                next_state,

                next_actions

            )


        # =========================
        # CHECKPOINT
        # =========================

        if (

            episode + 1

        ) % checkpoint == 0:


            print(

                f"Completed "
                f"{episode + 1} "
                f"episodes"

            )


            evaluation = evaluate_agent(

                agent,

                games=1000

            )


            result = {

                "episodes":

                    episode + 1,

                "wins":

                    evaluation["wins"],

                "losses":

                    evaluation["losses"],

                "draws":

                    evaluation["draws"],

                "win_rate":

                    evaluation["win_rate"]

            }


            training_results.append(

                result

            )


            print(

                f"Win Rate: "
                f"{evaluation['win_rate']:.2f}%"

            )

            print()


    # =========================
    # SAVE MODEL
    # =========================

    os.makedirs(

        "models",

        exist_ok=True

    )


    with open(

        MODEL_PATH,

        "wb"

    ) as file:

        pickle.dump(

            agent.q_table,

            file

        )


    # =========================
    # SAVE RESULTS
    # =========================

    with open(

        RESULTS_PATH,

        "w"

    ) as file:

        json.dump(

            training_results,

            file,

            indent=4

        )


    print(

        "Training completed successfully!"

    )


    print(

        "Total learned states:",

        len(agent.q_table)

    )


    print(

        "Model saved at:",

        MODEL_PATH

    )


    print(

        "Training results saved at:",

        RESULTS_PATH

    )


    return agent


if __name__ == "__main__":

    train_agent()