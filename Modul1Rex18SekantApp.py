#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Oct 25 22:24:09 2025
@author: lucianotriguero
"""

import numpy as np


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
    while DeltaX > tol or DeltaF > 10*np.finfo(float).eps:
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

def sekant_konvergensanalys(f,xn,root):  
    
    #Konvergensnalys: newtons
    xn = np.array(xn)
    en = np.array(np.abs(xn-root))
    eikvot = [] 
    #Beräkna kvotten
    for n in range(0,len(xn)-1):
        kvot = en[n+1]/en[n]
        eikvot = np.append(eikvot, kvot)  
    

    #Presentera konversgensanalys. Skriver ut iterationerna    
    print("\n%-4s \t %-10s \t\t %-10s  \t %-10s \t %-10s" %('n', 'x_n', 'f(x_n)', 'en = |x_n+1 - x^*|', 'e_n+1/e_n')) 
    ni = 0
    print("%3d %10.16f %10.16f %10.16f" %(ni, xn[ni] , f(xn[ni]), en[ni])) 
    for ni in range(1,len(xn)-1,1):
        print("%3d %10.16f %10.16f %10.16f \t %6.3e" %(ni, xn[ni] , f(xn[ni]), en[ni], eikvot[ni-1]))
    ni = len(xn)-1    
    print("%3d %10.16f %10.16f %10.16f" %(ni, xn[ni] , f(xn[ni]), en[ni]))  
    
    #Beräkna konvergensordningen p från veckton en, 
    #det absoluta relativa felet: Fromel: p = log(e_n+1/e_n)/log(e_n/e_n-1)
    p = []
    
    for i in range(1,len(en)-3,1):
        #p = np.append(p,np.log(en[i+1])/np.log(en[i]))
        p = np.append(p,np.log(eikvot[i+1])/np.log(eikvot[i]))
    
    print("\n Sammanställning: Konvergensordning")
    print(f"p = {p}")
    print("\n")     





def main():
    #f = lambda x: x**3 + 4*x + 3
    f = lambda x: x**3 + x - 1
    #f = lambda x: x**5-np.sin(x)
    x0, x1 = 0, 1 
    tol = 1e-10
    maxiter = 30
    #root, steps = secantWithForLoop(f, x0, x1, tol, maxiter)
    root, iter, xn = secant_method(f, x0, x1, tol, maxiter)
    print('\n')
    print(f"Roten: {root:.9f}, after {iter} iterations")
    sekant_konvergensanalys(f,xn[2:],root)

if __name__ == "__main__":
    main()

