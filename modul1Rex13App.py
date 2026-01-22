#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Jun 28 08:07:50 2025
Kurs: Numerisk analys KTH 1512/1524
Modul 1: Icke-libjära ekvationer
Räkneexempel R.1.2
@author: Luciano Triguero
"""

import numpy as np
import matplotlib.pyplot as plt
import os


def clear_console():
    os.system('clear')
    
    
def rita(f,a,b,n):
    x = np.linspace(a,b,n)      #vektor med x-värden
    y = f(x)                    #vektor med y-värden
    fig, ax = plt.subplots()    #skapa instanserna fig och ax
    ax.plot(x,y)
    #plot egenskaper
    ax.tick_params(labelsize=14)
    plt.grid(True,linestyle='-.')
    #plt.ylim([0, 60])
    plt.xlabel('t [dygn]')
    plt.ylabel('f(t)=c(t)-10 [%]')
    plt.show()
    
def main():
    clear_console()
    f = lambda t: 40*np.exp(-1.5*t) + 20*np.exp(-0.075*t) - 10
    rita(f,0,20,200)

if __name__ == '__main__':
    main()    
    
    