import os

def scan_directory(base_path):
    suspicious_extensions = ['.exe', '.bat', '.js', '.vbs', '.cmd']
    results = []

    for root, dirs, files in os.walk(base_path):
        for file in files:
            file_path = os.path.join(root, file)
            _, ext = os.path.splitext(file)
            if ext.lower() in suspicious_extensions:
                results.append((file_path, "Suspicious file type"))
    return results

def generate_report(results):
    report_name = "scan_report.txt"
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
