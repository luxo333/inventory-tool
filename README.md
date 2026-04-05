# Windows Inventory Tool

A lightweight Windows system inventory and health check tool built with Python.

## Features

- Display system information
- Save reports to TXT and JSON
- Run a basic health check
- Simple terminal menu interface

## System Information Collected

- Computer name
- Username
- Operating system
- Local IP address
- CPU core count
- CPU usage
- Total RAM
- RAM usage
- Total disk space
- Free disk space
- Disk usage percentage

## Health Check

The tool performs simple checks for:

- High CPU usage
- High RAM usage
- High disk usage

## Technologies Used

- Python
- psutil

## How to Run

1. Clone the repository
2. Create and activate a virtual environment
3. Install dependencies
4. Run the script

```bash
pip install -r requirements.txt
py inventory.py