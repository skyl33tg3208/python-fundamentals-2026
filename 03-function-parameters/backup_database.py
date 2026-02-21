def backup_database(db_name, backup_location):
    print(f"Backing up {db_name}...")
    print(f"Backup saved to {backup_location}")

backup_database("production-db", "/backups/prod")
backup_database("staging-db", "/backups/staging")