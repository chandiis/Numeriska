# -*- coding: utf-8 -*-

import numpy as np
import matplotlib.pyplot as plt

# Define the function and its derivative
f = lambda x: x**3 + 4*x + 3
f_prime = lambda x: 3*x**2 + 4

# Newton's Method implementation with trace
def newton_method(f, f_prime, x0, tol=1e-10, max_iter=20):
    x_values = [x0]  # store all x values for plotting
    for i in range(max_iter):
        fx = f(x0)
        fpx = f_prime(x0)
        if fpx == 0:
            print("Zero derivative. Stopping iteration.")
            break
        x1 = x0 - fx / fpx
        x_values.append(x1)
        print(f"Iteration {i+1}: x = {x1:.6f}, f(x) = {f(x1):.2e}")
        if abs(x1 - x0) < tol:
            break
        x0 = x1
    return x1, x_values

# Initial guess
x0 = -2
root, trace = newton_method(f, f_prime, x0)

print(f"\nApproximate root: {root:.6f}")

# Plotting the iterations
x_vals = np.linspace(-2, 0, 400)
y_vals = f(x_vals)

plt.plot(x_vals, y_vals, label="f(x)")
plt.axhline(0, color="gray", linestyle="--")

# Draw iterations
for i in range(len(trace) - 1):
    xi = trace[i]
    yi = f(xi)
    x_next = trace[i+1]
    plt.plot([xi, xi], [0, yi], color="red", linestyle=":")  # vertical line
    plt.plot([xi, x_next], [yi, 0], color="blue", linestyle="--")  # tangent line

plt.scatter(trace, [f(x) for x in trace], color="black", zorder=5)
plt.title("Newton's Method Trace")
plt.xlabel("x")
plt.ylabel("f(x)")
plt.grid(True)
plt.legend()
plt.show()
