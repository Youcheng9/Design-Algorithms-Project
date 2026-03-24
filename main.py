import random
import time

from classical import classical_multiply
from divide_conquer import div_conq
from strassens import strassen_multiply


def createMatrix(n):
    matrix = []

    for i in range(n):
        tmp = []
        for j in range(n):
            tmp.append(random.randint(1,99))
        matrix.append(tmp)

    return matrix


def avgTime(function, A, B):
    times = []
    
    for i in range(10):
        start = time.time()
    
        function(A, B)
        
        end = time.time()
        
        elapsed = end - start
        times.append(elapsed)
    
    
    best = min(times)
    worst = max(times)
    total = sum(times)
    avg = (total - best - worst) / (10-2)
    
    return avg


def main():
    random.seed(42)
    
    n = 1024
    
    A = createMatrix(n)
    B = createMatrix(n)
    
    print(f"Matrix A: {A}")
    print(f"Matrix B: {B}\n")
    
    classical_avg = avgTime(classical_multiply, A, B)
    div_n_conq = avgTime(div_conq, A, B)
    strass = avgTime(strassen_multiply, A, B)
    
    
    print("---------------------------")
    print("Classical Average Runtime: \n")
    print(classical_avg)
    
    
    print("---------------------------")
    print("Divide and Conquer Average Runtime: \n")
    print(div_n_conq)
    
    print("---------------------------")
    print("Strassens Average Runtime: \n")
    print(strass)
    
    
if __name__ == '__main__':
    start = time.time()
    main()
    end= time.time()
    print(f"Total program runtime: {end-start}")