# Problem Statement 2 — DevOps Automation Scripts

## Overview

This directory contains two Python automation scripts developed for the AccuKnox DevOps Trainee Practical Assessment.

## 1. System Health Monitoring

**File:** `system_health.py`

The script monitors Linux system resources and generates console alerts when configured thresholds are exceeded.

### Features

- CPU utilization monitoring
- Memory utilization monitoring
- Root filesystem usage monitoring
- Actively running process count
- Configurable thresholds
- Timestamped health reports
- Threshold-based console alerts

### Dependencies

```bash
sudo apt install python3-psutil -y
```

### Execution

Run from the repository root:

```bash
python3 scripts/system_health.py
```

### Configured Thresholds

| Metric | Threshold |
|---|---|
| CPU | 80% |
| Memory | 80% |
| Disk | 85% |
| Actively running processes | 300 |

### Observed Test Results

- CPU usage: 1.5%
- Memory usage: 42.9%
- Disk usage: 29.1%
- Actively running processes: 1
- System status: HEALTHY

All four alert conditions were successfully tested by temporarily overriding thresholds in memory without overloading the server.

## 2. Application Health Checker

**File:** `application_health.py`

The script checks application availability using HTTP status codes and handles network failures.

### Features

- Configurable application URL
- HTTP status code validation
- UP and DOWN status reporting
- Response time measurement
- DNS and connection error handling
- Request timeout handling
- TLS certificate verification
- Automation-friendly exit codes

### Execution

```bash
python3 scripts/application_health.py
```

Check a custom URL:

```bash
python3 scripts/application_health.py https://example.com
```

### Exit Codes

- 0: Application UP
- 1: Application DOWN

### Observed Test Results

| Test | Result |
|---|---|
| WiseCow HTTPS endpoint | HTTP 200 — UP |
| Invalid DNS hostname | DOWN |
| HTTP 404 endpoint | DOWN |
| Success exit code | 0 |
| Failure exit code | 1 |
| Observed WiseCow response time | 37 ms |

## Testing Environment

- AWS EC2
- Ubuntu Linux
- Python 3
- psutil 5.9.8
- Live WiseCow application deployed on K3s Kubernetes

Both scripts were executed and tested successfully on the AWS EC2 environment.

The scripts perform checks on demand and can be integrated with scheduled monitoring or automation workflows.
