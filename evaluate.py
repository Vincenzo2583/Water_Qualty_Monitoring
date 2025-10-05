import pandas as pd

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