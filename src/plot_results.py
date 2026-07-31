import matplotlib.pyplot as plt


# Evaluation results

wins = 625
losses = 298
draws = 77


labels = [
    "AI Wins",
    "AI Losses",
    "Draws"
]


values = [
    wins,
    losses,
    draws
]


# Create bar chart

plt.figure(
    figsize=(8, 5)
)

plt.bar(
    labels,
    values
)

plt.title(
    "Tic-Tac-Toe Q-Learning AI Performance"
)

plt.xlabel(
    "Game Result"
)

plt.ylabel(
    "Number of Games"
)


# Add values above bars

for i, value in enumerate(values):

    plt.text(

        i,

        value + 10,

        str(value),

        ha="center"

    )


plt.tight_layout()


# Save graph

plt.savefig(

    "evaluation_results.png"

)


# Display graph

plt.show()