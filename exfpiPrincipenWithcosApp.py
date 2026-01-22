#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jun 29 07:50:51 2025
Purpose: Implement the Fixed-Point iteration algoritm (fixpunktsiteration)
"""

import numpy as np
import os


def clear_console():
    os.system('clear')

def fipkanalys(g, x0, tol, max_iter):
    #Initiera en tom lista for konvergence analyser
    diffvec_fip = []
    x = x0
    DeltaX = tol + 1.0
    n = 0
    while DeltaX > tol:
        n += 1
        xold = x
        x = g(xold)
        DeltaX = np.abs(x-xold)
        diffvec_fip = np.append(diffvec_fip,DeltaX)
        #print('')
        print(n, x , DeltaX)
        if n > max_iter:
          raise RuntimeError(
                "Fixed-point iteration did not converge within the maximum number of iterations.")
          
    return x, n


def fipwhileloop(g, x0, tol, max_iter):
    """
    Parameter:
        g(x)         : Funktionen g(x) 
        xo           : startgissning
        tol          : Tolerans för convergens
        max_iter     : Max antal iterationer

    Output:
        x            : fixpunktiterations approximation
        n            : aktuella antal interationer            
    """

    # Initiera loopen    
    x = x0
    DeltaX = tol + 1.0
    n = 0
    while DeltaX > tol:
        n += 1
        xold = x
        x = g(xold)
        DeltaX = np.abs(x-xold)
        if n > max_iter:
          raise RuntimeError(
              "Fixpunktiteration konvergerar inte")
    return x, n
        

def fipforloop(g, x0, tol, max_iter):
   """
   Parameter:
        g(x)         : Funktionen g(x) 
        xo           : startgissning
        tol          : Tolerans för convergens
        max_iter     : Max antal iterationer

   Output:
        x            : fixpunktiterations approximation
        n            : aktuella antal interationer            
   """ 
    
   # Initiera loopen
   x = x0
   for n in range(1, max_iter + 1):
        x_new = g(x)
        if np.abs(x_new - x) < tol:
            return x_new, n
        x = x_new
   raise RuntimeError(
       "Fixedpunktiteration ")


g = np.cos
x0 = 1.0
tol = 1e-8
max_iter = 100

root, iterations =fipforloop(g,x0,tol,100)
#oot, iterations = fipwhileloop(g,x0,tol,100)
#root, iterations = fipkanalys(g,x0,tol,100)
print('\n')
print(f"Fixed point: {root:.8f}, after {iterations} iterations")
