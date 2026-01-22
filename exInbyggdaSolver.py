#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  8 11:33:33 2025

@author: lucianotriguero
"""

import scipy.optimize as optimize
import os

def console_clear():
    os.system('clear')


def main():
    
    console_clear()
    f = lambda x: x**3 + 4*x + 3
    root = optimize.brentq(f, -1, 0, xtol = 1e-10)
    print("\n Exempel: optimize.brentq()")
    print(f"Rot = {root}")
    
    print("\n")
    root = optimize.root(f, -0.6, tol = 1e-10, method='hybr')
    print("\n Exempel: optimize.root()")
    print("Rot =", float(root.x[0]))
    
    
    print("\n")
    root = optimize.fsolve(f, -0.6, xtol = 1e-10)
    print("\n Exempel: optimize.fsolve()")
    print("Rot =", float(root[0]))
 
if __name__ == "__main__":
    main()    