from modules.extractor import extract_ips
from modules.abuseipdb import check_abuseipdb
from modules.virustotal import check_virustotal
from modules.scorer import calculate_score
from modules.report import generate_report


def classify(score):

    if score >= 70:
        return "Malicious"

    elif score >= 30:
        return "Suspicious"

    return "Safe"


def main():

    print("\n=== Malicious IP Intelligence System ===\n")

    csv_file = "logs/cybersecurity_threat_detection_logs.csv"

    ips = extract_ips(csv_file)

    if not ips:
        print("No public IPs found in dataset.")
        return

    print(f"\nFound {len(ips)} public IPs\n")

    results = []

    for ip in ips:

        abuse_data = check_abuseipdb(ip)
        vt_data = check_virustotal(ip)

        score = calculate_score(
            abuse_data,
            vt_data
        )

        status = classify(score)

        print(
            f"{ip} | Score:{score} | {status}"
        )

        results.append({
            "IP": ip,
            "Score": score,
            "Status": status
        })

    generate_report(results)

    print("\nAnalysis Completed Successfully")


if __name__ == "__main__":
    main()