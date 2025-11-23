import numpy as np

def encrypt_message(message: np.array, key_matrix: np.array) -> np.array:
    message_vector = np.array([ord(char) for char in message])
    eigenvalues, eigenvectors = np.linalg.eig(key_matrix)
    diagonalized_key_matrix = np.dot(np.dot(eigenvectors, np.diag(eigenvalues)), np.linalg.inv(eigenvectors))
    encrypted_vector = np.dot(diagonalized_key_matrix, message_vector)
    return encrypted_vector


def decrypt_message(encrypted_vector: np.array, key_matrix: np.ndarray) -> np.ndarray:
    eigenvalues, eigenvectors = np.linalg.eig(key_matrix)
    inverse_key_matrix = eigenvectors @ np.diag(1/eigenvalues) @ np.linalg.inv(eigenvectors)

    if np.isinf(inverse_key_matrix).any():
        print("Broken key matrix.. The inverse doesn't exist")
        return np.empty(0)

    message = inverse_key_matrix @ encrypted_vector

    if np.allclose(message.imag, 0):
        message_real = message.real
    else:
        print("Imaginary part is to big, something went wrong...")
        return np.empty(0)
    if np.allclose(message_real, np.round(message_real)):
        message_int = np.round(message_real).astype(int)
    else:
        print("Fractional part is to big, something went wrong...")
        return np.empty(0)

    return np.array([chr(char) for char in message_int])


original_message = "I love linear algebra!"
key_matrix = np.random.randint(0, 256, (len(original_message), len(original_message)))

encrypted = encrypt_message(original_message, key_matrix)
print(f"Зашифрований вектор: {encrypted}")

decrypted = decrypt_message(encrypted, key_matrix)
print(f"Розшифроване повідомлення: {''.join(map(str, decrypted))}")