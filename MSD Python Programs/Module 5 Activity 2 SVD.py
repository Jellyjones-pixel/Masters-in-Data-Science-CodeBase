import numpy as np
import matplotlib.pyplot as plt
from PIL import Image

def read_and_prepare_image(path):
    """
    Reads an image from disk, converts it to grayscale,
    and rescales pixel intensities to [0, 1].
    """
    img = Image.open(path)
    gray_img = img.convert("L")
    return np.asarray(gray_img) / 255.0

def decompose_image(matrix):
    """
    Performs Singular Value Decomposition on the image matrix.
    The compact form is used to avoid unnecessary dimensions.
    """
    U, singular_vals, Vt = np.linalg.svd(matrix, full_matrices=False)
    return U, singular_vals, Vt

def rebuild_image(U, singular_vals, Vt, k):
    """
    Reconstructs the image using only the k most significant
    singular values and their corresponding vectors.
    """
    U_reduced = U[:, :k]
    S_reduced = np.diag(singular_vals[:k])
    Vt_reduced = Vt[:k, :]
    
    return U_reduced @ S_reduced @ Vt_reduced

def show_results(original, U, singular_vals, Vt, k_list):
    """
    Displays the original image, reconstructed images,
    and a plot of the singular value distribution.
    """
    plt.figure(figsize=(13, 8))

    # Display original image
    plt.subplot(2, len(k_list) + 1, 1)
    plt.imshow(original, cmap='gray')
    plt.title("Original")
    plt.axis('off')

    # Display reconstructions
    for idx, k in enumerate(k_list):
        approx = rebuild_image(U, singular_vals, Vt, k)
        plt.subplot(2, len(k_list) + 1, idx + 2)
        plt.imshow(approx, cmap='gray')
        plt.title(f"k = {k}")
        plt.axis('off')

    # Plot singular values
    plt.subplot(2, len(k_list) + 1, len(k_list) + 2)
    plt.plot(singular_vals, marker='o')
    plt.title("Singular Value Decay")
    plt.xlabel("Index")
    plt.ylabel("Magnitude")
    plt.grid(True)

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    # Load and preprocess the image
    image_data = read_and_prepare_image("sample_image.jpg")

    # Apply SVD
    U, s, Vt = decompose_image(image_data)

    # Reconstruction levels
    k_list = [10, 30, 60, 120]

    # Visual comparison
    show_results(image_data, U, s, Vt, k_list)
