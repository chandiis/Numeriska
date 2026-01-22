#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jun 30 11:24:31 2025
"""
from scipy import optimize
import os

def console_clear():
    os.system('clear')


def main():
    console_clear()
    f = lambda x: x**3 + 4*x + 3
    fprim = lambda x: 3*x**2 + 4
    x0 = -2
    Tol = 10e-10
    root = optimize.newton(f,x0,fprime=fprim,tol=Tol,maxiter=20,full_output=True,disp=True)
    print('')
    print(root)
    
if __name__ == "__main__":
    main()    