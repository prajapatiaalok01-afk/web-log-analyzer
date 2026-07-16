import time
from refining_data import refine_data
from analysing import print_report
from visualization import (
    status_graph,
    url_graph,
    protocol_graph,
    host_graph,
    time_graph
)



def main():
    SEPARATOR = "=" * 60

    print(SEPARATOR)
    print("WEB LOG ANALYZER")
    print(SEPARATOR)
    print()

    total_start = time.perf_counter()

    print("Loading log file...")
    start = time.perf_counter()
    df = refine_data()
    print(f"✓ Loading & parsing completed in {time.perf_counter() - start:.2f}s")

    print()
    print("Running analysis...")
    start = time.perf_counter()
    print_report(df)
    print(f"✓ Analysis completed in {time.perf_counter() - start:.2f}s")

    print()
    print("Generating graphs...")
    start = time.perf_counter()
    status_graph(df)
    url_graph(df)
    protocol_graph(df)
    host_graph(df)
    time_graph(df)
    print(f"✓ Graphs generated in {time.perf_counter() - start:.2f}s")

    print()
    print("Graphs saved to 'graphs/' folder.")
    print(SEPARATOR)
    print(f"Total runtime: {time.perf_counter() - total_start:.2f}s")
    print("Analysis completed successfully!")
    print(SEPARATOR)

if __name__ == "__main__":
    main()