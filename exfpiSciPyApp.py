#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jun 29 20:18:26 2025
"""

from scipy import optimize

#def f(x):
#    return (x**3 + 4*x + 3)

f = lambda x: x**3 + 4*x + 3
fprim = lambda x: 3*x**2 + 4

def main():
    x0 = -2
    Tol = 10e-10
    root = optimize.newton(f,x0,fprime=fprim,tol=Tol,maxiter=100, full_output=True, disp=True)
    #root = optimize.newton(f,x0,tol=Tol,maxiter=100, full_output=True, disp=True)
    print('')
    print(root)
    
if __name__ == "__main__":
    main()
    