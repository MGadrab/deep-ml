import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    a=np.array(matrix)
    ax = 0
    if mode == 'row':
        ax = 1
    means = np.mean(a, axis=ax)
    return means