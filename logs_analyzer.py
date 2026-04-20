from collections import defaultdict
from logs_generator import *

def log_analyzer():
    failed_counts = defaultdict(int)
    limit = 5

    for log in all_logs:
        if log["EventID"] == 4625:
            key = (log["IP"], log["User"])  #
            failed_counts[key] += 1

    for (ip, user), count in failed_counts.items():

        if count > limit:
            print(f"\nDetected possible Brute Force attack!")
            print(f"IP: {ip}")
            print(f"User: {user}")
            print(f"Failed attempts: {count}")

            if count > 10: # wypisane ważności alertu
                severity = "HIGH"
            else:
                severity = "MEDIUM"

            print(f"SEVERITY: {severity}")



if __name__ == "__main__":
    log_analyzer()