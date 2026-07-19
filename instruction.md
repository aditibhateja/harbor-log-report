There is an access log in the working directory at `/app/access.log`. Analyze the traffic and summarize the statistics.

Save your findings to a JSON file at `/app/report.json` with the following structure:
1. `total_requests`: An integer containing the total number of HTTP requests in the log.
2. `unique_ips`: An integer containing the total number of unique client IP addresses.
3. `top_path`: A string containing the most frequently requested path/URI.
