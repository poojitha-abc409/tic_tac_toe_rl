import random


class QLearningAgent:

    def __init__(
        self,
        alpha=0.1,
        gamma=0.9,
        epsilon=0.1
    ):

        # Q-table stores the learned values
        self.q_table = {}

        # Learning rate
        self.alpha = alpha

        # Discount factor
        self.gamma = gamma

        # Exploration rate
        self.epsilon = epsilon


    def get_q_value(
        self,
        state,
        action
    ):

        # Create state if it does not exist
        if state not in self.q_table:
            self.q_table[state] = {}

        # Create action if it does not exist
        if action not in self.q_table[state]:
            self.q_table[state][action] = 0.0

        return self.q_table[state][action]


    def choose_action(
        self,
        state,
        available_actions
    ):

        # If there are no available actions
        if not available_actions:
            return None

        # Exploration
        if random.random() < self.epsilon:

            return random.choice(
                available_actions
            )


        # Exploitation

        q_values = [

            self.get_q_value(
                state,
                action
            )

            for action in available_actions

        ]

        # Find maximum Q-value
        max_q = max(q_values)


        # Find all actions with maximum Q-value

        best_actions = [

            action

            for action, q_value
            in zip(
                available_actions,
                q_values
            )

            if q_value == max_q

        ]


        # Randomly choose among best actions
        return random.choice(
            best_actions
        )


    def update(
        self,
        state,
        action,
        reward,
        next_state,
        next_actions
    ):

        # Get current Q-value

        current_q = self.get_q_value(
            state,
            action
        )


        # Calculate maximum future Q-value

        if next_actions:

            max_next_q = max(

                self.get_q_value(
                    next_state,
                    next_action
                )

                for next_action
                in next_actions

            )

        else:

            max_next_q = 0


        # Q-Learning formula

        new_q = (

            current_q

            + self.alpha
            * (
                reward
                + self.gamma
                * max_next_q
                - current_q
            )

        )


        # Update Q-table

        self.q_table[state][action] = new_q