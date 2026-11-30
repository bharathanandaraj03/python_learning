def frog_river_one(x,A):
    A = list(A)
    leaves = {}

    for seconds in range(len(A)):
        leaves[A[seconds]] = True
        print(f"Leaves len: {len(leaves)} x: {x}")
        if len(leaves) == int(x):
            return seconds
    return -1

print(frog_river_one(5,[1,3,1,4,2,3,5,4]))