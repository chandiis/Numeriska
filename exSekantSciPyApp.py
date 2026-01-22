#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jun 30 15:37:40 2025
"""

from scipy import optimize
import numpy as np 
import os

def console_clear():
    os.system('clear')

def main():
    console_clear()
    #f = lambda x: x**3 + 4*x + 3
    f = lambda x: x**5-np.sin(x)
    Tol = 10e-10
    root = optimize.root_scalar(f,x0=0.5,x1=1,method='secant',xtol=Tol)
    print('')
    print(root)
    
if __name__ == "__main__":
    main()
    
    