import csv, json, random
from datetime import datetime, timedelta
import pandas as pd

# Basic pools for data
cities = ["Delhi", "Mumbai", "Chennai", "Bangalore"]
genders = ["Male", "Female", "Other"]
insurance_providers = ["MaxBupa", "StarHealth", "Religare"]
procedure_codes = ["INF_TREAT", "GEN_CHECK", "COVID_TREAT"]
test_names = ["COVID-19 PCR", "Influenza A", "Blood Glucose"]
notes_pool = [
    "Patient reports severe cough and fever",
    "Mild fever, sore throat observed",
    "No fever, routine blood pressure check",
    "Breathlessness, cough worsened",
    "Patient healthy, regular medication",
    "Patient reports mild headache",
    "Patient reports breathlessness and fever",
    "Routine visit, no symptoms"
]

# --- 1. Patient Demographics (CSV) ---
demographics_data = []
for i in range(1, 501):  # 500 patients
    dob = (datetime.now() - timedelta(days=random.randint(20*365, 80*365))).strftime("%Y-%m-%d")
    city = random.choice(cities)
    zip_code = random.randint(100000, 999999)
    gender = random.choice(genders)
    pid = f"P{1000 + i}"
    demographics_data.append([pid, dob, gender, city, zip_code])

with open("patient_demographics.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["patient_id", "date_of_birth", "gender", "city", "zip_code"])
    writer.writerows(demographics_data)

# --- 2. Medical Test Results (JSON) - FIXED ---
medical_test_results = []
for i in range(1, 1201):  # 1200 tests
    test_date = (datetime.now() - timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d")
    patient_id, _, _, city, _ = random.choice(demographics_data)
    test_name = random.choice(test_names)
    if test_name == "Blood Glucose":
        result = round(random.uniform(70, 200), 1)
        units = "mg/dl"
    else:
        result = random.choice(["positive", "negative"])
        units = ""
    obj = {
        "test_id": f"T{5000 + i}",
        "patient_id": patient_id,
        "test_name": test_name,
        "result_value": str(result),  # Convert to string to handle mixed types
        "units": units,
        "test_date": test_date,
        "city": city
    }
    medical_test_results.append(obj)

# Write as proper JSON array
with open("medical_test_results.json", "w") as f:
    json.dump(medical_test_results, f, indent=2)

# --- 3. Billing and Insurance Claims (CSV, then convert to Parquet) ---
claims_data = []
for i in range(1, 801):  # 800 claims
    claim_date = (datetime.now() - timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d")
    patient_id, _, _, city, _ = random.choice(demographics_data)
    procedure_code = random.choice(procedure_codes)
    claim_amount = random.randint(500, 20000)
    prov = random.choice(insurance_providers)
    claims_data.append([f"C{2000 + i}", patient_id, procedure_code, claim_amount, prov, claim_date, city])

with open("billing_claims.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["claim_id", "patient_id", "procedure_code", "claim_amount", "insurance_provider", "claim_date", "city"])
    writer.writerows(claims_data)

# Convert CSV claims to Parquet using pandas
df_claims = pd.read_csv("billing_claims.csv")
df_claims.to_parquet("billing_claims.parquet", index=False)

# --- 4. Doctors' Clinical Notes (TXT) ---
with open("clinical_notes.txt", "w") as f:
    for i in range(1, 1001):  # 1000 notes
        ts = (datetime.now() - timedelta(hours=random.randint(0, 720))).strftime("%Y-%m-%dT%H:%M:%S")
        pid = random.choice(demographics_data)[0]
        note = random.choice(notes_pool)
        f.write(f"{ts} | {pid} | {note}\n")

# --- 5. Streaming Patient Vitals (JSON) - FIXED ---
vitals_data = []
for i in range(1, 2001):  # 2000 vitals
    ts = (datetime.now() - timedelta(minutes=random.randint(0, 2000))).strftime("%Y-%m-%dT%H:%M:%S")
    patient_id, _, _, city, _ = random.choice(demographics_data)
    temp = round(random.uniform(97.0, 104.0), 1)
    heart = random.randint(60, 120)
    sbp = random.randint(90, 160)
    dbp = random.randint(60, 100)
    obj = {
        "patient_id": patient_id,
        "body_temperature": temp,
        "heart_rate": heart,
        "systolic_bp": sbp,
        "diastolic_bp": dbp,
        "timestamp": ts,
        "city": city
    }
    vitals_data.append(obj)

# Write as proper JSON array
with open("stream_vitals.json", "w") as f:
    json.dump(vitals_data, f, indent=2)

print("All synthetic datasets successfully generated!")