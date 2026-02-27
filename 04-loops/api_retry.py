# Scenario: An API call failed. You need to retry it up to 5 times before giving up.

retry_count = 0
max_attempts = 5

while retry_count < max_attempts:
    retry_count += 1
    print(f"Attempt {retry_count}: Calling API")
    print(f"API call failed. Retrying...")

print(f"Max retries reached. Giving up.")