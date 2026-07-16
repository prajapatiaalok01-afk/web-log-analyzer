import pandas as pd
from framing_data import load_logs


def refine_data():
    logs = load_logs("real_world_data.log")

    df = pd.DataFrame(logs)

    df["status"] = df["status"].astype(int)
    df["size"] = pd.to_numeric(df["size"], errors="coerce").fillna(0).astype(int)
    df["date_time"] = pd.to_datetime(
        df["date_time"],
        format="%d/%b/%Y:%H:%M:%S %z"
    )

    df["hour"] = df["date_time"].dt.hour
    df["day"] = df["date_time"].dt.day
    df["month"] = df["date_time"].dt.month_name()

    return df