def tape_equilibrium(num) :
    # Start with the split at index 1
    leftsum = num[1]
    rightsum = sum(num[1:])
    min_diff = abs(leftsum - rightsum)

    # Move the split point through all remaining valid positions
    for i in range(1, len(num) - 1):
        leftsum += num[i]
        rightsum -= num[i]
        
        current_diff = abs(leftsum - rightsum)
        if current_diff < min_diff:
            min_diff = current_diff

    return min_diff

print(tape_equilibrium([1,2,3,4,5]))