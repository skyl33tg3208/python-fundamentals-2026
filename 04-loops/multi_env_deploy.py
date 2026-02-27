# Multi-Environment Deploy (For Loop with Multiple Lists)

environments = ["development", "staging", "production"]
regions = ["us-east-1", "us-west-2", "eu-west-1"]

for env in environments:
    print(f"Deploying to {env} environment...")
    for region in regions:
        print(f"  → Deploying to {region}")
    print("---")