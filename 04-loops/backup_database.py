# Scenario: You need to backup 4 databases every night

databases = ["users_db", "orders_db", "products_db", "analytics_db"]

for database in databases:
    print(f"Backing up {database}...")
    print(f"Backup completed for {database}")
    print(f"---")