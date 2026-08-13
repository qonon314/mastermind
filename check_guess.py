#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Thu Aug 13 11:31:43 2026

@author: quinnokeefe
"""

#input guess and code as lists
#outputs pegs in form (red, white)

def check_guess (code, guess):

    red = 0
    white = 0

    codeCopy = code[:]
    guessCopy = guess[:]
  
    for i in range(4):
        if guessCopy[i] == codeCopy[i]:
            red += 1
            codeCopy[i] = 'x'
            guessCopy[i] = 'y'
  
    for i in range(4):
        if guessCopy[i] == codeCopy[0] or guessCopy[i] == codeCopy[1] or guessCopy[i] == codeCopy[2] or guessCopy[i] == codeCopy[3]:
            white += 1
              
    return(red, white)