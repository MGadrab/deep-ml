import numpy as np

def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:
    a=np.array(matrix)
    axis= 0
    if mode == 'row':
        axis = 1
    means = np.mean(a, axis=axis)
    return means