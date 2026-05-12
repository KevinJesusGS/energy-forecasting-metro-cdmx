import pandas as pd

month_map = {
    "Enero": "01",
    "Febrero": "02",
    "Marzo": "03",
    "Abril": "04",
    "Mayo": "05",
    "Junio": "06",
    "Julio": "07",
    "Agosto": "08",
    "Septiembre": "09",
    "Octubre": "10",
    "Noviembre": "11",
    "Diciembre": "12"
}

def prepare_time_series(df):

    df["Mes_Num"] = df["Mes"].map(month_map)

    df["Fecha_Completa"] = pd.to_datetime(
        df["Fecha"].astype(str)
        + "-"
        + df["Mes_Num"]
        + "-01"
    )

    df = df.set_index("Fecha_Completa")

    df = df.sort_index()

    return df["Energía"]