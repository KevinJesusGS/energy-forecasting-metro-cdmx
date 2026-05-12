from src.load_data import load_data
from src.preprocessing import prepare_time_series
from src.visualization import plot_time_series
from src.decomposition import (
    decompose_series,
    adf_test,
    plot_acf_pacf
)
from src.modeling import (
    difference_series,
    fit_arima,
    forecast_arima
)
from src.filters import (
    exponential_smoothing,
    hp_filter_series,
    butterworth_filter,
    kalman_filter_series,
    wiener_filter_series
)
from src.spectral_analysis import (
    plot_periodogram,
    plot_fft
)

# =========================
# CARGA DE DATOS
# =========================

df = load_data("data/data.xlsx")

energia_ts = prepare_time_series(df)

# =========================
# VISUALIZACIÓN
# =========================

plot_time_series(energia_ts)

# =========================
# DESCOMPOSICIÓN
# =========================

decompose_series(energia_ts)

adf_test(energia_ts)

plot_acf_pacf(energia_ts)

# =========================
# MODELADO ARIMA
# =========================

energia_diff = difference_series(energia_ts)

modelo_fit = fit_arima(energia_ts)

forecast_arima(energia_ts, modelo_fit)

# =========================
# ANÁLISIS ESPECTRAL
# =========================

plot_periodogram(energia_ts)

plot_fft(energia_ts)

# =========================
# FILTROS
# =========================

exponential_smoothing(energia_ts)

hp_filter_series(energia_ts)

butterworth_filter(energia_ts)

kalman_filter_series(energia_ts)

wiener_filter_series(energia_ts)