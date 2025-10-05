import pandas as pd

def validate_row(row: pd.Series) -> bool:
    ph = float(row['pH'])
    turbidity = float(row['turbidity'])
    temp = float(row['temperature'])

    
def clean_data(df:pd.DataFrame) -> pd.DataFrame:
    valid_rows =[]
    errors = []

    for index, row in df.iterrows():
        is_valid, cleaned_row, error = validate_row(row)
        if is_valid:
            valid_rows.append(cleaned_row)
        else:
            errors.append((index, error))

    cleaned_df = pd.DataFrame(valid_rows)
    return cleaned_df, errors

class WaterQualityChecker:
    def __init__(self, csv_file):
        self.data = pd.read_csv(csv_file)
        # Define  safe ranges
        self.safe_ph_min = 6.5
        self.safe_ph_max = 8.5
        self.safe_turbidity_max = 5.0

    def check_safety(self):
        results = []
        for _, row in self.data.iterrows():
            lake = row['sensor_id']
            ph = row['ph']
            turbidity = row['turbidity']

            issues = []

            # Check pH
            if pd.isna(ph):
                issues.append('missing pH')
            elif ph < self.safe_ph_min:
                issues.append('pH too low')
            elif ph > self.safe_ph_max:
                issues.append('pH too high')
            

            # Check Turbidity
            if pd.isna(turbidity):
                issues.append('missing turbidity')
            elif turbidity > self.safe_turbidity_max:
                issues.append('turbidity too high')

            # Determine overll status
            if not issues:
                status = "Safe"
                message = f"{lake} : Safe"
            else:
                status = "Unsafe"
                message = f"{lake}: Unsafe, " + ", ".join(issues)

            results.append({
                "Lake": lake,
                "pH": ph,
                "Turbidity": turbidity,
                "Status": status,
                "Message": message
            })
        return pd.DataFrame(results)
    
checker = WaterQualityChecker("sensor_data.csv")
safety_report = checker.check_safety()

# Count number of safe lakes vs unsafe lakes
counts = safety_report["Status"].value_counts()
print("Number of safe lakes:", counts.get("Safe", 0))
print("Number of unsafe lakes:", counts.get("Unsafe", 0))

# Accept Location as an input
location = input("Enter lake name (e.g., Lake A): ")
lake_report = safety_report[safety_report["Lake"] == location]

if not lake_report.empty:
    print(lake_report.to_string(index=False))
else:
    print(f"No data found for {location}")
# Save output to reports.csv
safety_report.to_csv("reports.csv", index=False)
print("Report saved as reports.csv")