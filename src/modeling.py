import matplotlib.pyplot as plt

from statsmodels.tsa.arima.model import ARIMA

from src.utils import create_images_dir

def difference_series(ts):

    return ts.diff().dropna()

def fit_arima(ts):

    model = ARIMA(
        ts,
        order=(1, 1, 1)
    )

    model_fit = model.fit()

    print(model_fit.summary())

    with open(
        "results/arima_summary.txt",
        "w",
        encoding="utf-8"
    ) as f:

        f.write(str(model_fit.summary()))

    return model_fit

def forecast_arima(ts, model_fit):

    create_images_dir()

    pred = model_fit.get_forecast(steps=12)

    pred_ci = pred.conf_int()

    forecast_df = pred.predicted_mean.to_frame(
        name="forecast"
    )

    forecast_df.to_csv(
        "results/forecast.csv"
    )
    
    plt.figure(figsize=(12, 5))

    plt.plot(ts, label="Observado")

    plt.plot(
        pred.predicted_mean,
        label="Pronóstico",
        color="red"
    )

    plt.fill_between(
        pred_ci.index,
        pred_ci.iloc[:, 0],
        pred_ci.iloc[:, 1],
        color="pink",
        alpha=0.3
    )

    plt.title("Pronóstico ARIMA")

    plt.legend()

    plt.grid()

    plt.tight_layout()

    plt.savefig(
        "images/arima_forecast.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

