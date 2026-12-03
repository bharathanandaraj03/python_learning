"""
Mr. Vincent works in a door mat manufacturing company. One day, he designed a new door mat with the following specifications:

Mat size must be X. ( is an odd natural number, and  is  times .)
The design should have 'WELCOME' written in the center.
The design pattern should only use |, . and - characters.
Sample Designs

    Size: 7 x 21 
    ---------.|.---------
    ------.|..|..|.------
    ---.|..|..|..|..|.---
    -------WELCOME-------
    ---.|..|..|..|..|.---
    ------.|..|..|.------
    ---------.|.---------
    
    Size: 11 x 33
    ---------------.|.---------------
    ------------.|..|..|.------------
    ---------.|..|..|..|..|.---------
    ------.|..|..|..|..|..|..|.------
    ---.|..|..|..|..|..|..|..|..|.---
    -------------WELCOME-------------
    ---.|..|..|..|..|..|..|..|..|.---
    ------.|..|..|..|..|..|..|.------
    ---------.|..|..|..|..|.---------
    ------------.|..|..|.------------
    ---------------.|.---------------
Input Format

A single line containing the space separated values of  and .

Constraints

Output Format

Output the design pattern.

Sample Input

9 27
Sample Output

------------.|.------------
---------.|..|..|.---------
------.|..|..|..|..|.------
---.|..|..|..|..|..|..|.---
----------WELCOME----------
---.|..|..|..|..|..|..|.---
------.|..|..|..|..|.------
---------.|..|..|.---------
------------.|.------------
"""
def pyramid_mat(N,M):
    mid = int(N/2)+1
    print(mid)
    for i in range(1,N+1):
        
        if i== mid:
            spaces = "-" * ((M-7)//2)
            print(f"{spaces}WELCOME{spaces}")
            break
        else:
            stars = ".|." * (2*i-1)
            spaces = "-" * ((M-len(stars))//2)
            print(f"{spaces}{stars}{spaces}")
    for j in range(int(N/2),0,-1):
        stars = ".|." * (2*j-1)
        spaces = "-" * ((M-len(stars))//2)
        print(f"{spaces}{stars}{spaces}")

def pyramid(N):
    for i in range(N):
        space = " " * (N-i)
        stars = "*" * (2*i-1)
        print(space+stars+space)
pyramid_mat(7,21)
pyramid(5)