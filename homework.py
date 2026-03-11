from scipy.integrate import solve_bvp
import numpy as np
import matplotlib.pyplot as plt

"""
equation is
epsilon y'' - 2 (x**2 + 1) y' + 1 = 0
y(0) = y(1) = 0

rewrite as
y1' = y2
y2' = ( 2 * (x**2 + 1) * y2 - 1 ) / epsilon
y1(0) = y1(1) = 0
"""


# the right-hand side
def fun(x, y, eps):
    return np.vstack((y[1], (2 * (x**2 + 1) * y[1] - 1) / eps))


# residual of BC
def bc(ya, yb):
    return np.array((ya[0], yb[0]))


def yout(x, eps):
    return 0.5 * np.atan(x) + eps * ((1 / (8 * (1 + x**2) ** 2)) - 1 / 8)


def yin(x, eps):
    return (
        -np.pi / 8 * (np.exp(4 * (x - 1) / eps) - 1)
        + eps
        * (3 / 32 - np.pi / 8 * (1 - x) / eps - np.pi / 4 * (1 - x) ** 2 / eps**2)
        * np.exp(4 * (x - 1) / eps)
        - eps * 3 / 32
        - (1 - x) / 4
    )


def ymatch(x, eps):
    return np.pi / 8 + (x - 1) / 4 - eps * 3 / 32


def ycomposite_precise(x, eps):
    # return yout(x, eps) + yin(x, eps) - ymatch(x, eps)
    return (
        -np.pi / 4 * (1 - x) ** 2 / eps * np.exp(4 * (x - 1) / eps)
        + 0.5 * np.arctan(x)
        - np.pi / 8 * (2 - x) * np.exp(4 * (x - 1) / eps)
        + eps * (1 / (8 * (1 + x**2) ** 2) - 1 / 8 + 3 / 32 * np.exp(4 * (x - 1) / eps))
    )


def ycomposite_imprecise(x, eps):
    # return yout(x, eps) + yin(x, eps) - ymatch(x, eps)
    return (
        -np.pi / 4 * (1 - x) ** 2 / eps * np.exp(4 * (x - 1) / eps)
        + 0.5 * np.arctan(x)
        - np.pi / 8 * (2 - x) * np.exp(4 * (x - 1) / eps)
        # + eps * (1 / (8 * (1 + x**2) ** 2) - 1 / 8 + 3 / 32 * np.exp(4 * (x - 1) / eps))
    )


def simu_precise(eps):
    x = np.linspace(0, 1, 1000)
    y_0 = np.ones((2, x.size))
    res = solve_bvp(lambda x, y: fun(x, y, eps), bc, x, y_0)

    fig, ax = plt.subplots(figsize=(10, 7))

    x_plot = np.linspace(0, 1, 10000)
    y_plot = res.sol(x_plot)[0]

    ax.plot(x_plot, y_plot, "--", label="Exact solution", linewidth=1)
    ax.plot(x_plot, yout(x_plot, eps), label=r"$y_{out}$", linewidth=0.7)
    ax.plot(x_plot, yin(x_plot, eps), label=r"$y_{in}$", linewidth=0.7)
    ax.plot(x_plot, ycomposite_precise(x_plot, eps), label=r"$y_{comp}$", linewidth=0.7)
    ax.tick_params(axis="both", which="major", labelsize=12)
    ax.tick_params(axis="both", which="minor", labelsize=12)

    ax.set_xlabel(r"$x$", fontsize=20)
    ax.set_ylabel(r"y", fontsize=20)

    plt.legend(fontsize=20)
    plt.savefig("simu_eps_precise" + str(eps) + ".pdf")


def simu(eps):
    x = np.linspace(0, 1, 1000)
    y_0 = np.ones((2, x.size))
    res = solve_bvp(lambda x, y: fun(x, y, eps), bc, x, y_0)

    fig, ax = plt.subplots(figsize=(10, 7))

    x_plot = np.linspace(0, 1, 10000)
    y_plot = res.sol(x_plot)[0]

    ax.plot(x_plot, y_plot, "--", label="Exact solution", linewidth=1)
    # ax.plot(x_plot, yout(x_plot, eps), label=r"$y_{out}$", linewidth=0.7)
    # ax.plot(x_plot, yin(x_plot, eps), label=r"$y_{in}$", linewidth=0.7)
    ax.plot(
        x_plot, ycomposite_imprecise(x_plot, eps), label=r"$y_{comp}$", linewidth=0.7
    )
    ax.tick_params(axis="both", which="major", labelsize=12)
    ax.tick_params(axis="both", which="minor", labelsize=12)

    ax.set_xlabel(r"$x$", fontsize=20)
    ax.set_ylabel(r"y", fontsize=20)

    plt.legend(fontsize=20)
    plt.savefig("simu_eps_" + str(eps) + ".pdf")


def main():
    eps = [0.01, 0.05, 0.1, 0.2, 0.3, 0.5]
    for e in eps:
        simu_precise(e)

    eps = [0.05, 0.1, 0.2]
    for e in eps:
        simu(e)


if __name__ == "__main__":
    main()
