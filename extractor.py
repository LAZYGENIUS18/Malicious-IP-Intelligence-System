import pandas as pd
import ipaddress

def extract_ips(csv_file):

    try:
        df = pd.read_csv(csv_file)

        print("\nLog file loaded successfully.")
        print("Rows:", len(df))

        if "source_ip" not in df.columns:
            print("Column 'source_ip' not found.")
            return []

        ips = df["source_ip"].dropna().unique()

        public_ips = []

        for ip in ips:

            try:
                ip_obj = ipaddress.ip_address(str(ip))

                if not ip_obj.is_private:
                    public_ips.append(str(ip))

            except ValueError:
                continue

        return public_ips

    except Exception as e:
        print(f"Error reading CSV: {e}")
        return []