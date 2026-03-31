# 🔐 Security Log Generator & Brute Force Detection
## 📌 Overview

A Python-based project that simulates system authentication logs and detects potential brute force attacks. It demonstrates core concepts of log analysis, anomaly detection, and basic cybersecurity practices

## ⚙️ Features
Simulation of realistic login events (success & failure)
Brute force attack pattern generation
Log aggregation and chronological sorting
Detection of suspicious activity based on failed login attempts
Export of logs to a readable text file.

## 🧠 How It Works

The project consists of two main components:
Log Generator
Creates normal user activity and simulates brute force attacks by generating multiple failed login attempts from a single IP address.
Log Analyzer
Processes generated logs, counts failed login attempts (EventID 4625) per IP, and flags potential attacks when a defined threshold is exceeded.

## 🛡️ Security Concepts

Event log analysis (4624 – successful login, 4625 – failed login)
Detection of anomalous behavior

Brute force attack identification
IP-based event correlation

## 💻 Technologies
Python
Standard libraries:
datetime
random
collections
