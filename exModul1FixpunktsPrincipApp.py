# -*- coding: utf-8 -*-
"""
Created on Sat Jun 28 08:07:50 2025
Kurs: Numerisk analys KTH 1512/1524
Modul 1: Icke-libjära ekvationer
Räkneexempel R.1.2
"""

import numpy as np
import matplotlib.pyplot as plt
import os


def clear_console():
    os.system('clear')
    
    
def fixpunktf():
    x = np.linspace(0,7,100)      #vektor med x-värden
    f= lambda x: np.cos(x) - x    #f(x)
    y = f(x)                      #vektor med y-värden
    fig, ax = plt.subplots()      #skapa instanserna fig och ax
    ax.plot(x,y)
    xsol = 0.7390851332
    ax.scatter(xsol,f(xsol), color="red")
    #plot egenskaper
    ax.tick_params(labelsize=14)
    plt.grid(True,linestyle='-.')
    #plt.ylim([0, 60])
    plt.xlabel('x')
    plt.ylabel('f(t)=cos(x)-x')
    plt.show()
    
def fixpunktg():
    x = np.linspace(0,7,100)      #vektor med x-värden
    g = lambda x: np.cos(x)       #f(x)
    p = lambda x: x              
    fig, ax = plt.subplots()      #skapa instanserna fig och ax
    ax.plot(x,g(x),color="blue")
    ax.plot(x,p(x),color="black")
    xsol = 0.7390851332
    ax.scatter(xsol,g(xsol), color="red")
    #plot egenskaper
    ax.tick_params(labelsize=14)
    plt.grid(True,linestyle='-.')
    #plt.ylim([0, 60])
    plt.xlabel('x')
    plt.ylabel('g(x)=cos(x); p(x)=x')
    plt.show()
    
    
def main():
    clear_console()
    #fixpunktf()
    fixpunktg()

if __name__ == '__main__':
    main()    

