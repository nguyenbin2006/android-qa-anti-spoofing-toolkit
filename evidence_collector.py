import subprocess
import datetime
import os
import sys

def run_adb(command: str) -> str:
    """Chạy lệnh ADB và trả về kết quả dạng chuỗi."""
    full_cmd = f"adb {command}"
    result = subprocess.run(full_cmd, shell=True, capture_output=True, text=True)
    return result.stdout.strip()

def check_device_connected() -> bool:
    """Kiểm tra xem có thiết bị Android nào đang kết nối qua ADB không."""
    output = run_adb("devices")
    lines = [line for line in output.splitlines() if line.strip() and not line.startswith("List of devices")]
    for line in lines:
        if "\tdevice" in line:
            return True
    return False

def collect_evidence(ticket_id: str) -> None:
    """Thu thập thông tin thiết bị, trạng thái Mock Location, ảnh màn hình và logcat."""
    if not check_device_connected():
        print("[-] Không tìm thấy thiết bị Android nào đang kết nối. Hãy bật USB Debugging.")
        sys.exit(1)

    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = os.path.join("output", f"{ticket_id}_{timestamp}")
    os.makedirs(output_dir, exist_ok=True)

    # 1. Thu thập thông tin phần cứng, phiên bản Android và trạng thái Mock Location
    model = run_adb("shell getprop ro.product.model")
    android_ver = run_adb("shell getprop ro.build.version.release")
    sdk_ver = run_adb("shell getprop ro.build.version.sdk")
    mock_app = run_adb("shell settings get secure mock_location_app")

    info_path = os.path.join(output_dir, "device_info.txt")
    with open(info_path, "w", encoding="utf-8") as f:
        f.write(f"Jira Ticket      : {ticket_id}\n")
        f.write(f"Timestamp        : {timestamp}\n")
        f.write(f"Device Model     : {model}\n")
        f.write(f"Android Version  : {android_ver} (API {sdk_ver})\n")
        f.write(f"Mock Location App: {mock_app if mock_app else 'None'}\n")

    # 2. Chụp ảnh màn hình thiết bị
    screenshot_path = os.path.join(output_dir, "screenshot.png")
    with open(screenshot_path, "wb") as img_file:
        subprocess.run(["adb", "exec-out", "screencap", "-p"], stdout=img_file)

    # 3. Trích xuất 500 dòng logcat gần nhất
    logcat_path = os.path.join(output_dir, "logcat.txt")
    with open(logcat_path, "w", encoding="utf-8", errors="ignore") as log_file:
        subprocess.run(["adb", "logcat", "-d", "-t", "500"], stdout=log_file)

    print(f"[+] Thu thập bằng chứng thành công cho ticket {ticket_id}!")
    print(f"    -> Thư mục lưu trữ: {output_dir}")

if __name__ == "__main__":
    ticket = input("Nhập mã Jira Ticket (VD: GEO-1024): ").strip() or "GEO-TEST-01"
    collect_evidence(ticket)