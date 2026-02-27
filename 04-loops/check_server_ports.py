# Scenario: You need to check if specific ports are open on a server. Added in checking if the port is even/odd and using that to simulate open/closed status

port_numbers = [80, 443, 8080, 3306, 5432]

for port_number in port_numbers:
    print(f"Checking port {port_number}")
    if port_number % 2 == 0:
        print(f"Port {port_number} is open")
    else:
        print(f"Port {port_number} is closed")