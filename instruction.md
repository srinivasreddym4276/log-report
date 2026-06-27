Analyze the Apache-style access log located at /app/access.log.

Create a JSON report at /app/report.json.

The report must contain the following fields:

- total_requests: total number of requests in the log.
- unique_ips: number of unique client IP addresses.
- top_path: the most frequently requested path.

Success criteria:

1. Create the output file at /app/report.json.
2. The output must be valid JSON.
3. Include the keys total_requests, unique_ips, and top_path.
4. The values must accurately represent the contents of /app/access.log.

You have 120 seconds to complete the task.