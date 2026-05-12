import matplotlib.pyplot as plt

import numpy as np

from scipy.signal import periodogram
from scipy.fft import fft

from src.utils import create_images_dir

def plot_periodogram(ts):

    create_images_dir()

    frequencies, power = periodogram(
        ts.dropna()
    )

    plt.figure(figsize=(10, 4))

    plt.plot(
        frequencies,
        power
    )

    plt.title("Periodograma")

    plt.xlabel("Frecuencia")

    plt.ylabel("Potencia")

    plt.grid()

    plt.tight_layout()

    plt.savefig(
        "images/periodogram.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

def plot_fft(ts):

    create_images_dir()

    fft_vals = fft(
        ts.dropna()
    )

    plt.figure(figsize=(10, 4))

    plt.plot(np.abs(fft_vals))

    plt.title("Transformada de Fourier")

    plt.xlabel("Frecuencia")

    plt.ylabel("Magnitud")

    plt.grid()

    plt.tight_layout()

    plt.savefig(
        "images/fft.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()