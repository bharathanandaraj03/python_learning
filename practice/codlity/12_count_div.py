"""
Write a function:

class Solution { public int solution(int A, int B, int K); }

that, given three integers A, B and K, returns the number of integers within the range [A..B] that are divisible by K, i.e.:

{ i : A ≤ i ≤ B, i mod K = 0 }

For example, for A = 6, B = 11 and K = 2, your function should return 3, because there are three numbers divisible by 2 within the range [6..11], namely 6, 8 and 10.

Write an efficient algorithm for the following assumptions:

A and B are integers within the range [0..2,000,000,000];
K is an integer within the range [1..2,000,000,000];
A ≤ B.
"""

def countdiv(A,B,K):
    count= 0
    if A < B and B >0 and K>0:
        for i in range(A,B+1):
            if i%K ==0:
                count +=1
    else:
        return 0
    return count

def coundivoptimized(A,B,K):
    return (B // K) - ((A - 1) // K)

print(countdiv(6,11,2))
print(countdiv(0, 0, 11))
print(countdiv(6, 6, 2))  # 1 (6)
print(coundivoptimized(0, 2_000_000_000, 1))