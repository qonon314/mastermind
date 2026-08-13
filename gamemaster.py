#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 13 11:39:57 2026

@author: quinnokeefe
"""

import random
import statistics

guessers = ['random_guess', 'thorough_guess']
from random_guess import random_guess
from thorough_guess import thorough_guess

code = [[], [], [], []]

for x in guessers:
    
    numGuessesList = []
    
    function = globals()[x]
    
    for i in range(1000):
        
        #generate a new random code
        for j in range(4):
            code[j] = random.randint(1,6)
        #print(code) #testing
            
        #guesser guesses   
        numGuesses = function(code)
        numGuessesList.append(numGuesses)
        
        
    mean = statistics.mean(numGuessesList)
    stDev = statistics.stdev(numGuessesList)
    
    print(f'{x} took an average of {round(mean, 2)} guesses with a standard deviation of {round(stDev, 2)}.')