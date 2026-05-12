import matplotlib.pyplot as plt

from statsmodels.tsa.seasonal import seasonal_decompose
from statsmodels.tsa.stattools import adfuller
from statsmodels.graphics.tsaplots import plot_acf, plot_pacf

from src.utils import create_images_dir

def decompose_series(ts):

    create_images_dir()

    decomposition = seasonal_decompose(
        ts,
        model='additive',
        period=12
    )

    decomposition.plot()

    plt.suptitle(
        "Descomposición de la Serie",
        fontsize=14
    )

    plt.tight_layout()

    plt.savefig(
        "images/decomposition.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

def adf_test(ts):

    result = adfuller(ts.dropna())

    output = f"""
ADF Statistic: {result[0]:.4f}
p-value: {result[1]:.4f}
"""

    print(output)

    with open(
        "results/adf_results.txt",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(output)
        
    print("\n=== Prueba ADF ===")

    print(f"ADF Statistic: {result[0]:.4f}")

    print(f"p-value: {result[1]:.4f}")

def plot_acf_pacf(ts):

    create_images_dir()

    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)

    plot_acf(
        ts.dropna(),
        lags=40,
        ax=plt.gca()
    )

    plt.title("ACF")

    plt.subplot(1, 2, 2)

    plot_pacf(
        ts.dropna(),
        lags=40,
        ax=plt.gca(),
        method='ywm'
    )

    plt.title("PACF")

    plt.tight_layout()

    plt.savefig(
        "images/acf_pacf.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()