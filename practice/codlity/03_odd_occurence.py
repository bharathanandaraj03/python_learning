"""A non-empty array A consisting of N integers is given. The array contains an odd number of elements, and each element of the array can be paired with another element that has the same value, except for one element that is left unpaired.

For example, in array A such that:

  A[0] = 9  A[1] = 3  A[2] = 9
  A[3] = 3  A[4] = 9  A[5] = 7
  A[6] = 9
the elements at indexes 0 and 2 have value 9,
the elements at indexes 1 and 3 have value 3,
the elements at indexes 4 and 6 have value 9,
the element at index 5 has value 7 and is unpaired.
"""
def odd_occurence_array(num):
    num.sort()
    print(num)
    #num.append(-1)

    for i in range(0,len(num)-1,2):
        if num[i] != num[i+1]:
                return num[i]
                break
    return num[-1]
    
num = [1,2,5,6,2,7,5,6,8,8,7,1,7]
#odd_occurence_array(num)
print(odd_occurence_array([1,2,5,6,2,7,5,6,8,8,7,1,7]))
print(odd_occurence_array([2,3,4,2,3]))
print(odd_occurence_array([-1,-2,3,1,2]))