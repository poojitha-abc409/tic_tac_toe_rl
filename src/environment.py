class TicTacToeEnvironment:

    def __init__(self):
        self.reset()

    def reset(self):
        self.board = [" "] * 9
        return self.get_state()

    def get_state(self):
        return "".join(self.board)

    def get_available_actions(self):
        return [
            i for i in range(9)
            if self.board[i] == " "
        ]

    def make_move(self, action, player):

        if action not in self.get_available_actions():
            return False

        self.board[action] = player
        return True

    def check_winner(self):

        winning_combinations = [
            (0, 1, 2),
            (3, 4, 5),
            (6, 7, 8),
            (0, 3, 6),
            (1, 4, 7),
            (2, 5, 8),
            (0, 4, 8),
            (2, 4, 6)
        ]

        for a, b, c in winning_combinations:

            if (
                self.board[a] != " "
                and self.board[a] == self.board[b]
                and self.board[b] == self.board[c]
            ):
                return self.board[a]

        if " " not in self.board:
            return "Draw"

        return None

    def is_game_over(self):
        return self.check_winner() is not None