import json
import matplotlib.pyplot as plt


RESULTS_PATH = "models/training_results.json"


# Load actual training results

with open(

    RESULTS_PATH,

    "r"

) as file:

    results = json.load(

        file

    )


# Extract data

episodes = [

    result["episodes"]

    for result in results

]


win_rates = [

    result["win_rate"]

    for result in results

]


# Create graph

plt.figure(

    figsize=(8, 5)

)


plt.plot(

    episodes,

    win_rates,

    marker="o"

)


plt.title(

    "Q-Learning Agent Learning Curve"

)


plt.xlabel(

    "Training Episodes"

)


plt.ylabel(

    "Win Rate (%)"

)


plt.grid(

    True

)


plt.tight_layout()


# Save graph

plt.savefig(

    "actual_learning_curve.png"

)


# Display graph

plt.show()