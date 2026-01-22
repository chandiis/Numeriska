#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jun 30 14:35:41 2025
Sekantmetoden
"""

import numpy as np


def secant_method_vold(f, x0, x1, tol, max_iter):
    """
    Solves f(x) = 0 using the Secant method with a while-loop.
    
    Parameters:
        f         : function for which we seek a root
        x0, x1    : initial guesses
        tol       : tolerance for convergence
        max_iter  : maximum number of iterations
    
    Returns:
        Approximate root and list of iterates
    """
    iterates = [x0, x1]
    iteration = 0

    while iteration < max_iter:
        fx0 = f(x0)
        fx1 = f(x1)

        if fx1 - fx0 == 0:
            print("Division by zero in denominator — stopping iteration.")
            return None, iterates

        # Secant update formula
        x2 = x1 - fx1 * (x1 - x0) / (fx1 - fx0)
        iterates.append(x2)

        print('')
        print(f"Iteration {iteration+1}: x = {x2:.8f}, f(x) = {f(x2):.2e}")

        if abs(x2 - x1) < tol:
            break

        # Update for next step
        x0, x1 = x1, x2
        iteration += 1

    return x2, iterates

def secant_method(f, x0, x1, tol, max_iter):
    """
    Impementerar sekantmetoden.
    
    Parameters:
        f         : funktionen f(x)
        x0, x1    : två startgissningar
        tol       : tolerance for convergence
        max_iter  : maximum number of iterations
    
    Returns:
        Approximate root and list of iterates
    """
    
    # Initiera loopen
    iterates = [x0, x1]
    DeltaX = tol + 1.0
    DeltaF = np.abs(f(x1) - f(x0))
    iteration = 0
    
    print("\nSekantmetoden")
    while DeltaX > tol or DeltaF > np.finfo(float).eps:
        # Iterationsformeln: Sekantmetoden [S.1]
        x2 = x1 - f(x1) * (x1 - x0) / (f(x1) - f(x0))
        iterates.append(x2)
        print(f"n {iteration+1}: x_n+1 = {x2:.16f}, f(x_n+1) = {f(x2):.16f}")
        # Updatera x0, x1 och DeltaF
        x0, x1 = x1, x2
        DeltaX = np.abs(x1-x0)
        DeltaF = np.abs(f(x1) - f(x0))
        iteration += 1
        if iteration > max_iter:
          raise RuntimeError(
                "Fixed-point iteration did not converge within the maximum \
                number of iterations.")

    return x2, iteration, iterates

def main():
    f = lambda x: x**3 + 4*x + 3
    x0, x1 = -1, 0  
    tol = 10e-10
    maxiter = 30
    #root, steps = secantWithForLoop(f, x0, x1, tol, maxiter)
    root, iter, xn = secant_method(f, x0, x1, tol, maxiter)
    print('\n')
    print(f"Roten: {root:.9f}, after {iter} iterations")

if __name__ == "__main__":
    main()