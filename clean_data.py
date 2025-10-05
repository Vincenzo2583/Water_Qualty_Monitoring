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