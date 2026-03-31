from collections import defaultdict
from logs_generator import *

def log_analyzer():
    failed_counts = defaultdict(int)
    limit = 5

    for log in all_logs:
        if log["EventID"] == 4625:
            ip = log["IP"]
            failed_counts[ip] += 1

    for ip in failed_counts:
        if failed_counts[ip] > limit:
            print(f"\nWykryto możliwy atak Brute Force z IP: {ip} konto {log['User']}")
            print(f"Powód: {failed_counts[ip]} nieudanych prób logowania")

    return "Analiza zakończona"

log_analyzer()