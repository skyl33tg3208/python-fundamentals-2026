# Scenario: You have log entries and need to process only ERROR messages.

log_errors = ["INFO: Server started", "ERROR: Database connection failed", "WARNING: High CPU", "ERROR: Disk full", "INFO: Backup complete"]

for log in log_errors:
    if "ERROR" in log:
        print(f"ALERT: {log}")