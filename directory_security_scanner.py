import os
from datetime import datetime

def generate_report(findings, output_dir="data/logs"):
    # Ensure output directory exists
    os.makedirs(output_dir, exist_ok=True)
    
    # Create timestamped report filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = os.path.join(output_dir, f"audit_report_{timestamp}.txt")
    
    # Write report contents
    with open(report_file, "w", encoding="utf-8") as f:
        f.write("=== PYTHON SECURITY AUDITOR REPORT ===\n")
        f.write(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("-" * 50 + "\n\n")

        if not findings:
            f.write("✅ No security issues found.\n")
        else:
            for path, issue in findings:
                f.write(f"- {path}\n  ⚠️  {issue}\n\n")
    
    print(f"\n📄 Report generated successfully: {report_file}\n")
    return report_file
