There is an access log file at `/app/access.log`. Your job is to analyze the traffic and produce a JSON summary report saved to `/app/report.json`.

The report must contain exactly these three fields:
1. `total_requests`: the total number of lines in the log (integer).
2. `unique_ips`: the count of distinct client IP addresses (integer).
3. `top_path`: the most frequently requested URL path (string). If there is a tie, any of the tied paths is acceptable.

Success criteria:
1. `/app/report.json` exists and is valid JSON.
2. The JSON object contains the keys `total_requests`, `unique_ips`, and `top_path`.
3. `total_requests` equals the total number of log entries in `/app/access.log`.
4. `unique_ips` equals the number of unique source IP addresses in the log.
5. `top_path` equals the URL path that appears most often in the log.
