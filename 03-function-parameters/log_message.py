def log_message(level, message):
    print(f"[{level}] {message}")

log_message("INFO", "Server started successfully")
log_message("WARNING", "Disk usage at 80%")
log_message("ERROR", "Database connection failed")