def sec_lar(n):
    first = second = float("-inf")
    if len(n) <2:

        return None
    for i in n:
        if i > first:
            second = first
            first = i
        
        elif i > second and i != first:
            second = i
    
    return second



n = [1,2,3,4,5,6,6]
print(sec_lar(n))