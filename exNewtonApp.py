#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jun 29 21:50:53 2025
Implement Newtons metod
"""

import numpy as np
import os

def clear_console():
    os.system('clear')
    
def func(x):
    f = x**3 +4*x + 3
    fprim = 3*x**2 + 4
    return f, fprim
    
    
def NewtonWhileLoop(func, x0, tol, max_iter):
    """
    Parameter:
        func        : tuple med f(x) och fprim(x)
        xo          : startgissning
        tol         : Tolerans för konvergens
        max_iter    : max antal iterationer

    Output:
        x           : rot
        n           : aktuella antal iterationen
    """

    # Initiera loopen
    x = x0
    DeltaX = tol + 1.0
    n = 0
    while DeltaX > tol:
        n += 1
        f, fp = func(x)
        xnew = x - f/fp
        DeltaX = np.abs(xnew-x)
        x = xnew
        if n > max_iter:
          raise RuntimeError(
              "Newtons metod did not converge within the maximum number \
               of iterations.")
    return x, n


def NewtonForLoop(func, x0, tol, max_iter):
    """
    Parameter:
        func        : tuple med f(x) och fprim(x)
        xo          : startgissning
        tol         : Tolerans för konvergens
        max_iter    : max antal iterationer

    Output:
        x           : rot
        n           : aktuella antal iterationen
    """

    # Initiera loopen
    x = x0
    for n in range(1, max_iter + 1):
        f, fp = func(x)
        xnew = x - f/fp
        if np.abs(xnew - x) < tol:
            return x, n
        x = xnew
        if n > max_iter:
          raise RuntimeError(
              "Newtons metod did not converge within the maximum number \
               of iterations.")
        
def main():
    x0 = -2.0
    tol = 1e-10
    max_iter = 100

    root, iterations = NewtonForLoop(func,x0,tol,max_iter)
    #root, iterations = NewtonWhileLoop(func,x0,tol,100)
    #root, iterations = fipkanalys(g,x0,tol,100)
    print('\n')
    print(f"Roten: {root:.9f}, efter {iterations} iterationer")

   
if __name__ == "__main__":
    main()   
   