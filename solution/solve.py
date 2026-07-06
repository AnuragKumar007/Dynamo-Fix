import json
import re
from collections import Counter
from pathlib import Path


LOG_PATH = Path("/app/access.log")
REPORT_PATH = Path("/app/report.json")
REQUEST_PATH_PATTERN = re.compile(
    r'"(?:GET|POST|PUT|DELETE|HEAD|PATCH) (\S+) '
)


def summarize_log(log_path):
    path_counts = Counter()
    client_ips = set()
    total_requests = 0

    with log_path.open() as log_file:
        for raw_line in log_file:
            line = raw_line.strip()
            if not line:
                continue

            total_requests += 1
            client_ips.add(line.split()[0])

            request = REQUEST_PATH_PATTERN.search(line)
            if request:
                path_counts[request.group(1)] += 1

    return {
        "total_requests": total_requests,
        "unique_ips": len(client_ips),
        "top_path": path_counts.most_common(1)[0][0],
    }


def main():
    report = summarize_log(LOG_PATH)

    with REPORT_PATH.open("w") as report_file:
        json.dump(report, report_file)

    print(f"wrote {REPORT_PATH}")


if __name__ == "__main__":
    main()
