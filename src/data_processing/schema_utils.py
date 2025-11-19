"""
Utility functions to work with data schema
"""
import json
from pathlib import Path


def load_schema():
    """Load data schema from config"""
    schema_path = Path("config/data_schema.json")
    with open(schema_path, 'r') as f:
        return json.load(f)


def get_column_label(column_name, dataset="dataset_1"):
    """Get human-readable label for column"""
    schema = load_schema()
    var = schema[dataset]["variables"].get(column_name)
    return var["label"] if var else column_name


def get_value_label(column_name, value, dataset="dataset_1"):
    """Get human-readable label for a value"""
    schema = load_schema()
    var = schema[dataset]["variables"].get(column_name)

    if var and var["values"]:
        return var["values"].get(str(value), str(value))
    return str(value)


def get_reference_range(metric):
    """Get reference range for a metric"""
    schema = load_schema()
    return schema["reference_ranges"].get(metric)


def decode_patient_data(patient_dict):
    """Convert patient data codes to human-readable format"""
    schema = load_schema()
    decoded = {}

    for column, value in patient_dict.items():
        label = get_column_label(column)
        readable_value = get_value_label(column, value)
        decoded[label] = readable_value

    return decoded


if __name__ == "__main__":
    # Test
    schema = load_schema()
    print("Schema loaded successfully!")

    print("\n=== Blood Pressure Values ===")
    print(f"0 = {get_value_label('Blood_Pressure_Abnormality', 0)}")
    print(f"1 = {get_value_label('Blood_Pressure_Abnormality', 1)}")

    print("\n=== Stress Levels ===")
    for i in [1, 2, 3]:
        print(f"{i} = {get_value_label('Level_of_Stress', i)}")

    print("\n=== BMI Reference Ranges ===")
    bmi_ranges = get_reference_range('bmi')
    for category, range_val in bmi_ranges.items():
        print(f"{category}: {range_val}")

    # Test decoding
    print("\n=== Sample Patient (Decoded) ===")
    sample = {
        'Patient_Number': 1,
        'Blood_Pressure_Abnormality': 1,
        'Sex': 1,
        'Smoking': 0,
        'Level_of_Stress': 3
    }
    decoded = decode_patient_data(sample)
    for key, val in decoded.items():
        print(f"{key}: {val}")
