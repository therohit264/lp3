"""Find the minimum of y = (x + 3)^2 using gradient descent.
Matches the explicit SPPU assignment: start from x = 2.
Required packages: numpy, matplotlib.
"""

import numpy as np
import matplotlib.pyplot as plt


def function(x):
    return (x + 3) ** 2


def derivative(x):
    return 2 * (x + 3)


def gradient_descent(starting_point, learning_rate, precision, max_iterations):
    x = float(starting_point)
    previous_step_size = float("inf")
    iteration = 0

    while previous_step_size > precision and iteration < max_iterations:
        previous_x = x
        x = x - learning_rate * derivative(previous_x)
        previous_step_size = abs(x - previous_x)
        iteration += 1
        print(f"Iteration {iteration}: x = {x:.8f}, y = {function(x):.8f}")

    return x, iteration, previous_step_size


def main():
    starting_point = 2.0
    learning_rate = 0.01
    precision = 0.000001
    max_iterations = 10000

    minimum_x, iterations, final_step = gradient_descent(
        starting_point, learning_rate, precision, max_iterations
    )

    print("\nLocal minimum:")
    print(f"x = {minimum_x:.6f}")
    print(f"y = {function(minimum_x):.8f}")
    print("Iterations:", iterations)
    print("Final step size:", final_step)

    x_values = np.linspace(-5, 4, 200)
    y_values = function(x_values)
    plt.plot(x_values, y_values, label="y = (x + 3)^2")
    plt.scatter(minimum_x, function(minimum_x), color="red", label="Calculated minimum")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.title("Gradient Descent for y = (x + 3)^2")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
