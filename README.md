# Prometheus Monitoring Lab 🚀

This repository contains the configuration and source code for setting up a complete monitoring system using Prometheus to scrape metrics from multiple Linux targets and custom applications.

## 🛠️ Infrastructure & Targets Monitored
* **Prometheus Server**: Running on the primary management node (`nod1`).
* **Node Exporters**: Deployed on a secondary virtual machine (`nod2`) and an external EC2 instance to monitor system-level metrics.
* **Custom Python Application**: A lightweight, native Python production script running on port `5000` that exposes custom application counters (`app_requests_total`) to Prometheus without heavy external dependencies.

## 📊 Lab Architecture & Verification
All targets have been successfully configured, routed through internal firewalls, and verified as completely operational (**UP**).

### Prometheus Targets Status:
* `other_ec2` (Node Exporter) -> **UP** 🟢
* `other_vm` (Node Exporter) -> **UP** 🟢
* `prometheus` (Self-Monitoring) -> **UP** 🟢
* `python_app` (Custom Flask Mock) -> **UP** 🟢

