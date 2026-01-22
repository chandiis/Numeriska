#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jun 29 10:03:02 2025

@author: lucianotriguero
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve
import os

def clear_console():
    os.system('clear')

#Del: Presentation av metoden
def fipv2025(g, x0, tol, max_iter):
    """
    Parameter:
        g(x)        : The function handle 
        xo          : initial guess
        tol         : Tolerans for convergence
        max_iter    : the max numbers of iterations

    Output:
        x           :fixed-point
        n           : number of iterations used             
    """

    # Initiera loopen
    x = x0
    DeltaX = tol + 1.0
    n = 0
    while DeltaX > tol:
        xold = x
        x = g(xold)
        DeltaX = np.abs(x-xold)
        n = n + 1
        if n > max_iter:
          raise RuntimeError(
              "Fixed-point iteration did not converge within the maximum number of iterations.")
    return x, n

def fipv2026(g,x0,tol,maxiter):
    
    x = x0
    DeltaX = tol + 1.0
    k = 0
    while DeltaX > tol and k < maxiter:
        k += 1
        xold = x
        x = g(xold)
        DeltaX = np.abs(x-xold)
        M = np.abs(DeltaX/xold)
        if M >= 1:
            print("Ej konvergens")
            exit()
        
    return x, k        

def rita(g,a,b):
    # Plot the function and the diagonal line y = x
    x_vals = np.linspace(a, b, 400)
    y_vals = g(x_vals)

    plt.figure(figsize=(8, 6))
    plt.plot(x_vals, y_vals, label='g(x)', color='blue')
    plt.plot(x_vals, x_vals, label='y = x', color='gray', linestyle='--')
    plt.title(r'Fixpunktsmetoden: $x = \frac{-x^3-3}{4}$')
    plt.xlabel('x')
    plt.ylabel('g(x)')
    plt.legend()
    plt.grid(True)
    plt.show()


def fip_trace(g, x0, tol, max_iter, a, b):
    """
    Ritar ett Cobweb diagram.
    """
    x = x0
    trace = [x]
    for _ in range(max_iter):
        x_new = g(x)
        trace.append(x_new)
        if np.abs(x_new - x) < tol:
            break
        x = x_new
        
    # Plot the function and the diagonal line y = x
    x_vals = np.linspace(a, b, 400)
    y_vals = g(x_vals)
    plt.figure(figsize=(8, 6))
    plt.plot(x_vals, y_vals, label='g(x)', color='blue')
    plt.plot(x_vals, x_vals, label='y = x', color='gray', linestyle='--')
    
    # Plot iterations
    for i in range(len(trace) - 1):
        plt.plot([trace[i], trace[i]], [trace[i], trace[i+1]], 'r')  # vertical
        plt.plot([trace[i], trace[i+1]], [trace[i+1], trace[i+1]], 'r')  # horizontal
    plt.scatter(trace, trace, color='red')
    plt.title(r'Cobweb diagram: $x = \frac{-x^3-3}{4}$')
    plt.xlabel('x')
    plt.ylabel('g(x)')
    plt.legend()
    plt.grid(True)
    plt.show()    


def fip_visarsteg(g, x0, tol, max_iter):
    
    #Initiera flera tomma listor for konvergensanalyser   
    xn = []                   #Samlar in approximationer
    diffvec_fip = []          #Samlar in det absolutafelen |x_n+1 - x_i|
 
    #Initiera loppen
    x = x0
    DeltaX = tol + 1.0
    n = 0
    diffvec_fip = np.append(diffvec_fip,DeltaX)
    xn = np.append(xn,x0)
    while DeltaX > tol:
        xold = x
        x = g(xold)
        DeltaX = np.abs(x-xold)
        diffvec_fip = np.append(diffvec_fip,DeltaX)
        xn = np.append(xn,x)
        n = n + 1
        #print("%3d %.16f %.16f %.16f"  %(n, x , g(x), DeltaX))
        if n > max_iter:
          raise RuntimeError(
                "Fixed-point iteration did not converge within the maximum number of iterations.")

    iter = n;
 
    #Skriver ut iterationerna    
    print("\n%-4s %-15s %-20s %-15s" %('k', 'x_k', 'x_k+1=g(x_k)', 'e_k=|x_k+1 - x_k|'))  
    # #n = 0
    # #print("%3d \t %.9f \t %.9f \t %.9f"  %(n, xn[n] , g(xn[n]), diffvec_fip[n])) 
    for ni in range(1,len(xn),1):
         print("%3d \t %.9f \t %.9f \t %.9f" %(ni, xn[ni] , g(xn[ni]), diffvec_fip[ni]))        
          
    return x, iter, xn

def fip_konvergensanalys(g,xn,root):  
    
    #Konvergensnalys: fixpunktsmetoden
    en = np.array(np.abs(xn-root))
    eikvot = [] 
    #Beräkna kvotten
    for n in range(0,len(xn)-1):
        kvot = en[n+1]/en[n]
        eikvot = np.append(eikvot, kvot)  
    
    print(len(eikvot))  
    print(len(xn))
        
    #Presentera konversgensanalys. Skriver ut iterationerna    
    print("\n%-4s \t %-10s \t\t %-10s  \t %-10s \t %-10s" %('n', 'x_n', 'g(x_n)', 'en = |x_n+1 - x^*|', 'e_n+1/e_n')) 
    ni = 0
    print("%3d %10.16f %10.16f %10.16f" %(ni, xn[ni] , g(xn[ni]), en[ni])) 
    for ni in range(1,len(xn)-1,1):
        print("%3d %10.16f %10.16f %10.16f, %6.3f" %(ni, xn[ni] , g(xn[ni]), en[ni], eikvot[ni-1]))
    ni = len(xn)-1    
    print("%3d %10.16f %10.16f %10.16f" %(ni, xn[ni] , g(xn[ni]), en[ni]))  
    
    f = lambda x: x**3 + 4*x + 3
    print("\nf(root) = %.9f" %(f(root)))
    
def calc_backrwarderror(root):
    
    f = lambda x: x**3 + 4*x + 3
    print("\nFixpuntiteration: f(root) = %.9f" %(f(root)))
    
    x0 = -2
    root_solve = fsolve(f,x0,xtol=1e-10)
    print("\n scipy.fsolve: root = %.16f" %(root_solve[0]))
    print("\n scipy.fsolve: f(root) = %.16f" %(f(root_solve[0])))
    
    
def main():
    clear_console()
    #Omskrivningarna
    #a)
    g = lambda x: (-x**3-3)/4
    #c)
    #g = lambda x: (x**3-3) / (2*x**2+4)
    #b)
    #g = lambda x: (-4*x-3)**1/3
    # d
    #g = lambda x: x - (x**3+4*x+3)/(3*x**2+4)
    
    rita(g,-5,5)
    x0 = -2
    tol = 1e-10
    #root, iterations = fipv2025(g,x0,tol,100)
    root, iterations, xn = fip_visarsteg(g,x0,tol,100)
    #fip_trace(g,x0,tol,100,-4,4)  
    print('\n')
    print(f"Rot: {root:.9f}")
    print(f"\nIterationer: {iterations}")
    
    #Förklara: Kovengens med fip
    #fip_konvergensanalys(g,xn,root)
    calc_backrwarderror(root)
 
if __name__ == "__main__":
    main()
    
    