#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jun 29 21:50:12 2025
Räkneexempel 1.6
Syftar: Illustrerar Newtons metod
@author: lucianotriguero
"""

import numpy as np
import matplotlib.pyplot as plt
import os

def clear_console():
    os.system('clear')
    
def func(x):
    f = x**3 +4*x + 3
    fprim = 3*x**2 + 4
    return f, fprim

def rita(func,a,b):
    # Plottar funktionen f(x) i intervalet [a b]
    x_vals = np.linspace(a, b, 400)
    y_vals, yprim_vals = func(x_vals)
    plt.figure(figsize=(8, 6))
    plt.plot(x_vals, y_vals, label='f(x)', color='blue')
    plt.plot(x_vals,np.zeros(np.shape(x_vals)),'r--') 
    plt.title(r'Plotta funktionen: $f(x) = x^3 +4x + 3$')
    plt.xlabel('x')
    plt.ylabel('f(x)')
    plt.legend()
    plt.grid(True)
    plt.show()


def newton(func, x0, tol, maxiter):
    """
    Parameter:
        func        : tuple med f(x) och fprim(x)
        xo          : startgissning
        tol         : Tolerans för konvergens
        maxiter     : max antal iterationer

    Output:
        x           : rot
        n           : aktuella antal iterationen
    """

    # Initiera loopen
    x = x0
    DeltaX = tol + 1.0
    n = 0
    while DeltaX > tol and n < maxiter:
        f, fp = func(x)
        xnew = x - f/fp
        DeltaX = np.abs(xnew-x)
        x = xnew
        n = n + 1
        
    return x, n


def newton_visarsteg(func, x0, tol, maxiter):
    
    #Initiera flera tomma listor for konvergensanalyser   
    xn = []                   #Samlar in approximationer
    diffvec_newton = []       #Samlar in det absolutafelen |x_n+1 - x_i|
 
    #Initiera loppen
    x = x0
    DeltaX = tol + 1.0
    n = 0
    while DeltaX > tol and n < maxiter:
        f, fp = func(x)
        xnew = x - f/fp
        DeltaX = np.abs(x-xnew)
        xn = np.append(xn,xnew)
        diffvec_newton = np.append(diffvec_newton,DeltaX)
        x = xnew
        n += 1

    kvot = []
    kvot = diffvec_newton[1:n]/diffvec_newton[0:n-1]**2
    xn = np.hstack([x0, xn[0:n]])

    #Skriver ut iterationerna    
    print("\n%2s \t %10s \t %20s \t %20s \t %15s" %('n', 'x_n', 'f(x_n)', '|x_n+1 - x_n|', 'e_n+1/e_n^2'))  
    ni = 0
    print("%2d \t %.16f \t %.16f"  %(ni, xn[ni] , func(xn[ni])[0]))
    ni = 1
    print("%2d \t %.16f \t %.16f \t\t %.16f"  %(ni, xn[ni] , func(xn[ni])[0], diffvec_newton[ni-1])) 
    for ni in range(2,len(xn),1):
        print("%2d \t %.16f \t %.16f \t\t %.16f \t %.6f" %(ni, xn[ni] , func(xn[ni])[0], diffvec_newton[ni-1],kvot[ni-2]))        
          
    return x, n, xn

def newtons_konvergensanalys(func,xn,root):  
    
    #Konvergensnalys: newtons
    en = np.array(np.abs(xn-root))
    eikvot = [] 
    #Beräkna kvotten
    for n in range(0,len(xn)-1):
        kvot = en[n+1]/en[n]**2
        eikvot = np.append(eikvot, kvot)  
    

    #Presentera konversgensanalys. Skriver ut iterationerna    
    print("\n%-4s \t %-10s \t\t %-10s  \t %-10s \t %-10s" %('n', 'x_n', 'f(x_n)', 'en = |x_n+1 - x^*|', 'e_n+1/e_n^2')) 
    ni = 0
    print("%3d %10.16f %10.16f %10.16f" %(ni, xn[ni] , func(xn[ni])[0], en[ni])) 
    for ni in range(1,len(xn)-1,1):
        print("%3d %10.16f %10.16f %10.16f, %6.3f" %(ni, xn[ni] , func(xn[ni])[0], en[ni], eikvot[ni-1]))
    ni = len(xn)-1    
    print("%3d %10.16f %10.16f %10.16f" %(ni, xn[ni] , func(xn[ni])[0], en[ni]))  
    
    #Beräkna konvergensordningen p från veckton en, 
    #det absoluta relativa felet: Fromel: p = log(e_n+1/e_n)/log(e_n/e_n-1)
    p = []
    for i in range(2,len(en)-2,1):
        p = np.append(p,np.log(en[i+1])/np.log(en[i]))
    
    print("\n Sammanställning: Konvergensordning")
    print(p)                  
                      
def CalcM(root):
    fprim = lambda x : 3*x**2 + 4
    fbis = lambda x: 6*x
    M = np.abs(fbis(root)/2/fprim(root))
    return M

def main():
    clear_console()
    #Plotta funktionen för att hitta en bra startgissning
    rita(func,-5,5)
    #Anropar Newtons metod for att beräkna nollstället
    x0 = -2
    tol = 1e-10
    maxiter = 100
    #root, iterations = newton(func,x0,tol,maxiter)

    #Anropar Newtons metod för att visa stegen
    root, iterations, xn = newton_visarsteg(func, x0, tol, maxiter)
    print('\n')
    print(f"Roten: {root:.9f}, after {iterations} iterations")
    
    # #Anropar Newtons metod och genmför en konvergensanalys
    # newtons_konvergensanalys(func,xn,root)

   
    # #Beräkna den teoretiska värdet av M 
    # M = CalcM(root)
    # print('')
    # print(f"M = {M:.3f}")

    
if __name__ == "__main__":
    main()
    