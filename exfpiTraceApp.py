#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jun 29 09:12:42 2025
"""

import numpy as np
import matplotlib.pyplot as plt

def fixed_point_trace(g, x0, tol=1e-8, max_iter=100):
    """
    Fixed-point iteration with trace of all x-values.
    """
    x = x0
    trace = [x]
    for _ in range(max_iter):
        x_new = g(x)
        trace.append(x_new)
        if np.abs(x_new - x) < tol:
            break
        x = x_new
    return trace


g = lambda x: np.sqrt(x + 1)
x0 = 0.5
trace = fixed_point_trace(g, x0)

# Plot the function and the diagonal line y = x
x_vals = np.linspace(0, 3, 400)
y_vals = g(x_vals)

plt.figure(figsize=(8, 6))
plt.plot(x_vals, y_vals, label='g(x)', color='blue')
plt.plot(x_vals, x_vals, label='y = x', color='gray', linestyle='--')

# Plot iterations
for i in range(len(trace) - 1):
    plt.plot([trace[i], trace[i]], [trace[i], trace[i+1]], 'r')  # vertical
    plt.plot([trace[i], trace[i+1]], [trace[i+1], trace[i+1]], 'r')  # horizontal

plt.scatter(trace, trace, color='red')
plt.title('Fixed-Point Iteration: $x = \sqrt{x + 1}$')
plt.xlabel('x')
plt.ylabel('g(x)')
plt.legend()
plt.grid(True)
plt.show()
