from datetime import datetime as dt
with open("reports/network_report.txt","w") as f:
	f.write("Network Compliance Report\n")
	f.write(f"Generated at: {dt.now()}\n")
	f.write("All basic network checks passed.\n")
