#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Dec  6 17:50:59 2025

@author: lucianotriguero
"""

import numpy as np
import os
import sys

def clear_console():
    os.system('clear')
    
def bisection(f,a,b,tol):

    #krontoll
    if f(a)*f(b) > 0:
        sys.exit('f(a) och f(b) har sammat tecken')
        
    k = 0
    DeltaX = tol + 1.0
    while DeltaX > tol:
        c = (a+b)/2
        if f(a)*f(c) <= 0:
            b = c   #Rot ligger i vänsterintervall (a, c)
        else:
            a = c   #Rot ligger i högerintervallet (b, c)
        DeltaX = np.abs(b-a)
        k = k + 1
    
    ex = DeltaX/2  #Felskattning
    return c, k, ex
 
def bisection_vsteg(f,a,b,tol):

    #krontoll
    if f(a)*f(b) > 0:
        sys.exit('f(a) och f(b) har sammat tecken')
        
    print("\n%3s \t %7s \t %6s  \t %5s \t %6s" %('k', 'a_k', 'c_k', 'f(c_k)', 'b_k')) 
    k = 0
    #print("%3d %10.16f %10.16f %10.16f" %(k, a , c, f(c), b)) 
    DeltaX = tol + 1.0
    while DeltaX > tol:
        c = (a+b)/2
        #print("%3d %10.16f %10.16f %10.16f" %(ni, xn[ni] , g(xn[ni]), en[ni])) 
        #fc = f(c)
        print("%3d %10.6f %10.6f %10.6f %10.6f" %(k, a , c, f(c), b)) 
        if f(a)*f(c) <= 0:
            b = c   #Rot ligger i vänsterintervall (a, c)
        else:
            a = c   #Rot ligger i högerintervallet (b, c)
        DeltaX = np.abs(b-a)
        k = k + 1
    
    ex = DeltaX/2  #Felskattning
    return c, k, ex

   
def main():
    clear_console()
  
    #Definera f(x)
    f = lambda x: x - 4*np.sin(2*x) - 243/80
    a = 3
    b = 3.2
    tol = 0.5e-6
    root, iterations, ex = bisection_vsteg(f,a,b,tol) 
    print('\n')
    print(f"Rot: {root:.9f}")
    froot = f(root)
    print(f"Funktionsvärde: {froot: .6f}")
    print(f"\nAntal iterationer: {iterations}")
    
 
if __name__ == "__main__":
    main()
    