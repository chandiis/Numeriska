#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat Jun 28 08:07:50 2025
Kurs: Numerisk analys KYTH 1512/1524
Modul 1: Icke-libjära ekvationer
Räkneexempel 1.1
Syfte: Bestäm grafiskt antal nollställen till en funktion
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
    plt.xlabel('x')
    plt.ylabel('f(x)')
    plt.show()
    
def main():
    clear_console()
    val = input('Vilken funktion vill du rita? ')
    if val == 'c':
        fc = lambda x: x**3 - np.cos(4*x)
        rita(fc,-1,1,200)
    elif val == 'd':
        fd = lambda x: 8*np.exp(-x/2)* np.cos(3*x)
        rita(fd,0,10,200)
    else:
        print('Läxa: Komplettera uppgiften med a) och b)')

if __name__ == '__main__':
    main()    
