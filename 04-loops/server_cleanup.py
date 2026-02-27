# Scenario: You need to clean up old files on multiple servers, but skip the production server.

servers = ["dev_server", "staging-server", "production-server", "test-server"]

for server in servers:
    if server != "production-server":
        print(f"Cleaning up old files on {server}")
        print(f"Cleanup completed on {server}")