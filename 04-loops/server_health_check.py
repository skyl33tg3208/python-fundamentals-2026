# Server Health Check (For Loop)

servers = ["web-server-01", "web-server-02", "db-sever-01",  "api-sever-01"]

for server in servers:
    print(f"Pinging {server}...")
    print(f"{server} is up and running...")
    print(f"---")


