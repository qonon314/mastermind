#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 13 14:51:31 2026

@author: quinnokeefe
"""

def random_guess(code):
    
    import random
    from check_guess import check_guess
        
    numGuesses = 0
    g = [[], [], [], []]
    
    while True:
        
        for j in range(4):
            g[j] = random.randint(1,6)
            
        #print(g) #testing
        
        red, white = check_guess(code, g)
        numGuesses += 1
      
        if red == 4:
            break

        
    return(numGuesses)