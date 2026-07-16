"unique_hosts": df["host"].nunique(),
        "top_10": host_counts.head(10),
        "most_active_host": host_counts.idxmax(),
        "most