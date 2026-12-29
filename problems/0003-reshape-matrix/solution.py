import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    A = np.array(a)
    if A.size != new_shape[0] * new_shape[1]:
        return []
    reshaped_matrix = A.reshape(new_shape)
    reshaped_matrix = reshaped_matrix.tolist()
    return reshaped_matrix