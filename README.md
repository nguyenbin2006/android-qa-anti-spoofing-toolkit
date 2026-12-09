# Android QA Anti-Spoofing Automation Toolkit

A lightweight Python and ADB automation toolkit designed to streamline manual QA workflows for mobile anti-spoofing and device integrity testing.

## Features
- **Automated Evidence Collection (`evidence_collector.py`):** Connects to an Android device via ADB to extract hardware/OS metadata, verify mock location settings, capture device screenshots, and dump recent `logcat` logs organized by Jira ticket ID.
- **SDK Payload Comparator (`payload_comparator.py`):** Recursively compares JSON telemetry payloads between a clean baseline device and a spoofed device to highlight altered security flags (`is_rooted`, `is_mock_location`, IP/timezone mismatches).
- **Standardized QA Documentation (`Sample_Bug_Report.md`):** Example bug report structure following reproducible QA standards.

## Prerequisites
- Python 3.8+
- Android Debug Bridge (`adb`) installed and added to system `PATH`
- An Android device with **USB Debugging** enabled

## Quick Start

1. **Verify ADB connection:**
   ```bash
   adb devices