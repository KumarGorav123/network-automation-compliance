#!/bin/bash

echo "Starting Network Automation Project...."

python3 python/network_discovery.py
python3 python/subnet_validator.py

ansible-playbook -i inventory/hosts.ini ansible/site.yml

python3 python/compliance_report.py

echo "Project completed. Check reports folder."
