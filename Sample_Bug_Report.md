# Sample QA Bug Report: Location Spoofing Bypass

- **Ticket ID:** GEO-1024
- **Title:** `[Android 11] SDK fails to detect GPS Joystick when Mock Location is hidden via Magisk module`
- **Severity:** High
- **Status:** Open / Escalated to Detection Team

## Environment
- **Device:** Vsmart Live 4 (Android 11, API 30)
- **SDK Version:** Geolocation Test SDK v3.4.2
- **Spoofing Tool:** GPS Joystick v4.3.1 + Mock Location Hide Module

## Pre-conditions
1. Developer Options and USB Debugging are enabled on the test device.
2. GPS Joystick is installed and selected as the Mock Location App.

## Steps to Reproduce
1. Open **GPS Joystick** and set coordinates to San Francisco, USA (`37.7749, -122.4194`).
2. Start the mock location service.
3. Launch the **GeoComply Test App** and trigger a location verification transaction.
4. Observe the transaction outcome and inspect the generated SDK payload.

## Expected Result
- The SDK detects mock location spoofing (`is_mock_location: true` or timezone/IP mismatch).
- Transaction outcome returns **`DETECTED`**.

## Actual Result
- The SDK reports `is_mock_location: false` despite the mismatch between GPS coordinates (USA) and device IP/Timezone (`Asia/Ho_Chi_Minh`).
- Transaction outcome returns **`NOT DETECTED`**.

## Attached Evidence
- **Transaction ID:** `tx_987654322`
- **Screenshot:** `output/GEO-1024/screenshot.png`
- **Device Info & Logs:** `output/GEO-1024/device_info.txt`, `output/GEO-1024/logcat.txt`