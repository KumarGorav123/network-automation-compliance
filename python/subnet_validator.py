import ipaddress

ip="192.168.1.10/24"

network=ipaddress.ip_network(ip, strict=False)

print(f"Network Address: {network.network_address}")
print(f"Broadcast Address: {network.broadcast_address}")
print(f"Usable Hosts: {network.num_addresses - 2 }")

