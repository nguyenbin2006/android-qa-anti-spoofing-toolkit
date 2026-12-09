import json
import os

def generate_sample_payloads() -> tuple[str, str]:
    """Tạo 2 file JSON mẫu mô phỏng dữ liệu SDK từ máy sạch và máy bị spoofing."""
    os.makedirs("sample_data", exist_ok=True)
    clean_file = os.path.join("sample_data", "clean_device_payload.json")
    spoofed_file = os.path.join("sample_data", "spoofed_device_payload.json")

    clean_payload = {
        "transaction_id": "tx_987654321",
        "device": {
            "os": "Android 14",
            "is_rooted": False,
            "bootloader_unlocked": False
        },
        "location": {
            "latitude": 10.7295,
            "longitude": 106.7218,
            "is_mock_location": False,
            "timezone": "Asia/Ho_Chi_Minh"
        },
        "network": {
            "ip_country": "VN",
            "is_vpn_or_proxy": False
        },
        "risk_outcome": "PASSED"
    }

    spoofed_payload = {
        "transaction_id": "tx_987654322",
        "device": {
            "os": "Android 14",
            "is_rooted": True,
            "bootloader_unlocked": True
        },
        "location": {
            "latitude": 37.7749,
            "longitude": -122.4194,
            "is_mock_location": True,
            "timezone": "Asia/Ho_Chi_Minh"
        },
        "network": {
            "ip_country": "VN",
            "is_vpn_or_proxy": True
        },
        "risk_outcome": "DETECTED_SPOOFING"
    }

    with open(clean_file, "w", encoding="utf-8") as f:
        json.dump(clean_payload, f, indent=4)
    with open(spoofed_file, "w", encoding="utf-8") as f:
        json.dump(spoofed_payload, f, indent=4)

    return clean_file, spoofed_file

def compare_dicts(clean: dict, spoofed: dict, prefix: str = "") -> list[str]:
    """Đệ quy so sánh 2 dictionary JSON và liệt kê các trường bị sai khác."""
    diffs = []
    for key in clean:
        full_key = f"{prefix}.{key}" if prefix else key
        if key not in spoofed:
            diffs.append(f"[-] Missing key in spoofed payload: {full_key}")
        elif isinstance(clean[key], dict) and isinstance(spoofed[key], dict):
            diffs.extend(compare_dicts(clean[key], spoofed[key], full_key))
        elif clean[key] != spoofed[key]:
            diffs.append(f"[!] {full_key}: '{clean[key]}' (Clean)  -->  '{spoofed[key]}' (Spoofed)")
    return diffs

if __name__ == "__main__":
    clean_path, spoofed_path = generate_sample_payloads()
    with open(clean_path, "r", encoding="utf-8") as f1, open(spoofed_path, "r", encoding="utf-8") as f2:
        clean_data = json.load(f1)
        spoofed_data = json.load(f2)

    print("=== SDK PAYLOAD COMPARISON REPORT ===")
    differences = compare_dicts(clean_data, spoofed_data)
    for item in differences:
        print(item)