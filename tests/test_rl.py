from src.environment import TicTacToeEnvironment
from src.agent import QLearningAgent


def test_board_reset():

    env = TicTacToeEnvironment()

    assert len(env.board) == 9

    assert env.board == [
        " ",
        " ",
        " ",
        " ",
        " ",
        " ",
        " ",
        " ",
        " "
    ]


def test_available_actions():

    env = TicTacToeEnvironment()

    actions = env.get_available_actions()

    assert len(actions) == 9

    assert actions == [
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        8
    ]


def test_valid_move():

    env = TicTacToeEnvironment()

    result = env.make_move(
        0,
        "X"
    )

    assert result is True

    assert env.board[0] == "X"


def test_invalid_move():

    env = TicTacToeEnvironment()

    env.make_move(
        0,
        "X"
    )

    result = env.make_move(
        0,
        "O"
    )

    assert result is False

    assert env.board[0] == "X"


def test_winner():

    env = TicTacToeEnvironment()

    env.board = [

        "X",
        "X",
        "X",

        " ",
        " ",
        " ",

        " ",
        " ",
        " "

    ]

    assert env.check_winner() == "X"


def test_draw():

    env = TicTacToeEnvironment()

    env.board = [

        "X",
        "O",
        "X",

        "X",
        "O",
        "O",

        "O",
        "X",
        "X"

    ]

    assert env.check_winner() == "Draw"


def test_q_learning_agent():

    agent = QLearningAgent()

    assert agent.alpha == 0.1

    assert agent.gamma == 0.9

    assert agent.epsilon == 0.1


def test_agent_choose_action():

    agent = QLearningAgent()

    state = "         "

    actions = [
        0,
        1,
        2,
        3,
        4,
        5,
        6,
        7,
        8
    ]

    action = agent.choose_action(
        state,
        actions
    )

    assert action in actions


def test_q_table_update():

    agent = QLearningAgent()

    agent.update(

        "state1",

        0,

        1,

        "state2",

        []

    )

    assert (
        agent.q_table
        ["state1"]
        [0]
        == 0.1
    )