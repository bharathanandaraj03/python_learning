"""Kevin and Stuart want to play the 'The Minion Game'.

Game Rules

Both players are given the same string, .
Both players have to make substrings using the letters of the string .
Stuart has to make words starting with consonants.
Kevin has to make words starting with vowels.
The game ends when both players have made all possible substrings.

Scoring
A player gets +1 point for each occurrence of the substring in the string .

For Example:
String  = BANANA
Kevin's vowel beginning word = ANA
Here, ANA occurs twice in BANANA. Hence, Kevin will get 2 Points.

For better understanding, see the image below:

banana.png

Your task is to determine the winner of the game and their score.

Function Description

Complete the minion_game in the editor below.

minion_game has the following parameters:

string string: the string to analyze
Prints

string: the winner's name and score, separated by a space on one line, or Draw if there is no winner"""

def minongame(mystr):

    mystr = list(mystr)

    vowelscore = 0
    constonantscore = 0
    for i in range(len(mystr)):
        vowelflg = False
        #char = mystr[i]

        if mystr[i] in 'AEIOU':
            vowelflg = True

        
        for j in range(i,len(mystr)):
            #print(f'char: {char}')
            if vowelflg == True:
                #char = char+mystr[j]
                vowelscore +=1
                #print({vowelscore})
            else:
                #char = char+mystr[j]
                constonantscore +=1
                #print({constonatscore})

    if vowelscore > constonantscore:
        return vowelscore
    elif vowelscore <constonantscore:
        return constonantscore
    elif vowelscore == constonantscore:
        return 0
    #print(f'vowelscore: {vowelscore} constonatscore: {constonantscore}')

def minion_game_optimised(string):
    vowels = 'AEIOU'
    kevin_score = 0
    stuart_score = 0
    length = len(string)
    
    for i in range(length):
        if string[i] in vowels:
            kevin_score += length - i
        else:
            stuart_score += length - i
            
    if kevin_score > stuart_score:
        print(f"Kevin {kevin_score}")
    elif stuart_score > kevin_score:
        print(f"Stuart {stuart_score}")
    else:
        print("Draw")

minongame("BANANA")
minion_game_optimised("BANANA")