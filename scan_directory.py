import os
from datetime import datetime

def scan_directory(base_path):
    suspicious_files = []
    for root, dirs, files in os.walk(base_path):
        for file in files:
            filepath = os.path.join(root, file)
            try:
                perm = oct(os.stat(filepath).st_mode)[-3:]
                if perm == "777":
                    suspicious_files.append((filepath, "Insecure Permission 777"))
                if file.lower() in [".env", "id_rsa", "config.json"]:
                    suspicious_files.append((filepath, "Sensitive Config File"))
                if any(word in file.lower() for word in ["password", "secret", "key"]):
                    suspicious_files.append((filepath, "Contains Sensitive Keyword"))
            except Exception as e:
                print(f"Error reading {filepath}: {e}")
    return suspicious_files

def generate_report(results):
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    report_name = f"scan_report_{timestamp}.txt"
    with open(report_name, "w", encoding="utf-8") as f:
        if results:
            f.write("⚠️ Suspicious Files Found:\n")
            for r in results:
                f.write(f"- {r[0]} --> {r[1]}\n")
        else:
            f.write("✅ No issues detected.\n")
    print(f"\n📄 Report generated: {report_name}")

if __name__ == "__main__":
    base_path = input("Enter the path to scan (e.g., C:/Users/YourName/Documents): ").strip()

    if not os.path.exists(base_path):
        print("❌ The specified path does not exist.")
    else:
        results = scan_directory(base_path)

        if results:
            print("\n⚠️ Suspicious Files Found:")
            for r in results:
                print(f"- {r[0]} --> {r[1]}")
        else:
            print("\n✅ No issues detected.")

        generate_report(results)
