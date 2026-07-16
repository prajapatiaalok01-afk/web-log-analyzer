import matplotlib.pyplot as plt

import os
os.makedirs("graphs", exist_ok=True)



def status_graph(df):
    status_counts = df["status"].value_counts()
    save_bar_chart(status_counts,"Status Code Distribution","Status","status_distribution_graph")


def url_graph(df):
    url_counts = df["url"].value_counts().head(10)

    save_bar_chart(url_counts,"Top 10 Requested URLs","URL","top_requested_urls")


def protocol_graph(df):
    protocol_counts = df["protocol"].value_counts()

    save_bar_chart(protocol_counts,"HTTP Protocol Distribution","protocol","protocol_distribution_graph")


def host_graph(df):
    host_counts = df["host"].value_counts().head(10)

    save_bar_chart(
        host_counts,
        "Top 10 Client Hosts",
        "Host",
        "top_10_hosts"
    )


def time_graph(df):
    hour_counts = df["hour"].value_counts().sort_index()
    save_bar_chart(hour_counts,"Requests Per Hour","Hour","requests_per_hour")


def save_bar_chart(data,title,xlabel,filename):
    data.plot(
    kind="bar",
    figsize=(14,7),
    color="steelblue",
    edgecolor="black")
    plt.grid(axis="y", linestyle="--", alpha=0.5)

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel("Number of Requests")
    plt.xticks(rotation=90)
    plt.tight_layout()

    plt.savefig(f"graphs/{filename}.png")
    plt.close()