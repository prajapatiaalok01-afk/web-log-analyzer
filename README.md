## Sample Output

```text
============================================================
WEB LOG ANALYZER
============================================================

Loading log file...
Skipped 2786 malformed log entries.
✓ Loading & parsing completed in 14.11s

GENERAL STATISTICS
--------------------------------------------------
Total Requests: 1,567,112
Unique Hosts: 74,948
Unique URLs: 15,647
Average Response Size: 17,095.60 bytes

STATUS CODE ANALYSIS
--------------------------------------------------
200 : 89.10%
304 :  8.56%
302 :  1.69%
404 :  0.63%

Generating graphs...
✓ Graphs generated in 2.66s

Total runtime: 18.65s
```

## Generated Graphs

### Protocol Distribution

Shows the distribution of HTTP protocol versions found in the log dataset.

![Protocol Distribution](graphs/protocol_distribution_graph.png)

### Requests Per Hour

Shows the number of HTTP requests received during each hour of the day.

![Requests Per Hour](graphs/requests_per_hour.png)

### Status Code Distribution

Shows the frequency of HTTP status codes returned by the server.

![Status Code Distribution](graphs/status_distribution_graph.png)

### Top 10 Hosts

Displays the ten client hosts that generated the highest number of requests.

![Top 10 Hosts](graphs/top_10_hosts.png)

### Top Requested URLs

Displays the most frequently requested URLs in the web server logs.

![Top Requested URLs](graphs/top_requested_urls.png)