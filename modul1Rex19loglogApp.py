#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jun 29 21:50:12 2025
Räkneexempel 1.9. Plottar ekvationen D.2
Syftar: Illustrerar användningen av loglog
@author: lucianotriguero
"""

import numpy as np
import matplotlib.pyplot as plt
import os

def clear_console():
    os.system('clear')
    
#Newton
def func(x):
    f = np.exp(-x) - x
    fprim = -1.0*np.exp(-x) - 1.0
    return f, fprim

#Fip
def g(x):
    return np.exp(-x)


def newton_visarsteg(func, x0, tol, max_iter):
    
    #Initiera flera tomma listor for konvergensanalyser   
    xn = []                   #Samlar in approximationer
    diffvec_newton = []          #Samlar in det absolutafelen |x_n+1 - x_i|
 
    #Initiera loppen
    x = x0
    DeltaX = tol + 1.0
    n = 0
    diffvec_newton = np.append(diffvec_newton,DeltaX)
    xn = np.append(xn,x0)
 
    while DeltaX > tol:
        n += 1
        f, fp = func(x)
        xnew = x - f/fp
        DeltaX = np.abs(x-xnew)
        diffvec_newton = np.append(diffvec_newton,DeltaX)
        x = xnew
        xn = np.append(xn,x)
        #print("%3d %.16f %.16f %.16f"  %(n, x , f(x), DeltaX))
        if n > max_iter:
          raise RuntimeError(
                "Fixed-point iteration did not converge within the maximum number of iterations.")

    iter = n
    #Skriver ut iterationerna    
    print("\n%-4s \t\t %-10s \t\t %-10s  \t\t %-10s" %('n', 'x_n', 'f(x_n)', 'Deltax = |x_n+1 - x_n|'))  
    n = 0
    print("%3d \t %.16f \t %.16f"  %(n, xn[n] , func(xn[n])[0])) 
    for ni in range(1,len(xn),1):
        print("%3d \t %.16f \t %.16f \t\t %.16f" %(ni, xn[ni] , func(xn[ni])[0], diffvec_newton[ni]))        
          
    return x, iter, xn
             
    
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
        n += 1
        xold = x
        x = g(xold)
        DeltaX = np.abs(x-xold)
        diffvec_fip = np.append(diffvec_fip,DeltaX)
        xn = np.append(xn,x)
        #print("%3d %.16f %.16f %.16f"  %(n, x , g(x), DeltaX))
        if n > max_iter:
          raise RuntimeError(
                "Fixed-point iteration did not converge within the maximum number of iterations.")

 
    #Skriver ut iterationerna    
    print("\n%-4s \t %-10s \t\t %-10s  \t %-10s" %('n', 'x_n', 'g(x_n)', 'Deltax = |x_n+1 - x_n|'))  
    n = 0
    print("%3d %.16f %.16f"  %(n, xn[n] , g(xn[n]))) 
    for ni in range(1,len(xn),1):
        print("%3d %.16f %.16f %.16f" %(ni, xn[ni] , g(xn[ni]), diffvec_fip[ni]))        
          
    return x, n, xn


def konvergensordning(xnnewton,rootnewton,xnfip,rootfip):  
    
    #Metoden: Newton
    ennewton = np.array(np.abs(xnnewton-rootnewton))
    eikvotnewton = []
    Xnewton = []
    Ynewton = []
    for n in range(0,len(xnnewton)-2):
        Xnewton = np.append(Xnewton,ennewton[n])
        Ynewton = np.append(Ynewton,ennewton[n+1])
        kvot = ennewton[n+1]/ennewton[n]**2
        eikvotnewton = np.append(eikvotnewton, kvot)
    
        
    #Beräkna kvotten: FIP
    enfip = np.array(np.abs(xnfip-rootfip))   
    eikvotfip = []
    Xfip = []
    Yfip = []
    for n in range(0,len(xnfip)-1):
        Xfip = np.append(Xfip,enfip[n])
        Yfip = np.append(Yfip,enfip[n+1])
        kvot = enfip[n+1]/enfip[n]
        eikvotfip = np.append(eikvotfip, kvot)
        
    #Plotta loglog
    plt.figure(figsize=(14,8))
    plt.loglog(Xnewton,Ynewton,'^',label='Newton: p=2', color='blue')
    plt.loglog(Xfip,Yfip,'o',label='Fixpunktiteration: p=1', color='red')
    # Set axis limits
    plt.xlim(10**-10,0)  # Set x-axis limits
    plt.ylim(10**-10,0)  # Set y-axis limits
    #ax.axis([10**-10,10**0,10**-15,10**0])
    plt.xlabel('|e_n|')
    plt.ylabel('|e_n+1|')
    plt.legend()
    plt.grid(True)
    plt.show()        

    #Beräkna konvergensordningen p från veckton en, 
    #det absoluta relativa felet: Fromel: p = log(e_n+1/e_n)/log(e_n/e_n-1)
    pnewton = []
    for i in range(1,len(ennewton)-3,1):
        pnewton = np.append(pnewton,np.log(ennewton[i+1])/np.log(ennewton[i]))
    
    print("\n Sammanställning: Konvergensordning")
    print(pnewton) 

    pfip = []
    for i in range(1,len(enfip)-2,1):
        pfip = np.append(pfip,np.log(enfip[i+1])/np.log(enfip[i]))
   
    print("\n Sammanställning: Konvergensordning")
    print(pfip) 

                 
def main():
    clear_console()
    
    
    #Anropar Newtons metod for att beräkna nollstället
    x0 = 1
    tol = 1e-10
    max_iter = 100
    
    #Newtons metod
    root_newton, iter_newton, xn_newton = newton_visarsteg(func, x0, tol, max_iter)
    print('\n')
    print(f"Newton: {root_newton:.9f}, after {iter_newton} iterations")
    
    #Anropar Newtons metod och genmför en konvergensanalys
    #newtons_konvergensanalys(func,xn_newton,root_newton)

    #Fixpunktiteration
    root_fip, iter_fip, xn_fip = fip_visarsteg(g, x0, tol, max_iter)
    print('\n')
    print(f"FIP: {root_fip:.9f}, after {iter_fip} iterations")
    
    konvergensordning(xn_newton,root_newton,xn_fip,root_fip)    

    
if __name__ == "__main__":
    main()
    