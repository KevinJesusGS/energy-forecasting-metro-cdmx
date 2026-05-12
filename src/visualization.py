import matplotlib.pyplot as plt
import seaborn as sns

from src.utils import create_images_dir

def plot_time_series(ts):

    create_images_dir()

    plt.figure(figsize=(12, 5))

    sns.lineplot(
        x=ts.index,
        y=ts.values
    )

    plt.title("Serie de Tiempo - Consumo de Energía")

    plt.xlabel("Fecha")

    plt.ylabel("Energía")

    plt.grid(True)

    plt.tight_layout()

    plt.savefig(
        "images/time_series.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()