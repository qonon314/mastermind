#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 13 12:47:25 2026

@author: quinnokeefe
"""

def thorough_guess(code):

    from check_guess import check_guess
        
    numGuesses = 0
    g = [1, 1, 1, 1]
    
    while True:

        #print(g) #testing        

        red, white = check_guess(code, g)
        numGuesses += 1
        
        if red == 4:
            break
        
        g[3] = g[3] + 1
        
        if g[3] > 6:
            g[3] = 1
            g[2] = g[2] + 1
            
        if g[2] > 6:
            g[2] = 1
            g[1] = g[1] + 1
            
        if g[1] > 6:
            g[1] = 1
            g[0] = g[0] + 1

        
    return(numGuesses)