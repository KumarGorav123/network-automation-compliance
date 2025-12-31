import os
devices=['8.8.8.8','1.1.1.1']
print("Network Reachability Check\n")

for device in devices:
	response=os.system(f"ping -c 1 {device} > /dev/null 2>&1")
	if response == 0:
		print(f"{device} is reachable")
	else:
		print(f"{device} is unreachable")
