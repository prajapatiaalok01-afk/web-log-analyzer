import re

LOG_PATTERN = re.compile(
    r'^(?P<host>\S+)\s'
    r'\S+\s\S+\s'
    r'\[(?P<date_time>[^\]]+)\]\s'
    r'"(?P<method>[A-Z]+)\s'
    r'(?P<url>.*?)\s'
    r'(?P<protocol>HTTP/\d\.\d)"\s'
    r'(?P<status>\d{3})\s'
    r'(?P<size>\d+|-)'
)


def parse_log(line):
    match = LOG_PATTERN.match(line)

    if not match:
        return None

    data = match.groupdict()

    if data["size"] == "-":
        data["size"] = 0
    else:
        data["size"] = int(data["size"])

    return data


def load_logs(filename):
    logs = []
    bad_lines = 0

    with open(filename, "r") as file:
        for line in file:
            parsed = parse_log(line)

            if parsed is None:
                bad_lines += 1
                continue

            logs.append(parsed)

    print(f"Skipped {bad_lines} malformed log entries.")
    return logs