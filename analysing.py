def general_statistics(df):
    return {
        "total_requests": len(df),
        "unique_hosts": df["host"].nunique(),
        "unique_urls": df["url"].nunique(),
        "average_response_size": df["size"].mean(),
        "largest_response_size": df["size"].max(),
        "smallest_response_size": df["size"].min(),
    }


def status_analysis(df):
    return {
        "distribution": df["status"].value_counts(),
        "unique_status_codes": df["status"].nunique(),
        "percentages": (df["status"].value_counts(normalize=True) * 100).round(2),
    }


def method_analysis(df):
    return {
        "distribution": df["method"].value_counts(),
        "unique_methods": df["method"].nunique(),
    }


def host_analysis(df):
    host_counts = df["host"].value_counts()

    return {
        "unique_hosts": df["host"].nunique(),
        "top_10": host_counts.head(10),
        "most_active_host": host_counts.idxmax(),
        "most_active_requests": host_counts.max(),
}
    

def url_analysis(df):
    url_counts = df["url"].value_counts()

    return {
        "unique_urls": df["url"].nunique(),
        "top_10": url_counts.head(10),
    }


def hour_analysis(df):
    hour_counts = df["hour"].value_counts()

    return {
        "hour_counts": hour_counts.sort_index(),
        "busiest_hour": hour_counts.idxmax(),
        "busiest_requests": hour_counts.max(),
        "least_busy_hour": hour_counts.idxmin(),
        "least_busy_requests": hour_counts.min(),
    }


def print_report(df):
    """ Generates and prints a complete analysis report from the parsed web log data."""

    SEPARATOR = "=" * 50

    general = general_statistics(df)
    status = status_analysis(df)
    method = method_analysis(df)
    host = host_analysis(df)
    url = url_analysis(df)
    hour = hour_analysis(df)

    print(SEPARATOR)
    print("GENERAL STATISTICS")
    print(SEPARATOR)
    print(f"Total Requests: {general['total_requests']}")
    print(f"Unique Hosts: {general['unique_hosts']}")
    print(f"Unique URLs: {general['unique_urls']}")
    print(f"Average Response Size: {general['average_response_size']:.2f} bytes")
    print(f"Largest Response Size: {general['largest_response_size']}")
    print(f"Smallest Response Size: {general['smallest_response_size']}")

    print("\n" + SEPARATOR)
    print("STATUS CODE ANALYSIS")
    print(SEPARATOR)
    print(status["distribution"])
    print(f"\nUnique Status Codes: {status['unique_status_codes']}")

    print("\nStatus Code Percentages:")
    for code, percent in status["percentages"].items():
        print(f"{code:<4}: {percent:>6.2f}%")

    print("\n" + SEPARATOR)
    print("HTTP METHOD ANALYSIS")
    print(SEPARATOR)
    print(method["distribution"])
    print(f"\nUnique Methods: {method['unique_methods']}")

    print("\n" + SEPARATOR)
    print("HOST ANALYSIS")
    print(SEPARATOR)
    print(f"Unique Hosts: {host['unique_hosts']}")
    print("\nTop 10 Hosts:")
    print(host["top_10"])
    print(f"\nMost Active Host: {host['most_active_host']}")
    print(f"Requests: {host['most_active_requests']}")

    print("\n" + SEPARATOR)
    print("URL ANALYSIS")
    print(SEPARATOR)
    print(f"Unique URLs: {url['unique_urls']}")
    print("\nTop 10 URLs:")
    print(url["top_10"])

    print("\n" + SEPARATOR)
    print("HOUR ANALYSIS")
    print(SEPARATOR)
    print(f"Busiest Hour: {hour['busiest_hour']}")
    print(f"Requests: {hour['busiest_requests']}")
    print(f"\nLeast Busy Hour: {hour['least_busy_hour']}")
    print(f"Requests: {hour['least_busy_requests']}")
    print("\nRequests Per Hour:")
    print(hour["hour_counts"])