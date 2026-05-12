import pandas as pd

import matplotlib.pyplot as plt

from scipy.signal import (
    butter,
    filtfilt,
    wiener
)

from statsmodels.tsa.filters.hp_filter import hpfilter

from pykalman import KalmanFilter

def exponential_smoothing(ts):

    smoothed = ts.ewm(
        span=12
    ).mean()

    plt.figure(figsize=(12, 5))

    plt.plot(ts, label="Original")

    plt.plot(smoothed, label="EWMA")

    plt.legend()

    plt.grid()

    plt.savefig(
        "images/exponential_smoothing.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

def hp_filter_series(ts):

    cycle, trend = hpfilter(
        ts,
        lamb=129600
    )

    plt.figure(figsize=(12, 5))

    plt.plot(ts, label="Original")

    plt.plot(trend, label="HP Trend")

    plt.legend()

    plt.grid()

    plt.savefig(
        "images/hp_filter.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

def butterworth_filter(ts):

    fs = 1

    cutoff = 1 / 48

    nyq = 0.5 * fs

    normal_cutoff = cutoff / nyq

    b, a = butter(
        5,
        normal_cutoff,
        btype='low'
    )

    filtered = filtfilt(
        b,
        a,
        ts.values
    )

    plt.figure(figsize=(12, 5))

    plt.plot(ts, label="Original")

    plt.plot(
        ts.index,
        filtered,
        label="Butterworth"
    )

    plt.legend()

    plt.grid()

    plt.savefig(
        "images/butterworth_filter.png",
        dpi=300,
        bbox_inches="tight"
    )
    
    plt.show()

def kalman_filter_series(ts):

    kf = KalmanFilter(
        initial_state_mean=ts.iloc[0],
        n_dim_obs=1
    )

    state_means, _ = kf.em(
        ts.values,
        n_iter=10
    ).filter(ts.values)

    plt.figure(figsize=(12, 5))

    plt.plot(ts, label="Original")

    plt.plot(
        ts.index,
        state_means,
        label="Kalman"
    )

    plt.legend()

    plt.grid()

    plt.savefig(
        "images/kalman_filter.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()

def wiener_filter_series(ts):

    filtered = wiener(ts)

    plt.figure(figsize=(12, 5))

    plt.plot(ts, label="Original")

    plt.plot(
        ts.index,
        filtered,
        label="Wiener"
    )

    plt.legend()

    plt.grid()

    plt.savefig(
        "images/wiener_filter.png",
        dpi=300,
        bbox_inches="tight"
    )
    plt.show()

