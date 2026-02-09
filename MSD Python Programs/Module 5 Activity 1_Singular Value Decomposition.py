import numpy as np
import matplotlib.pyplot as plt

def plot_from_origin(axis, vector_set, color, label=None):
    """
    Plots vectors as arrows starting from the origin.
    This function is intentionally kept simple to focus
    on the geometry rather than plotting details.
    """
    origins = np.zeros((vector_set.shape[1], 2))

    axis.quiver(
        origins[:, 0], origins[:, 1],
        vector_set[0, :], vector_set[1, :],
        angles='xy',
        scale_units='xy',
        scale=1,
        color=color,
        width=0.01,
        label=label
    )

def show_svd_transformation(A):
    """
    Visualizes how matrix A acts on vectors and how
    this action can be explained using SVD.
    """

    # Select simple vectors so changes are easy to observe
    input_vectors = np.array([
        [1, 0],
        [0, 1],
        [1, 1]
    ]).T

    # Apply the matrix directly
    output_vectors = A @ input_vectors

    # Decompose A into U, Σ, and Vᵀ
    U, s, Vt = np.linalg.svd(A, full_matrices=False)
    Sigma = np.diag(s)

    # Create side-by-side plots
    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    # -------- Input space --------
    axes[0].set_title("Original Vector Space")
    plot_from_origin(axes[0], input_vectors, 'blue', 'Input vectors')
    plot_from_origin(axes[0], Vt.T, 'green', 'Right singular vectors (V)')
    axes[0].axhline(0, color='black', linewidth=0.5)
    axes[0].axvline(0, color='black', linewidth=0.5)
    axes[0].set_aspect('equal')
    axes[0].set_xlim(-2, 2)
    axes[0].set_ylim(-2, 2)
    axes[0].legend()

    # -------- Scaling effect --------
    axes[1].set_title("Scaling by Singular Values")
    scaled = Sigma @ Vt
    plot_from_origin(axes[1], scaled, 'orange', 'Scaled directions')
    axes[1].axhline(0, color='black', linewidth=0.5)
    axes[1].axvline(0, color='black', linewidth=0.5)
    axes[1].set_aspect('equal')
    axes[1].set_xlim(-3, 3)
    axes[1].set_ylim(-3, 3)
    axes[1].legend()

    # -------- Output space --------
    axes[2].set_title("Final Transformed Space")
    plot_from_origin(axes[2], output_vectors, 'red', 'A × vectors')
    plot_from_origin(axes[2], U[:, :2], 'purple', 'Left singular vectors (U)')
    axes[2].axhline(0, color='black', linewidth=0.5)
    axes[2].axvline(0, color='black', linewidth=0.5)
    axes[2].set_aspect('equal')
    axes[2].set_xlim(-3, 3)
    axes[2].set_ylim(-3, 3)
    axes[2].legend()

    plt.tight_layout()
    plt.show()

# Given matrix
A = np.array([
    [1, 0],
    [0, 1],
    [1, 1]
])

# Execute visualization
show_svd_transformation(A)
