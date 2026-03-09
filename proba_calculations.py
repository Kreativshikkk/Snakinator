import math
import matplotlib.pyplot as plt
import numpy as np


def get_divisors(n: int) -> list[int]:
    output = []
    for i in range(1, math.ceil(math.sqrt(n)) + 1):
        if n % i == 0:
            output.append(i)
            output.append(n // i)
    return output


def calculate_distribution_of_rectangle_side():
    s_max = 10 ** 6
    a_probas = [0.] * (10 ** 6 + 1)

    for s_val in range(1, s_max + 1):
        divisors = get_divisors(s_val)
        divisors_len = len(divisors)
        for number in divisors:
            a_probas[number] += 1 / divisors_len

    a_probas = [i / s_max for i in a_probas]

    x_np = np.arange(1, s_max + 1)
    y_np = np.array(a_probas[1:])

    x_log = np.log(x_np)
    y_log = np.log(np.array(y_np))

    slope, intercept = np.polyfit(x_log, y_log, deg=1)

    alpha = -slope
    C = np.exp(intercept)

    print("slope =", slope)
    print("intercept =", intercept)
    print("alpha =", alpha)
    print("C =", C)

    y_pred = C * x_np ** (-alpha)

    mean = np.sum(x_np * y_np)
    var = np.sum((x_np - mean) ** 2 * y_np)
    print("E[A] =", mean)
    print("Var[A] =", var)
    print("Std[A] =", np.sqrt(var))

    cdf = np.cumsum(y_np)

    q50 = np.searchsorted(cdf, 0.50)
    q75 = np.searchsorted(cdf, 0.75)
    q90 = np.searchsorted(cdf, 0.90)
    q95 = np.searchsorted(cdf, 0.95)
    q99 = np.searchsorted(cdf, 0.99)

    print("q50 =", q50)
    print("q75 =", q75)
    print("q90 =", q90)
    print("q95 =", q95)
    print("q99 =", q99)

    plt.figure(figsize=(12, 6))
    plt.plot(range(1, s_max + 1), y_np, linewidth=1, label="real")
    plt.plot(x_np, y_pred, label=f"fit: {C:.3e} * x^(-{alpha:.3f})", linewidth=2)
    plt.xscale("log")
    plt.yscale("log")
    plt.xlabel("a")
    plt.ylabel("P(A = a)")
    plt.title("Distribution of A")
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.show()


def calculate_proba_square(ratio: int = 20, s_max: int = 10**6):
    proba_almost_square = 0.
    for s_val in range(1, s_max + 1):
        divisors = get_divisors(s_val)
        divisors_len = len(divisors)
        for number in divisors:
            if 1 / ratio <= number ** 2 / s_val <= ratio:
                proba_almost_square += 1 / divisors_len

    print(proba_almost_square / s_max)


if __name__ == "__main__":
    calculate_distribution_of_rectangle_side()
    calculate_proba_square()
