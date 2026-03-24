def split(A):
    n = len(A)
    mid = n //2
    
    
    A00 = [row[:mid] for row in A[:mid]]
    A01 = [row[mid:] for row in A[:mid]]
    A10 = [row[:mid] for row in A[mid:]]
    A11 = [row[mid:] for row in A[mid:]]
    return A00, A01, A10, A11
        
def add(A, B):
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]
        
def div_conq(A, B):
    n = len(A)
    
    if n == 1:
        return [[A[0][0] * B[0][0]]]
    
    A00, A01, A10, A11 = split(A)
    B00, B01, B10, B11 = split(B)
    
    C00 = add(div_conq(A00, B00), div_conq(A01, B10))
    C01 = add(div_conq(A00, B01), div_conq(A01, B11))
    C10 = add(div_conq(A10, B00), div_conq(A11, B10))
    C11 = add(div_conq(A10, B01), div_conq(A11, B11))
    
    
    top = [C00[i] + C01[i] for i in range(len(C00))]
    bottom = [C10[i] + C11[i] for i in range(len(C10))]
    C = top + bottom
    return C



