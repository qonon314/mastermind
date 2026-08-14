#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Wed Aug 12 19:18:15 2026

@author: quinnokeefe
"""

import random
import re

#generate code
code = list('    ')
for i in range(4):
    code[i] = str(random.randint(1,6))

print('I have thought of my secret code.')
print('It is four digits long, and each digit is between 1 and 6.')

#return code (for testing purposes)
#print(code)

numGuesses = 0

while True:
    #get user input
    guess = input('what is your guess?: ')
    numGuesses += 1
    
    if len(guess) != 4:
        print('guesses must be four numbers long.')
        continue

    if not re.search('^[1-6]+$', guess):
        print('guesses must contain only numbers 1 through 6.')
        continue

    guess = list(guess)

    #check for win
    if guess == code:
        print(f'you guessed the code in {numGuesses} guesses!')
        break
    else :
        #calculate response
        red = 0
        white = 0
        codeCopy = code[:]

        for i in range(4):
            if guess[i] == codeCopy[i]:
                red += 1
                codeCopy[i] = 'x'
                guess[i] = 'y'

        for i in range(4):
            if guess[i] == codeCopy[0] or guess[i] == codeCopy[1] or guess[i] == codeCopy[2] or guess[i] == codeCopy[3]:
                white += 1
        
        print(f'you got {red} red peg', end='')
        if red != 1:
            print('s', end = '')

        print(f' and {white} white peg', end = '')
        if white != 1:
            print('s', end = '')
        
        print('.')
        