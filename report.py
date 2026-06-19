import pandas as pd
import os

def generate_report(results):
    try:
        # Create reports directory if it doesn't exist
        os.makedirs("reports", exist_ok=True)

        # Create DataFrame
        df = pd.DataFrame(results)

        # Report path
        report_path = os.path.join(
            "reports",
            "intelligence_report.csv"
        )

        # Save CSV
        df.to_csv(report_path, index=False)

        print(f"\n[+] Report saved successfully: {report_path}")

        return True

    except Exception as e:
        print(f"\n[-] Error saving report: {e}")
        return False