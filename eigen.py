import numpy as np


def get_eigen_values_vectors(A: np.ndarray) -> (np.ndarray, np.ndarray):
    values, vectors = np.linalg.eig(A)

    mask = np.abs(values.imag) < 1e-10

    values_real = values[mask]
    vectors_real = vectors[:, mask]

    values_real = values_real.real
    vectors_real = vectors_real.real

    for value, vector in zip(values_real, vectors_real):
        a_mult_v = A @ vectors_real
        lambda_mult_v = value * vector

        if a_mult_v != lambda_mult_v:
            raise ValueError(f"Something went wrong.. Av != λv \n v = {vector}, λ = {value}")





