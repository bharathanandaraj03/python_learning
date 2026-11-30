def perm_check(A):
    n = len(A)
    # Must contain n distinct elements, and the largest cannot exceed n
    # (Also guard against elements < 1 if negative/zero inputs are possible)
    if len(set(A)) == n and max(A) == n and min(A) == 1:
        return 1
    return 0

a = [1,2,4,2,5,6,7]
print(perm_check(a))