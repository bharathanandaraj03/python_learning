"""A non-empty array A consisting of N integers is given. The consecutive elements of array A represent consecutive cars on a road.

Array A contains only 0s and/or 1s:

0 represents a car traveling east,
1 represents a car traveling west.
The goal is to count passing cars. We say that a pair of cars (P, Q), where 0 ≤ P < Q < N, is passing when P is traveling to the east and Q is traveling to the west.

For example, consider array A such that:

  A[0] = 0
  A[1] = 1
  A[2] = 0
  A[3] = 1
  A[4] = 1
We have five pairs of passing cars: (0, 1), (0, 3), (0, 4), (2, 3), (2, 4)."""

def passingcars(A):
    count = 0
    for i in range(len(A)):
        index = i
        if A[i] ==0 :
            for j in range(i+1,len(A)):
                if A[j] ==1:
                    print(f"Passing car {i, A[j]}")
                    count += 1
    return count

def passingcarsoptmized(A):
    east_cars = 0
    passing_pairs = 0

    for car in A:
        if car == 0:
            east_cars += 1
        else:  # car == 1
            passing_pairs += east_cars
            if passing_pairs > 1_000_000_000:
                return -1

    return passing_pairs

passingcars([0,1,0,1,1])