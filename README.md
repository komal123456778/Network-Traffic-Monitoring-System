# Network Traffic Monitoring System

A Flask-based web application that monitors and logs system network traffic, CPU usage, RAM usage, and other system metrics in real-time.

## Features

- Real-time system monitoring (CPU, RAM, disk usage)
- Network traffic tracking (bytes sent/received, active connections)
- Protocol detection (TCP, UDP, HTTP, HTTPS, DNS, etc.)
- Web interface for viewing historical data
- Automatic CSV logging every 5 minutes

## Prerequisites

- Python 3.6 or higher
- pip (Python package installer)

## Installation

1. Clone or download the project files to your local machine.

2. Install the required dependencies:

   ```
   pip install flask psutil
   ```

## Running the Application

1. Navigate to the project directory:

   ```
   cd path/to/network_traffic
   ```

2. Run the Flask application:

   ```
   python app.py
   ```

3. Open your web browser and go to:

   ```
   http://127.0.0.1:5000
   ```

The application will start monitoring your system and log data to CSV files in the `data/` folder.

## Usage

- The main page displays the web interface.
- Use the `/data` endpoint with a `date` parameter to retrieve logged data for a specific date (e.g., `/data?date=2026-03-29`).
- Use the `/traffic` endpoint with `date`, `start`, and `end` parameters to get traffic data within a time range.

## Data Storage

- System metrics are logged to CSV files in the `data/` directory.
- Files are named `system_YYYY-MM-DD.csv` based on the current date.
- Data includes username, hostname, login time, system usage stats, and network information.

## Stopping the Application

To stop the monitoring and web server, press `Ctrl+C` in the terminal where the application is running.

## Notes

- The application runs a background thread that logs data every 5 minutes.
- Ensure you have write permissions in the project directory for CSV file creation.
- The web interface is served from the `static/index.html` file.</content>
<parameter name="filePath">d:\networktraffic\network_traffic\README.md